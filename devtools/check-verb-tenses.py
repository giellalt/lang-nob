#!/usr/bin/env python3
"""Generate Prs/Prt for every verb and compare with Bokmålsordboka exports."""

import argparse
from collections import Counter, defaultdict
import csv
import json
from pathlib import Path
import re
import subprocess


ROOT = Path(__file__).resolve().parents[1]
TENSES = ('Prs', 'Prt')


def read_entries(path):
    entries = defaultdict(list)
    for number, line in enumerate(path.read_text(encoding='utf-8').splitlines(), 1):
        source = line.split('!', 1)[0].strip()
        if not source or source.startswith('LEXICON'):
            continue
        match = re.fullmatch(r'(\S+)\s+(\S+)\s*;', source)
        if not match:
            raise ValueError(f'{path}:{number}: Unrecognized entry: {source}')
        lemma = match[1].split(':', 1)[0].split('+', 1)[0]
        entries[lemma].append((number, match[2]))
    return entries


def generate(queries, generator):
    result = subprocess.run(
        ['hfst-optimized-lookup', '-u', str(generator)],
        input='\n'.join(queries) + '\n', text=True, encoding='utf-8',
        capture_output=True, check=True,
    )
    forms = {query: set() for query in queries}
    seen = set()
    for line in result.stdout.splitlines():
        parts = line.split('\t')
        if len(parts) < 2:
            continue
        if parts[0] not in forms:
            raise ValueError(f'Unexpected lookup output: {line}')
        seen.add(parts[0])
        # Unknown inputs are echoed in column 2, with +? in column 3.
        if '+?' not in parts[1:]:
            forms[parts[0]].add(parts[1])
    if seen != set(queries):
        raise ValueError('Lookup did not return a result for every input')
    return forms


def read_reference(lemma_path, tag_path):
    tags = dict(json.loads(tag_path.read_text(encoding='utf-8')))
    reference = {}
    for lemma, article, word_class, group, codes, paradigms in json.loads(
            lemma_path.read_text(encoding='utf-8')):
        if word_class != 'VERB' or group not in tags:
            continue
        item = reference.setdefault(lemma, {'Prs': set(), 'Prt': set(), 'articles': set()})
        item['articles'].add(article)
        for paradigm in paradigms:
            # The export omits the first (lemma) form from each paradigm.
            forms = [lemma] + paradigm
            if len(forms) != len(tags[group]):
                raise ValueError(f'Unexpected reference paradigm: {lemma}, {group}')
            for features, form in zip(tags[group], forms):
                if not form or 'Pass' in features:
                    continue
                # <SPass> marks lexical s-verbs (synes, trives, ...),
                # whose finite forms are queried without +Pass in this FST.
                for tense, feature in (('Prs', 'Pres'), ('Prt', 'Past')):
                    if feature in features:
                        item[tense].add(form)
    return reference


def joined(values):
    return ' | '.join(sorted(values))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--reference', type=Path, required=True,
                        help='https://ord.uib.no/bm/fil/lemma_expanded.json')
    parser.add_argument('--tags', type=Path, required=True,
                        help='https://ord.uib.no/bm/fil/inflection_tags.json')
    parser.add_argument('--output-dir', type=Path, default=ROOT / 'devtools')
    args = parser.parse_args()
    entries = read_entries(ROOT / 'src/fst/morphology/stems/verbs.lexc')
    queries = [lemma + '+V+Ind+' + tense for lemma in entries for tense in TENSES]
    generators = {
        name: generate(queries, ROOT / f'src/fst/generator-gt-{name}.hfstol')
        for name in ('norm', 'desc')
    }
    reference = read_reference(args.reference, args.tags)
    rows = []
    for lemma, sources in entries.items():
        for tense in TENSES:
            query = lemma + '+V+Ind+' + tense
            forms = generators['norm'][query]
            ref = reference.get(lemma)
            expected = ref[tense] if ref else set()
            unexpected = forms - expected if ref else set()
            if not forms:
                status = 'MANGLER_GENERERING'
            elif ref is None:
                status = 'IKKE_I_REFERANSEN'
            elif not expected:
                status = 'INGEN_REFERANSEFORM'
            elif unexpected:
                status = 'AVVIK'
            else:
                status = 'OK'
            rows.append(dict(
                lemma=lemma, tempus=tense,
                linjer=','.join(str(number) for number, lexicon in sources),
                leksikon=','.join(dict.fromkeys(lexicon for number, lexicon in sources)),
                generert=joined(forms), referanse=joined(expected),
                avvik=joined(unexpected), status=status,
                artikler=','.join(str(article) for article in sorted(ref['articles'])) if ref else '',
                deskriptiv=joined(generators['desc'][query]) or '+?',
            ))
    for filename, selected in (
        ('verb-tenses.tsv', rows),
        ('verb-tenses-deviations.tsv', [row for row in rows if row['status'] in (
            'AVVIK', 'MANGLER_GENERERING', 'INGEN_REFERANSEFORM')]),
    ):
        with (args.output_dir / filename).open('w', encoding='utf-8', newline='') as stream:
            writer = csv.DictWriter(stream, fieldnames=list(rows[0]),
                                    delimiter='\t', lineterminator='\n')
            writer.writeheader()
            writer.writerows(selected)
    print(f'{sum(map(len, entries.values()))} entries; {len(entries)} lemmas; {len(queries)} queries')
    for status, count in sorted(Counter(row['status'] for row in rows).items()):
        print(f'{status}: {count}')


if __name__ == '__main__':
    main()
