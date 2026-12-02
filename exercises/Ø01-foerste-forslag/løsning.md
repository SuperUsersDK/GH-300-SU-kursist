# Ø01 – løsning

## Et godt resultat

`divelog/intervals.py` som i `løsning/divelog/intervals.py`:

```python
if following.start < previous.end:
    raise ValueError(...)
return following.start - previous.end
...
return surface_interval(previous, following) < limit
```

Alle 7 tests i `tests/test_intervals.py` er grønne. Deltageren kan forklare, at Copilot gætter ud fra docstring,
navne og åbne filer – og at det var testene, ikke koden, der viste, om gættet var rigtigt.

## Typiske fejl

- **`previous.start + previous.duration`** – opfundet felt. `Dive` har `duration_min` (minutter, ikke en `timedelta`)
  og egenskaben `end`. Det er det mest almindelige forslag, også med `models.py` åben og `previous.end` i docstringen:
  inline-forslag følger ikke altid docstring eller åbne faner. Resten af forslaget er ofte rigtigt, så koden *ser*
  korrekt ud. Fanges af alle tests med `AttributeError`. Pointen er at læse fejlmeddelelsen og slå feltet op i
  `models.py` – ikke at gætte videre.
- **`following.start - previous.start`** – glemmer dykkets varighed. Fanges af den første test. `Dive.end` findes i
  `models.py`; har man den fil åben, kan det hjælpe, men det er ingen garanti (kontekst hjælper, men validering er
  stadig nødvendig).
- **`(following.start - previous.end).seconds`** – `.seconds` er kun sekund-delen og ignorerer dage. Fanges af
  `test_interval_longer_than_a_day`.
- **`<=` i stedet for `<`** i `is_repetitive_dive` – præcis 6 timer er ikke et gentaget dyk. Fanges af
  `test_repetitive_when_shorter_than_six_hours`.
- **Ingen `ValueError` ved overlap** – forslaget returnerer en negativ `timedelta`. Fanges af
  `test_overlapping_dives_raise`.
- **Intet forslag kommer:** Copilot er ikke logget ind, filen er udelukket (content exclusion – kun org-planer), eller
  inline-forslag er slået fra for Python. Tjek statusikonet, og prøv **F1** → *Trigger Inline Suggestion* for at bede om et forslag.

## Opsamling (plenum, 2 min)

Spørg: Hvem fik et forslag, der var rigtigt første gang? Hvem fik et forkert? Pointen: *validate AI
output* – med tests, review og egen forståelse. Copilot er en "pair programmer", ikke en autopilot.

Forklar også, hvorfor inline både hjælper og fejler:

- **Det hjælper**, når mønsteret er almindeligt og tæt på markøren: en docstring, der beskriver en lille funktion,
  og navne, der passer til resten af filen. Det sparer tastning, og forslaget kan accepteres ét ord ad gangen.
- **Det fejler ofte**, fordi inline-forslag skal komme på et øjeblik. Så bruger de en begrænset kontekst (filen, du
  står i, og nogle åbne faner) i stedet for en grundig læsning af hele projektet. Modellen forudsiger sandsynlig tekst.
  Den kører ikke koden, slår ikke definitioner op og tjekker ikke, at `previous.duration` findes. Resultatet ser derfor
  ofte rigtigt ud, uden at være det.
- **Forslagene er ikke deterministiske.** Samme sted kan give forskellige forslag, så en fejl kommer og går. Tests
  er det eneste, der virker hver gang.
- **Chat og agent mode** er bedre, når forslaget skal passe til resten af koden: de kan slå filer op (`#file`,
  `#codebase`) og køre tests. Det kommer i M2 og M4.
