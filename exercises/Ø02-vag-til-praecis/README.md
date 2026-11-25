# Ø02 – Fra vag prompt til præcis

**Modul:** M2 · **Niveau:** 1 af 1 · **Tid:** 25 min · **Forudsætninger:** Ø01.

## Formål

Du skriver den samme opgave som tre forskellige prompts – vag, præcis og med eksempler – og måler forskellen med
tests. Bagefter ved du, hvad der gør en prompt god, og hvordan du styrer Copilots kontekst.

## Opgave

Hent øvelsens startfiler ind i projektet (fra `sample-project/`, med dit venv aktiveret):

```
python ../exercises/hent_start.py Ø02
```

Scriptet kopierer kun filer, der ikke findes i forvejen – dit arbejde bliver ikke overskrevet.

Opgaven: `divelog/logbook.py` skal kunne læse en dykkers papirlogbog, skrevet af som tekstlinjer
(formatet står øverst i filen). Testene ligger i `tests/test_logbook.py`. **Rør ikke testene.**

1. **Vag prompt (zero-shot).** Luk alle faner. Start en ny chat (**+** øverst i Chat) i **Agent**, og skriv kun:
   *"Write a parser for dive log lines."* Se, hvad den laver. Kør `python -m pytest tests/test_logbook.py`, og notér
   resultatet i `prompts.md`. Fortryd ændringerne bagefter (**Undo** i chatten), så `logbook.py` er tilbage ved start.
2. **Præcis prompt.** Ny chat. Skriv en prompt med **mål, kontekst og krav**: hvilken fil og funktion, at formatet
   står i modulets docstring, at `Dive` ligger i `divelog/models.py`, at testene i `tests/test_logbook.py` skal bestå
   uden at ændres, og fejlhåndtering (`ValueError`). Brug `#` til at vedhæfte filerne (fx `#logbook.py`,
   `#models.py`, `#test_logbook.py`). Kør testene, og notér.
3. **Few-shot.** Fortryd igen, og prøv en prompt, der i stedet for den lange beskrivelse giver **2–3 eksempler** på
   input → forventet `Dive` (tag dem fra testene eller lav dine egne – fx en linje i fod og en uden buddy). Kør
   testene, og notér.
4. **Ret til grønt.** Behold den bedste version, og få resten af testene grønne – med opfølgende prompts i den samme
   chat ("test_logbook_error_names_the_line fails: …"). Læg mærke til, at chatten husker de tidligere beskeder.
5. **Sammenlign.** Skriv tre linjer under *What made the difference?* i `prompts.md`: hvad gjorde den største forskel
   – konteksten, kravene eller eksemplerne?

## Når du er færdig

`python -m pytest` er grøn – inklusive de 10 tests i `tests/test_logbook.py` – og `prompts.md` viser dine tre prompts
med resultat. Du kan forklare forskellen på zero-shot og few-shot, og hvornår du vil starte en ny chat.

## Hvis du har ekstra tid

- Bed Copilot om at skrive 3 nye tests til kanttilfælde, du ikke har set endnu (negativ temperatur? `#` uden tal?), og
  vurdér, om de er rigtige.
- Gem din bedste prompt som en prompt-fil, `.github/prompts/parse-format.prompt.md`, og kør den med `/parse-format` i
  chatten (se M4).
