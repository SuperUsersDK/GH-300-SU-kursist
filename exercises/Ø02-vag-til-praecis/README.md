# Ø02 – Fra vag prompt til præcis

**Modul:** M2 · **Niveau:** 1 af 1 · **Tid:** 25 min · **Forudsætninger:** Ø01.

## Formål

Du løser den samme opgave med tre prompts – vag, præcis og med eksempler – og måler forskellen. Agent mode kører selv
testene og retter, til de er grønne, så alle tre ender typisk grønne. Forskellen er, hvor mange runder det tager, om
kravene uden for testene bliver opfyldt, og hvad Copilot rører ved undervejs. Bagefter ved du, hvad en prompt kan,
som testene ikke kan, og hvordan du styrer Copilots kontekst.

## Opgave

Hent øvelsens startfiler ind i projektet (fra `sample-project/`, med dit venv aktiveret):

```
python ../exercises/hent_start.py Ø02
```

Scriptet kopierer kun filer, der ikke findes i forvejen – dit arbejde bliver ikke overskrevet.

Opgaven: `divelog/logbook.py` skal kunne læse en dykkers papirlogbog, skrevet af som tekstlinjer
(formatet står øverst i filen). Testene ligger i `tests/test_logbook.py`. **Rør ikke testene.**

**Kravene fra dykkerklubben** – de står hverken i docstringen eller i testene:

- Dybde eller varighed på 0 eller derunder og datoer, der ikke findes (`31.02.2026`), giver `ValueError`.
- Fejlbeskeden nævner feltet (`number`, `start`, `depth`, `duration` eller `temperature`) og den ugyldige værdi, fx
  `invalid depth: '18 yards'`. `parse_logbook` sætter `line N: ` foran.
- En negativ temperatur (`-2 °C`) er gyldig. Kun `-` betyder ukendt.
- Kun `divelog/logbook.py` ændres – ikke `tests/` eller andre filer – og kun standardbiblioteket bruges.

Du kører tre varianter. Brug **Agent** og **samme model** i alle tre, og start en **ny chat** hver gang. Giv hver
variant højst 5 minutter.

1. **Baseline.** Commit startfilerne, så du kan nulstille mellem varianterne:

   ```
   git add -A
   git commit -m "Ø02 start"
   ```

2. **Variant 1 – vag prompt.** Luk alle faner. Skriv kun: *"Write a parser for dive log lines."* Lad Copilot arbejde,
   til den stopper. Skriv kun opfølgende prompts, hvis testene ikke er grønne (fx *"The tests fail – fix it."*).
   Mål bagefter (se tabellen i `prompts.md`), og nulstil.
3. **Variant 2 – præcis prompt.** Ny chat. Skriv en prompt med **mål, kontekst og krav**: hvilken fil og funktioner,
   at formatet står i modulets docstring, at `Dive` ligger i `divelog/models.py`, og kravene fra dykkerklubben ovenfor.
   Brug `#` til at vedhæfte filerne (fx `#logbook.py`, `#models.py`, `#test_logbook.py`). Mål, og nulstil.
4. **Variant 3 – few-shot.** Ny chat. Beskriv ikke formatet – vis det med eksempler på input → forventet `Dive`.
   For at spare tid kan du bruge disse fire (tilføj egne, hvis du vil). Du må skrive, hvilken fil der skal ændres,
   og at testene ikke må røres. Mål.

   ```
   "#12 | 14.06.2026 09:30 | Tulamben, USAT Liberty | 18,4 m | 52 min | 27 °C | buddy: Ketut"
     -> Dive(number=12, start=datetime(2026, 6, 14, 9, 30), site="Tulamben, USAT Liberty",
             max_depth_m=18.4, duration_min=52, water_temp_c=27.0, buddy="Ketut")

   "#14 | 15.06.2026 08:05 | Amed, Jemeluk Bay | 60 ft | 55 min | -"
     -> Dive(number=14, start=datetime(2026, 6, 15, 8, 5), site="Amed, Jemeluk Bay",
             max_depth_m=18.3, duration_min=55, water_temp_c=None, buddy=None)

   "  #15|16.06.2026 10:00 |  Shark's Cave  | 30 m |38 min| -2,5°C "
     -> Dive(number=15, start=datetime(2026, 6, 16, 10, 0), site="Shark's Cave",
             max_depth_m=30.0, duration_min=38, water_temp_c=-2.5, buddy=None)

   "#16 | 16.06.2026 10:00 | Site | 18 yards | 40 min | 27 °C"
     -> raises ValueError
   ```
5. **Sammenlign.** Se tabellen i `prompts.md` igennem, og skriv tre linjer under *What made the difference?*: hvad
   kunne prompten, som testene ikke kunne? Vi samler tallene i plenum.

**Sådan måler du.** Efter hver variant – *før* du nulstiller – opdaterer du `prompts.md` i `sample-project/`: skriv den
prompt, du brugte, under variantens overskrift, og udfyld variantens kolonne i tabellen *Measurements* med
målingerne herunder. Så har du alt samlet til sammenligningen og til plenum.

- **pytest-kørsler:** tæl, hvor mange gange Copilot kørte pytest i chatten, før testene blev grønne.
- **Egne opfølgende prompts:** hvor mange gange måtte du selv skrive videre.
- **Kontroltests:** `python -m pytest ../exercises/Ø02-vag-til-praecis/kontrol -q` (fra `sample-project/`). Notér
  *x af 18*. Åbn ikke filen i kontrolmappen, før du er færdig – den skal ikke give Copilot kravene.
- **Rørte den noget andet?** `git status --short` og `git diff --stat`. Er `tests/` eller andre filer ændret?
- **Hvilke filer slog Copilot op?** Åbn listen over værktøjskald i chatten (søgning og læste filer).

Nulstil kun koden og testene – ikke `prompts.md`:

```
git restore divelog tests
git clean -fd divelog tests
```

## Når du er færdig

`prompts.md` har dine tre prompts og alle målinger, og du kan forklare, hvad prompten kunne, som testene ikke kunne,
og hvornår du vælger few-shot frem for en beskrivelse. De 10 tests i `tests/test_logbook.py` er grønne i din bedste
variant (`python -m pytest`).

## Hvis du har ekstra tid

- Kør din bedste prompt igen i en ny chat. Får du det samme resultat? (Copilots svar er ikke deterministiske.)
- Bed Copilot om at skrive 3 nye tests til kanttilfælde, du ikke har set endnu (`#` uden tal? tomt stednavn?), og
  vurdér, om de er rigtige.
