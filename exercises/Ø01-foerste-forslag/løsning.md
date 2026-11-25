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

- **`following.start - previous.start`** – glemmer dykkets varighed. Fanges af den første test. `Dive.end` findes i
  `models.py`; har man den fil åben, rammer forslaget oftere rigtigt (kontekst!).
- **`(following.start - previous.end).seconds`** – `.seconds` er kun sekund-delen og ignorerer dage. Fanges af
  `test_interval_longer_than_a_day`.
- **`<=` i stedet for `<`** i `is_repetitive_dive` – præcis 6 timer er ikke et gentaget dyk. Fanges af
  `test_repetitive_when_shorter_than_six_hours`.
- **Ingen `ValueError` ved overlap** – forslaget returnerer en negativ `timedelta`. Fanges af
  `test_overlapping_dives_raise`.
- **Intet forslag kommer:** Copilot er ikke logget ind, filen er udelukket (content exclusion – kun org-planer), eller
  inline-forslag er slået fra for Python. Tjek statusikonet, og prøv **Alt+\\** for at bede om et forslag.

## Opsamling (plenum, 2 min)

Spørg: Hvem fik et forslag, der var rigtigt første gang? Hvem fik et forkert? Pointen til eksamen: *validate AI
output* – med tests, review og egen forståelse. Copilot er en "pair programmer", ikke en autopilot.
