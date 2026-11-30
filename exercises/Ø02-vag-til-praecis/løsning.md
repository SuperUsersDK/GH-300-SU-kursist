# Ø02 – løsning

## Et godt resultat

`divelog/logbook.py` som i `løsning/divelog/logbook.py` (regulære udtryk for dybde, varighed og temperatur; feet
regnes om og afrundes til én decimal; linjenummer i fejlen). Alle 10 tests er grønne.

### Prompt 2 – præcis (mål, kontekst, krav)

Start en ny chat i Agent, og vedhæft filerne med `#`:

```
Implement parse_logbook_line and parse_logbook in #logbook.py.
The line format is documented in the module docstring. Return the Dive dataclass from #models.py.
Requirements: accept comma or point as decimal separator, convert feet to metres rounded to 1 decimal,
"-" means unknown temperature (None), the buddy field is optional. Raise ValueError for invalid fields;
parse_logbook must prefix errors with "line N: ". Skip blank lines and lines starting with "//".
The tests in #test_logbook.py must pass without changes. Use only the standard library.
```

Den har et **mål** (to funktioner i en bestemt fil), **kontekst** (docstringen, `Dive`, testene) og **krav**
(decimaler, feet, `-`, `buddy`, `ValueError`, linjenummer). Den fortæller ikke formatet linje for linje – det står
allerede i docstringen.

### Prompt 3 – few-shot (eksempler i stedet for beskrivelse)

Fortryd ændringerne, start en ny chat, og giv eksempler på input → forventet resultat. Eksemplerne her er valgt, så
de dækker de svære variationer: komma i stednavnet, feet, ukendt temperatur, manglende mellemrum og en ugyldig enhed.

```
Implement parse_logbook_line and parse_logbook in #logbook.py. Return the Dive dataclass from #models.py.
The tests in #test_logbook.py must pass without changes.

Examples of input -> expected result:

"#12 | 14.06.2026 09:30 | Tulamben, USAT Liberty | 18,4 m | 52 min | 27 °C | buddy: Ketut"
  -> Dive(number=12, start=datetime(2026, 6, 14, 9, 30), site="Tulamben, USAT Liberty",
          max_depth_m=18.4, duration_min=52, water_temp_c=27.0, buddy="Ketut")

"#14 | 15.06.2026 08:05 | Amed, Jemeluk Bay | 60 ft | 55 min | -"
  -> Dive(number=14, start=datetime(2026, 6, 15, 8, 5), site="Amed, Jemeluk Bay",
          max_depth_m=18.3, duration_min=55, water_temp_c=None, buddy=None)

"  #15|16.06.2026 10:00 |  Shark's Cave  | 30 m |38 min| 26,5°C "
  -> Dive(number=15, start=datetime(2026, 6, 16, 10, 0), site="Shark's Cave",
          max_depth_m=30.0, duration_min=38, water_temp_c=26.5, buddy=None)

"#16 | 16.06.2026 10:00 | Site | 18 yards | 40 min | 27 °C"
  -> raises ValueError
```

Eksemplerne viser kun, hvordan *én* linje parses. De siger ikke noget om `parse_logbook` (spring tomme linjer og
`//` over, og skriv `line N:` i fejlen), så den del kommer typisk først i trin 4 som opfølgende prompt, fx
`test_logbook_error_names_the_line fails: the error must say "line 3" – the physical line number, counting blank and
comment lines`. Det er en del af pointen: eksempler er stærke til format, beskrivelser til regler.

## Typiske resultater og fejl

- **Den vage prompt** giver typisk en parser til CSV eller et helt andet format – 0 eller få grønne tests. Copilot
  gættede, fordi der ikke var kontekst (ingen åbne filer, ingen krav).
- **Kommaet i stednavnet** ("Tulamben, USAT Liberty") – en parser, der splitter på `,` i stedet for `|`.
- **Feet glemmes eller afrundes forkert** (`int()` i stedet for `round(..., 1)`).
- **`26,5°C` uden mellemrum** fejler med et for stramt regulært udtryk.
- **Linjenummeret tæller kun ikke-tomme linjer** – `test_logbook_error_names_the_line` forventer det fysiske
  linjenummer.
- **Copilot retter testene** i stedet for koden. Derfor "rør ikke testene" i prompten – og review diff'en.

## Opsamling

Few-shot er stærkest, når formatet er lettere at vise end at beskrive. Den præcise prompt vinder, når der er regler
(fejlhåndtering, afrunding). Bedst er ofte begge dele. Og: ny chat, når emnet skifter – historikken er kontekst.
