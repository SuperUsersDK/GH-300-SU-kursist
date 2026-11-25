# Ø02 – løsning

## Et godt resultat

`divelog/logbook.py` som i `løsning/divelog/logbook.py` (regulære udtryk for dybde, varighed og temperatur; feet
regnes om og afrundes til én decimal; linjenummer i fejlen). Alle 10 tests er grønne.

En god præcis prompt kan se sådan ud:

```
Implement parse_logbook_line and parse_logbook in #logbook.py.
The line format is documented in the module docstring. Return the Dive dataclass from #models.py.
Requirements: accept comma or point as decimal separator, convert feet to metres rounded to 1 decimal,
"-" means unknown temperature (None), the buddy field is optional. Raise ValueError for invalid fields;
parse_logbook must prefix errors with "line N: ". Skip blank lines and lines starting with "//".
The tests in #test_logbook.py must pass without changes. Use only the standard library.
```

Few-shot-varianten erstatter beskrivelsen af formatet med eksempler:

```
"#14 | 15.06.2026 08:05 | Amed, Jemeluk Bay | 60 ft | 55 min | -"
  -> Dive(number=14, start=datetime(2026, 6, 15, 8, 5), site="Amed, Jemeluk Bay",
          max_depth_m=18.3, duration_min=55, water_temp_c=None, buddy=None)
```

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
