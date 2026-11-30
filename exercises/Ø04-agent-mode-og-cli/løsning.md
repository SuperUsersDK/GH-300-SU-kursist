# Ø04 – løsning

## Et godt resultat

- `.github/copilot-instructions.md`, `.github/agents/test-reviewer.agent.md` (og evt.
  `.github/prompts/add-cli-option.prompt.md`) som i `løsning/.github/`.
- `divelog/export.py` og `export`-kommandoen i `divelog/cli.py` som i `løsning/divelog/`. `tests/test_export.py` er
  grøn (løsningen har en ekstra test til `--site`).
- `scripts/split_by_year.py` med en test, som i `løsning/scripts/` og `løsning/tests/test_split_by_year.py`.
- Deltageren kan forklare værktøjsvalget: inline til det, du selv skriver; Ask til at forstå; Agent til opgaver over
  flere filer med test-kørsel; CLI til terminalarbejde, scripts og lange sessioner; cloud til asynkrone opgaver, der
  ender i en pull request.

## Typiske fejl

- **Agenten ændrer testene** – står det i instructions ("never change an existing test"), sker det sjældnere.
  Review altid diff'en.
- **Instructions-filen bruges ikke**: forkert sti (skal ligge i `.github/` i den åbne mappe – åbn `sample-project/`,
  ikke kursusmappen, og læg filen i `sample-project/.github/`), eller brug af instructions-filer er slået fra i
  indstillingerne.
- **Eksemplet er ikke kopieret og omdøbt**: `examples/copilot-instructions.example.md` og
  `examples/test-reviewer.agent.example.md` læses ikke af Copilot. De skal kopieres til `.github/` og have `.example`
  fjernet fra navnet.
- **Custom agent dukker ikke op**: filen skal hedde `*.agent.md` og ligge i `.github/agents/`. Genindlæs vinduet.
- **`json.dumps` uden `ensure_ascii=False`** – "Øresund" bliver til `Øresund`. Testen fanger det.
- **CSV-runden fejler**, fordi `None` skrives som `"None"` i stedet for en tom celle.
- **CLI'en vil ikke starte**: Node.js er ældre end 22 (`node --version`), eller der er ikke logget ind (`/login`).
  På en firma-licens skal en admin have slået Copilot CLI-politikken til.
- **`--allow-all`/`--yolo` uden at tænke** – giver agenten lov til alt. Brug `--allow-tool` med smalle regler, og
  start aldrig CLI'en i din hjemmemappe.
