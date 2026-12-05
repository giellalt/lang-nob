# Kontroll av presens og preteritum i verbs.lexc

Kontroll utført 2026-11-02 med utgangspunkt i revisjon `30771366`.

## Resultat

Alle aktive oppføringer i `src/fst/morphology/stems/verbs.lexc` er lest:
5 959 oppføringer, fordelt på **5 950 ulike lemmaer**. Hvert lemma er slått
opp med `+V+Ind+Prs` og `+V+Ind+Prt`, totalt **11 900 oppslag** per generator.

Hovedresultatet gjelder `src/fst/generator-gt-norm.hfstol`. Resultater fra
`generator-gt-desc.hfstol` står også i resultatfila.

| Resultat for norm-generatoren | Antall lemma/tempus |
| --- | ---: |
| Alle genererte former finnes i referansens tilsvarende tempus (`OK`) | 10 099 |
| Minst én generert form avviker fra referansen (`AVVIK`) | 209 |
| Ingen generert form, dvs. `+?` (`MANGLER_GENERERING`) | 2 |
| Lemmaet finnes ikke i referansens verbdata (`IKKE_I_REFERANSEN`) | 1 590 |
| **Totalt** | **11 900** |

De 209 avvikene gjelder **198 lemmaer** og **216 genererte former**:
15 presensoppslag og 194 preteritumsoppslag. Et oppslag kan gi både riktige
og feilaktige former. Norm-generatoren ga totalt 11 937 former, regnet per
analyse; desc-generatoren ga 12 202. Begge mangler de samme to oppslagene.

### Resultatfiler

- [Alle oppslag, genererte former og referanseformer](../devtools/verb-tenses.tsv)
  – 11 900 datarader.
- [Alle avvik og manglende genereringer](../devtools/verb-tenses-deviations.tsv)
  – 211 datarader.
- [Skriptet som utfører kontrollen](../devtools/check-verb-tenses.py).

TSV-filene inneholder lemma, tempus, linjenummer i stammefila,
fortsettelsesleksikon, genererte norm-former, referanseformer, avvikende
norm-former, status, artikkel-ID-er i Bokmålsordboka og genererte desc-former.
Flere former er skilt med ` | `. Tomt `generert`-felt betyr `+?`.
I `deskriptiv`-kolonnen er manglende generering skrevet eksplisitt som `+?`.

## 1. Manglende generering: innsige

Den eneste oppføringa som gir `+?`, er
[`innsige+V+Inf:innsige # ;`](../src/fst/morphology/stems/verbs.lexc#L5785).
Den har bare en eksplisitt infinitiv og ingen overgang til et bøyningsleksikon.

```text
innsige+V+Ind+Prs → +?
innsige+V+Ind+Prt → +?
```

Lemmaet finnes heller ikke i referansens verbdata. Det må derfor avklares
hva oppføringa skal representere, før eventuelle finitte former legges til.

## 2. Feilaktige bøyningsformer

Her er et utvalg av de tydeligste avvikene. Hele lista står i
`devtools/verb-tenses-deviations.tsv`. Referansekolonnen viser normerte
former i Bokmålsordboka for det aktuelle lemmaet og tempus.

| Lemma | Linje i stems/verbs.lexc | Tempus | Feilaktig generert form | Referanseformer |
| --- | ---: | --- | --- | --- |
| konkurranseutsette | 39 | preteritum | konkurranseutsettet | konkurranseutsatte |
| lide | 2931 | preteritum | red | led, lei |
| ri | 4069 | preteritum | ridde | red, rei |
| ride | 4071 | preteritum | reid | red, rei |
| hogge | 2083 | preteritum | hogd | hogde, hogg |
| hugge | 2099 | preteritum | hugd | hugg, hugget, hugde |
| klyve | 2568 | preteritum | klyv | klyvde, kløv, kløyv |
| søkke | 5016 | preteritum | søkk | sakk, søkkte |
| vinde | 5674 | preteritum | vindet | vandt |
| løpe | 3023 | preteritum | løpte | løp |
| inntreffe | 2306 | preteritum | inntreffet | inntraff |
| påse | 3871 | preteritum | påset | påså |
| nyte | 3313 | preteritum | nytet | nøt, nøyt |
| unnvære | 5410 | preteritum | unnvar | unnværte |
| gjengjelde | 1788 | preteritum | gjengjaldt | gjengjeldte |
| forberede | 1361 | preteritum | forberedet | forberedte |
| spe | 4688 | presens | speer | sper |
| spe | 4688 | preteritum | speet | spedde |
| fôre | 1722 | presens | fôreer | fôrer |
| fôre | 1722 | preteritum | fôreet | fôra, fôret, fôrte |
| tvangsfôre | 5318 | presens | tvangsfôreer | tvangsfôrer |
| utbre | 5427 | preteritum | utbrdde | utbredde, utbredte |
| utspre | 5519 | preteritum | utsprdde | utspredde, utspredte |
| tjærebre | 5183 | preteritum | tjærebrdde | tjærebredde |
| opptre | 3456 | preteritum | opptredde | opptrådte |
| mislykkes | 3148 | presens | mislykkeser | mislykkes |
| mislykkes | 3148 | preteritum | mislykkeset | mislyktes |
| trives | 5263 | preteritum | trives | trivdes |
| eldes | 1097 | preteritum | eldes | eldedes |
| mistrives | 3154 | preteritum | mistrivtes | mistrivdes |
| gjennomleve | 5940 | preteritum | gjennomlevte | gjennomlevde |
| oppbygge | 5803 | preteritum | oppbygte | oppbygde, oppbygget |

### Årsaker som kan lokaliseres i kildefilene

- **Feil form skrevet direkte i det sterke bøyningsleksikonet:**
  `LIDE` har `red` på
  [affixes/verbs.lexc:1056](../src/fst/morphology/affixes/verbs.lexc#L1056).
  Tilsvarende gjelder `HOGGE` → `hogd` (769), `HUGGE` → `hugd` (786),
  `KLYVE` → `klyv` (832), `RIDE` → `reid` (1048), `SØKKE` → `søkk` (1414),
  `VINDE` → `vindet` (1571) og `UNNVÆRE` → `var` (1611).
- **Feil fortsettelsesleksikon i stammefila:** blant annet
  `konkurranseutsette v1`, `løpe v2`, `ri v4`, `mislykkes vx`,
  `gjennomleve v2` og `oppbygge v2` gir feil bøyning.
  `vx` peker direkte til `v1`; det er ingen automatisk bestemmelse av klasse.
- **S-verb:** `v1-s` har tom preteritumsending
  ([affixes/verbs.lexc:109](../src/fst/morphology/affixes/verbs.lexc#L109)),
  og `v3-s` bruker `Q2`, som ikke setter inn den nødvendige preteritumsendinga
  (123). Dette forklarer blant annet `eldes`, `ferdes`, `undres`, `trives`
  og `vantrives` i preteritum. `mistrives` og `munnhogges` får dessuten
  feil `t` fra `v2-s`.
- **For generell behandling av tre:** `TRE_V` har preteritum `tredde`
  ([1446](../src/fst/morphology/affixes/verbs.lexc#L1446)). Det gir blant annet
  `opptredde`, `fratredde`, `inntredde` og `tiltredde`, mens sammensetningene
  trenger `opptrådte`, `fratrådte`, `inntrådte` og `tiltrådte`.
- **E-sletting:** regelen i
  [phonology.twolc:108–110](../src/fst/morphology/phonology.twolc#L108)
  sletter `e` etter vokalsettet `Vow`. `ô` og `ó` står ikke i dette settet
  ([79](../src/fst/morphology/phonology.twolc#L79)), slik at `fôre` og
  `tvangsfôre` får en ekstra `e`. Omvendt blir `e` slettet i `utbre`,
  `utspre` og `tjærebre` før `dde` fra `v4`, som gir `utbrdde` osv.

## 3. Eksisterende ordformer med feil analyse eller feil målform

Ikke alle avvikene er ikke-eksisterende ordstrenger:

- `FINNE` går videre til `FINNES` på
  [affixes/verbs.lexc:447](../src/fst/morphology/affixes/verbs.lexc#L447).
  Derfor gir `finne+V+Ind+Prs` både `finner`, `finnes` og `fins`, og
  `finne+V+Ind+Prt` gir både `fant` og `fantes`. De samme ekstra s-formene
  opptrer for `avfinne`, `befinne`, `frifinne`, `gjenfinne`, `innfinne` og
  `oppfinne`. S-formene kan eksistere, men er feil svar på disse
  lemma-/taggkombinasjonene uten `+Pass`.
- Norm-generatoren gir blant annet `skaut`, `fraus`, `kraup`, `klaup`,
  `skraut`, `skauv`, `smaug` og tilsvarende sammensetninger. Dette er
  kjente nynorsk-/dialektformer, men de avviker fra Bokmålsordbokas former
  for de aktuelle lemmaene. De bør behandles som målforms-/normeringsavvik.
- `forefins`, generert som presens av `forefinnes`, er ikke med i
  Bokmålsordbokas paradigme. Dette er et tilfelle for særskilt vurdering;
  manglende registrering alene beviser ikke at formen er umulig.

## 4. Oppslag som trenger manuell vurdering

**795 lemmaer** finnes ikke som verb i referansedataene. De står med
`IKKE_I_REFERANSEN` i hele resultatfila. Dette omfatter både mulige feil,
produktive sammensetninger, fagord og ord som referansen ikke dekker.

Noen særlig mistenkelige oppføringer er:

| Lemma | Linje | Generert presens | Generert preteritum | Merknad |
| --- | ---: | --- | --- | --- |
| belastet | 464 | belasteter | belastetet | Ser ut som partisipp brukt som infinitiv. |
| einstape | 1061 | einstaper | einstapte | Referansen har substantivet einstape. |
| grumset | 1919 | grumseter | grumsetet | Referansen har adjektivet grumset. |
| innskrenket | 2294 | innskrenketer | innskrenketet | Referansen har adjektivet innskrenket. |
| laksesuppe | 2867 | laksesupper | laksesuppet | Ser ut som substantiv i verblista. |
| beroliges | 500 | beroligeser | beroligeset | S-form lagt i vanlig v1. |
| programmerere | 3785 | programmererer | programmererte | Ser ut som feilskrevet programmere. |
| rotet | 4114 | roteter | rotetet | Referansen har adjektivet rotet. |
| sildegrynsuppe | 4304 | sildegrynsupper | sildegrynsuppet | Ser ut som substantiv i verblista. |
| sildesuppe | 4305 | sildesupper | sildesuppet | Ser ut som substantiv i verblista. |
| systemerere | 5008 | systemererer | systemererte | Ser ut som feilskrevet systemere. |
| verdimakismere | 5633 | verdimakismerer | verdimakismerte | Ser ut som feilskrevet verdimaksimere. |
| vitamininisere | 5697 | vitamininiserer | vitamininiserte | Ser ut som feilskrevet vitaminisere. |
| akterurseile | 5846 | akterurseiler | akterurseilte | Ser ut som feilskrevet akterutseile. |

I tillegg gir sammensetningene `overfôre` og oppføringa `fóre` samme
dobbel-e-feil som `fôre`: `overfôreer/overfôreet` og `fóreer/fóreet`.
Disse blir ikke fanget som `AVVIK`, fordi lemmaene mangler i referansen.

## Metode og avgrensning

Referansen er Universitetet i Bergen og Språkrådets **Bokmålsordboka**,
lastet ned fra de publiserte
[ordliste- og bøyningsdataene](https://ord.uib.no/ord_1_Ordlister.html):

- <https://ord.uib.no/bm/fil/lemma_expanded.json>
- <https://ord.uib.no/bm/fil/inflection_tags.json>

Presens og preteritum sammenlignes per lemma, med union av paradigmene
for eventuelle homonymer. Vanlige passivformer i referansen utelates;
leksikalske s-verb som `synes` og `trives` tas med. Artikkel-ID-ene i
TSV-filene kan brukes til å slå opp kildene på `https://ordbokene.no/bm/ID`.

Analysesida før kolon brukes som lemma, ikke overflatestammen etter kolon.
Kommentarer og `LEXICON`-linjer utelates. Flere oppføringer av samme lemma
slås sammen, og linjenumrene beholdes. Oppføringer med eksplisitte tagger
tas også med gjennom lemmaet sitt; f.eks. gir infinitivoppføringa for
`innsige` dermed de to manglende genereringene.

Kontrollen gjelder nøyaktig de uspesifiserte taggrekkene `+V+Ind+Prs` og
`+V+Ind+Prt`. Egne oppslag med blant annet `+Radical`, `+Pass` og `+Err/Orth`
inngår ikke. `OK` betyr at de genererte formene finnes i referansen;
det betyr ikke at generatoren gir alle referansens valgfrie former.
Avviksstatusen gjelder norm-generatoren; desc-kolonnen er til sammenligning.

Byggsystemet meldte de kontrollerte generatorene og morfologien som
oppdatert. Alle **211 avvikende/manglende oppslag** ble dessuten kontrollert
med `hfst-lookup` mot `generator-gt-norm.hfst`, med samme resultat som
`hfst-optimized-lookup` mot `.hfstol`.

### Gjenta kontrollen

Last ned de to referansefilene til en eksisterende katalog, og kjør fra
prosjektrota, med riktige filbaner:

```sh
python3 devtools/check-verb-tenses.py \
  --reference /sti/til/lemma_expanded.json \
  --tags /sti/til/inflection_tags.json
```

Dette genererer begge TSV-filene i `devtools/`. `--output-dir` kan brukes
til å velge en annen eksisterende katalog. Generatorene må være bygd først.
