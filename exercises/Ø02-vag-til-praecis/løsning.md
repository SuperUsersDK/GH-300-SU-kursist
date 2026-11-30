# Ø02 – løsning

## Et godt resultat

`divelog/logbook.py` som i `løsning/divelog/logbook.py` (regulære udtryk for dybde, varighed og temperatur; feet
regnes om og afrundes til én decimal; dybde og varighed over 0; fejl, der nævner feltet og værdien; linjenummer i
`parse_logbook`). De 10 tests i `tests/test_logbook.py` er grønne, og `kontrol/` er 18 af 18.

Alle tre varianter ender typisk grønne på de 10 tests: Agent kører selv pytest og retter. Det er en pointe i sig selv
(testene er sikkerhedsnettet, jf. Ø01). Forskellen ligger i det, testene ikke dækker – og i vejen derhen.

### Prompt 2 – præcis (mål, kontekst, krav)

Start en ny chat i Agent, og vedhæft filerne med `#`:

```
Implement parse_logbook_line and parse_logbook in #logbook.py.
The line format is documented in the module docstring. Return the Dive dataclass from #models.py.
Requirements:
- accept comma or point as decimal separator; convert feet to metres, rounded to 1 decimal
- "-" means unknown temperature (None); "-2 °C" is a valid negative temperature; the buddy field is optional
- raise ValueError for invalid fields: depth or duration of 0 or less, and dates that do not exist (31.02.2026)
- every error message names the field (number, start, depth, duration, temperature) and the invalid value,
  e.g. "invalid depth: '18 yards'"; parse_logbook puts "line N: " in front (the physical line number)
- skip blank lines and lines starting with "//"
Only change logbook.py. The tests in #test_logbook.py must pass without changes. Use only the standard library.
```

Den har et **mål** (to funktioner i en bestemt fil), **kontekst** (docstringen, `Dive`, testene) og **krav** (fra
dykkerklubbens liste). Den gentager ikke formatet linje for linje – det står i docstringen.

### Prompt 3 – few-shot (eksempler i stedet for beskrivelse)

```
Implement parse_logbook_line and parse_logbook in #logbook.py. Return the Dive dataclass from #models.py.
Only change logbook.py. The tests in #test_logbook.py must pass without changes.

Examples of input -> expected result:

"#12 | 14.06.2026 09:30 | Tulamben, USAT Liberty | 18,4 m | 52 min | 27 °C | buddy: Ketut"
  -> Dive(number=12, start=datetime(2026, 6, 14, 9, 30), site="Tulamben, USAT Liberty",
          max_depth_m=18.4, duration_min=52, water_temp_c=27.0, buddy="Ketut")

"#14 | 15.06.2026 08:05 | Amed, Jemeluk Bay | 60 ft | 55 min | -"
  -> Dive(number=14, start=datetime(2026, 6, 15, 8, 5), site="Amed, Jemeluk Bay",
          max_depth_m=18.3, duration_min=55, water_temp_c=None, buddy=None)

"  #15|16.06.2026 10:00 |  Shark's Cave  | 30 m |38 min| -2,5°C "
  -> Dive(number=15, start=datetime(2026, 6, 16, 10, 0), site="Shark's Cave",
          max_depth_m=30.0, duration_min=38, water_temp_c=-2.5, buddy=None)

"#16 | 16.06.2026 10:00 | Site | 0 m | 40 min | 27 °C"
  -> raises ValueError("invalid depth: '0 m'")

"#17 | 31.02.2026 10:00 | Site | 18 m | 40 min | 27 °C"
  -> raises ValueError("invalid start: '31.02.2026 10:00'")
```

Eksemplerne viser kun, hvordan *én* linje parses. De siger ikke noget om `parse_logbook` (spring tomme linjer og `//`
over, og skriv `line N:` i fejlen), så den del kommer typisk først efter en opfølgende prompt. Eksempler er stærke
til format, beskrivelser til regler – og bedst er ofte begge dele.

## Forventede målinger

Det her er **forventninger, ikke målte resultater** – kør øvelsen selv med rigtig Copilot (gerne flere gange, svarene
er ikke deterministiske), og ret tallene til, før kurset kører.

| | 1 vag | 2 præcis | 3 few-shot |
|---|---|---|---|
| pytest-kørsler før grønt | flere | få | få |
| kontroltests (af 18) | færrest – krav, den ikke kender | flest | mange – formatet, men ikke altid reglerne |
| rørt noget andet end `logbook.py`? | oftere | sjældnere ("only change …") | sjældnere |
| filer Copilot slog op | selv søgt: tests, models, docstring | de vedhæftede | blandet |

Er der ikke forskel, så sig det ærligt i plenum og tal om, hvorfor (stærk model, tydelig docstring, tests som
specifikation). Pointen er den samme.

## Typiske fejl

- **Kommaet i stednavnet** ("Tulamben, USAT Liberty") – en parser, der splitter på `,` i stedet for `|`.
- **Feet glemmes eller afrundes forkert** (`int()` i stedet for `round(..., 1)`).
- **`26,5°C` uden mellemrum** fejler med et for stramt regulært udtryk.
- **Negativ temperatur tolkes som "ukendt"** eller afvises, fordi `-` behandles som markøren for ukendt.
- **Dybde eller varighed på 0 accepteres** – ikke i docstringen, kun i dykkerklubbens krav.
- **Fejlmeddelelsen nævner ikke feltet** – fx Pythons egen `time data '…' does not match format …` fra `strptime`.
- **Linjenummeret tæller kun ikke-tomme linjer** – `test_logbook_error_names_the_line` forventer det fysiske
  linjenummer.
- **Copilot retter testene** i stedet for koden. Derfor "rør ikke testene" i prompten – og review diff'en
  (`git diff --stat`).

## Opsamling (plenum, 3 min)

Indsaml tallene: hver deltager melder pytest-kørsler og kontroltests for de tre varianter, og instruktøren skriver
medianen pr. variant op. Enkelte kørsler varierer, men en hel sal giver et stabilt billede.

Pointer:

- Grøn betyder, at testene er opfyldt, ikke at kravene er. Det, testene ikke dækker, kommer kun med via prompten
  eller via review.
- En præcis prompt giver typisk færre runder, mindre sidevirkning og flere opfyldte krav.
- Few-shot er stærkest, når formatet er lettere at vise end at beskrive. Præcis prompt vinder, når der er regler
  (fejlhåndtering, afrunding). Bedst er ofte begge dele.
- Agent finder selv konteksten, når du ikke vedhæfter den – men `#`-filer er billigere og mere styrede.
- Ny chat, når emnet skifter – historikken er kontekst.
