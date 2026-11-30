# Ø03 – Tests, legacy-kode og sikkerhed

**Modul:** M3 · **Niveau:** 1 af 1 · **Tid:** 40 min · **Forudsætninger:** Ø02.

## Formål

Du bruger Copilot til tre hverdagsopgaver: skrive tests med edge cases, modernisere legacy-kode uden at ændre
adfærden og finde og rette et sikkerhedshul.

## Opgave

Hent øvelsens startfiler ind i projektet (fra `sample-project/`, med dit venv aktiveret):

```
python ../exercises/hent_start.py Ø03
```

Scriptet kopierer kun filer, der ikke findes i forvejen – dit arbejde bliver ikke overskrevet.

1. **Tests til `stats.py` (13 min).** Markér funktionerne i `divelog/stats.py`, og bed Copilot (Agent eller Ask) om
   pytest-tests i `tests/test_stats.py`. Bed specifikt om **edge cases ud fra docstrings** (tom liste, ét dyk, lige
   dybde) og **præcise assertions** (hele resultatet, ikke bare `is not None`). Kør testene. Der er en fejl i *koden*,
   ikke i testen. Hvis den ikke allerede er rettet, så find den og ret `stats.py`.
2. **Karakteriseringstests (7 min).** `divelog/legacy_units.py` er gammel og "virker". Bed Copilot om tests, der
   fastlåser det, koden gør **i dag** (`tests/test_legacy_units.py`) – også det mærkelige (`conv(10, 9)` giver
   `None`). De skal være grønne mod den gamle kode, før du ændrer noget.
3. **Modernisér (10 min).** Implementér `divelog/units.py` (navngivne funktioner, type hints, `ValueError` i stedet for
   `None`) med Copilot, så `tests/test_units.py` bliver grøn. Lad derefter `legacy_units.py` kalde `units.py`, så der
   kun er én implementering. Dine karakteriseringstests skal stadig være grønne.
4. **Sikkerhed (10 min).** Bed Copilot om et **security review** af `divelog/storage.py`. Kør
   `tests/test_storage_security.py` (rød), og ret koden med Copilots hjælp. Spørg også, om `count_by_site` kan gøres
   hurtigere.

## Når du er færdig

`python -m pytest` er helt grøn: dine egne `test_stats.py` og `test_legacy_units.py`, de udleverede `test_units.py`
og `test_storage_security.py`. Du kan sige, hvilke fejl dine tests fandt i `stats.py`, og hvorfor en f-string i SQL
er farlig.

## Hvis du har ekstra tid

- Bed Copilot om at generere 1.000 realistiske testdyk (sample data) som CSV, og kør `python -m divelog summary` på dem.
- Bed Copilot om docstrings til `storage.py` og en kort `docs/storage.md` – og ret det, der ikke passer.
