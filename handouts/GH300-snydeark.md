# GH-300 snydeark – GitHub Copilot

Gennemgået 2026-11-25. Copilot ændrer sig hurtigt – eksamen kan halte efter produktet. Lær begge navne, hvor de står.

**Mine to svage domæner (fra prøveeksamen):** 1. ____________________ 2. ____________________

## Eksamen

- 100 minutter, bestået ved 700 (skala 1–1000). Engelsk, spansk, portugisisk (Brasilien), koreansk og japansk.
  Proctored online eller i testcenter via Pearson VUE.
- Domæner (skills measured pr. 7. august 2026): Responsible AI 15–20 % · **Use Copilot features 25–30 %** · Data og
  arkitektur 10–15 % · Prompt engineering 10–15 % · Produktivitet 10–15 % · Privacy, content exclusions og
  safeguards 10–15 %.
- Gratis practice assessment: <https://learn.microsoft.com/credentials/certifications/github-copilot/>
- Study guide: <https://aka.ms/GH300-StudyGuide> · Eksamens-sandkasse: <https://aka.ms/examdemo>
- Learning paths: *GitHub Copilot Fundamentals Part 1 of 2* og *Part 2 of 2* på Microsoft Learn.

## I VS Code

| Gør | Sådan |
|---|---|
| Accepter / afvis forslag | **Tab** / **Esc** – ét ord: **Ctrl+→** |
| Næste / forrige alternativ | **Alt+]** / **Alt+[** |
| Bed om et forslag | **Alt+\\** |
| Åbn Chat | **Ctrl+Alt+I** (macOS **⌃⌘I**) |
| Vælg agent | **Ask** (spørg), **Plan** (plan uden ændringer), **Agent** (ændrer filer, kører kommandoer) |
| Vedhæft kontekst | `#` + fil eller symbol, `#codebase`, `#fetch` (web) |
| Ny chat | **+** øverst i Chat – historikken er kontekst |

## Tilpasning (filer i repoet)

| Fil | Hvad |
|---|---|
| `.github/copilot-instructions.md` (eller `AGENTS.md`) | regler for hele repoet |
| `.github/instructions/*.instructions.md` | regler for stier (`applyTo: "**/*.py"`) – også til code review |
| `.github/prompts/*.prompt.md` | genbrugelige prompts, køres med `/navn` |
| `.github/agents/*.agent.md` | custom agents (navn, beskrivelse, tools, model) – kan bruges som subagents |
| `.mcp.json` (`mcpServers`) / `.vscode/mcp.json` (`servers`) | MCP-servere |

## Copilot CLI

| Gør | Sådan |
|---|---|
| Installér | `winget install GitHub.Copilot` · `npm install -g @github/copilot` (Node 22+) · `brew install copilot-cli` |
| Start / log ind | `copilot` · `/login` |
| Én prompt uden interaktion | `copilot -p "…"` (+ `--allow-tool 'shell(git:*)'` = alle git-kommandoer, `'shell(git status)'` = kun den, `--deny-tool 'shell(rm)'`) |
| Fortsæt sidste session | `copilot --continue` · vælg: `copilot --resume` · i CLI'en: `/resume` |
| Kontekst og shell | `@fil` · `#123` (issue/PR) · `!kommando` kører i shell uden modellen |
| Nyttige kommandoer | `/model` · `/plan` · `/mcp` · `/agent` · `/delegate` (til cloud) · `/usage` · `/clear` · `/review` |
| Tilstande | **Shift+Tab**: standard → plan → autopilot |

Den gamle `gh copilot suggest/explain`-extension er udfaset (oktober 2025).

## GitHub.com

- **Code review:** Reviewers → Copilot. Afgiver kun "Comment". Læser instructions fra PR'ens head-branch. Automatisk via
  rulesets.
- **Copilot in the cloud** (tidligere *coding agent*): tildel et issue til Copilot, Agents-fanen, `@copilot` i en PR
  eller `/delegate` fra CLI'en. Arbejder på `copilot/…`, åbner en PR. Workflows kræver godkendelse; den, der bad om
  opgaven, kan ikke godkende.
- **Spaces:** samlet kontekst (repoer, filer, issues, noter), som Copilot svarer ud fra. Alle planer.
- **PR-resumé:** Copilot-ikonet i PR-beskrivelsen.
- **Spark:** udfaset i august 2026 – kan stadig stå i eksamens skills outline.

## Organisation og privacy

- **Politikker:** Org → Settings → Copilot → Policies (features, modeller, code review, CLI, MCP). Enterprise →
  AI controls låser for alle org'er.
- **Content exclusions** (Business/Enterprise): repo, org og enterprise. Repo: liste af stier (`"/data/**"`,
  `"secrets.json"`). Org: `"*":` eller reponavn → stier. Op til 30 min (Reload Window). Dækker ikke symlinks,
  remote-filsystemer, IDE-typeinfo og tredjeparts-MCP-servere.
- **Public code:** "Suggestions matching public code" → Block (forslag, der matcher GitHubs indeks over
  offentlig kode, filtreres) eller Allow (med code referencing: URL og licens).
- **Audit log:** `action:copilot` – licenser, politikker, content exclusions. Ingen prompts. 180 dage.
- **REST:** `GET /orgs/{org}/copilot/billing/seats` · `POST`/`DELETE .../billing/selected_users` og `.../selected_teams`.
- **Data:** Business/Enterprise-data bruges ikke til træning. Free/Pro/Pro+/Max: bruges til træning, medmindre du
  fravælger det. Prompts fra IDE og CLI gemmes ikke som standard.
- **Ejerskab:** du ejer det, du laver med Copilot – og har ansvaret for det, inkl. licens og sikkerhed.

## Planer (november 2026)

Free · Student · Pro $10 · Pro+ $39 · Max $100 · Business $19/bruger · Enterprise $39/bruger. Siden 1. juni 2026
betales chat og agenter i **AI credits** (tidligere *premium requests*); inline-forslag koster ikke credits på
betalte planer.
