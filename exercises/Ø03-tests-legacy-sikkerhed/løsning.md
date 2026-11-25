# Ø03 – løsning

## Et godt resultat

- `tests/test_stats.py` som i `løsning/tests/test_stats.py`. Den finder to fejl i `stats.py`:
  1. `summary([])` crasher (`max()` på en tom sekvens og division med nul) – docstringen lover nuller.
  2. `deepest_dive` returnerer det **sidste** af to lige dybe dyk (`>=`) – docstringen siger det tidligste.
  Rettelsen er i `løsning/divelog/stats.py`.
- `tests/test_legacy_units.py` (karakteriseringstests) er grøn mod den gamle kode *og* efter refaktoreringen.
- `divelog/units.py` som i løsningen; `legacy_units.py` er tynde wrappers, der kalder den.
- `storage.py` bruger parametre (`WHERE site = ?`, `(site,)`) i stedet for en f-string, og `count_by_site` er én
  `GROUP BY`-forespørgsel i stedet for én forespørgsel pr. sted (N+1).

## Typiske fejl

- **Copilot "retter" testen, så den passer til koden.** Testen for tom liste ændres til `pytest.raises(ValueError)`.
  Spørg: hvad siger docstringen? Koden skal følge specifikationen.
- **Svage assertions:** `assert summary(dives)` eller `assert result["dives"] > 0` – de fanger ingenting.
- **Karakteriseringstests, der tester det, koden *burde* gøre** – så er de røde fra start. De skal beskrive nuværende
  adfærd, også fejlene.
- **Refaktoreringen ændrer afrunding** – `units.py` afrunder, og `conv(..., r=0)` giver ikke længere det præcise tal.
- **"Escaping" af apostroffer** (`site.replace("'", "''")`) i stedet for parametre – virker for testen, men er den
  forkerte løsning. Parametre er svaret.

## Opsamling

Eksamen spørger til: tests og kanttilfælde, modernisering af legacy-kode, sample data, sikkerheds- og
performanceforbedringer – og at du stadig selv skal validere. Copilot finder sjældent alt; testene er beviset.
