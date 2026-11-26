# Ø04 – Agent mode, instructions og Copilot CLI

**Modul:** M4 · **Niveau:** 1 af 1 · **Tid:** 55 min · **Forudsætninger:** Ø03. Til trin 5: Copilot CLI installeret
(trin 4).

## Formål

Du giver Copilot faste regler for projektet (instructions), lader agenten bygge en funktion på tværs af flere filer
og kører en agent i terminalen med Copilot CLI. Du styrer og reviewer – agenten laver arbejdet.

## Opgave

Hent øvelsens startfiler ind i projektet (fra `sample-project/`, med dit venv aktiveret):

```
python ../exercises/hent_start.py Ø04
```

Scriptet kopierer kun filer, der ikke findes i forvejen – dit arbejde bliver ikke overskrevet.

1. **Instructions (5 min).** Opret `.github/copilot-instructions.md` med 5–8 korte regler for projektet, fx: Python
   3.11, type hints, kun standardbiblioteket, pytest-tests til ny kode, engelske navne og kommentarer, kør
   `python -m pytest` før du siger, at du er færdig. Tjek i chatten, at filen bruges (den står under *References* i
   svaret).
2. **Agent mode (20 min).** Ny chat i **Agent**. Bed om: *Implement `divelog/export.py` and an `export` subcommand in
   `cli.py` so that `tests/test_export.py` passes. Do not change the tests.* Følg med: hvilke filer læser og ændrer
   den? Hvilke kommandoer vil den køre – godkend dem bevidst. Review diff'en, før du beholder ændringerne
   (**Keep**/**Undo**). Prøv `python -m divelog export data/dives.csv --format csv`.
3. **En custom agent (10 min).** Opret `.github/agents/test-reviewer.agent.md` med en `description` og instruktioner:
   den må kun læse og skal pege på kanttilfælde, testene mangler – ikke rette noget. Vælg den i agent-vælgeren, og
   kør den på `tests/test_export.py`. Bed bagefter din almindelige agent om at bruge den som *subagent* til at
   reviewe testene.
4. **Installér Copilot CLI (5 min, hvis du ikke har den).**

   ```
   winget install GitHub.Copilot              # Windows
   npm install -g @github/copilot             # alle platforme, kræver Node.js 22+
   brew install copilot-cli                   # macOS (Homebrew)
   ```

   Start den i `sample-project/` med `copilot`, sig ja til at stole på mappen, og log ind med `/login`.
5. **Copilot CLI (15 min).** Bed i CLI'en om: *Create scripts/split_by_year.py that splits a dive CSV export like
   data/dives.csv into one file per year (dives-2026.csv, …) with the same header, plus a pytest test.* Godkend
   tool-kald bevidst (læs, hvad den vil køre). Kør scriptet med `!python scripts/split_by_year.py data/dives.csv --out
   out` direkte i CLI'en. Se forbruget med `/usage`. Afslut med `/exit`, start igen med `copilot --continue`, og se,
   at sessionen fortsætter.

## Når du er færdig

- `python -m pytest` er grøn, inkl. `tests/test_export.py` og testen for `split_by_year`.
- `.github/copilot-instructions.md` og `.github/agents/test-reviewer.agent.md` findes.
- Du kan forklare, hvornår du vil bruge inline-forslag, Ask, Agent, Copilot CLI og Copilot in the cloud.

## Hvis du har ekstra tid

- Kør en enkelt opgave uden interaktion: `copilot -p "List the functions in divelog/stats.py without tests" --allow-tool 'shell(python)'`.
- Se dine MCP-servere i CLI'en med `/mcp`. Bed GitHub MCP-serveren om at liste dine åbne issues.
- Tilføj et `--site`-filter til `export` med en prompt-fil (`.github/prompts/add-cli-option.prompt.md`).
