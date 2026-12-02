# GH-300 snydeark – GitHub Copilot

Gennemgået 2026-11-26. Copilot ændrer sig hurtigt – ældre guides bruger tit gamle navne. Lær begge, hvor de står.

Tastaturgenveje i guides er ofte skrevet til amerikansk tastatur. Tegn som `[`, `]` og `\` kræver **AltGr** på dansk
tastatur (`[` = AltGr+8, `]` = AltGr+9, `\` = AltGr+<), og AltGr tæller som Ctrl+Alt i Windows – så
genveje som Alt+] og Alt+\ kan ikke tastes. Brug værktøjslinjen eller **F1** (kommandopaletten) i stedet.

## Mere at læse

- Copilot docs: <https://docs.github.com/copilot>
- Nyheder og ændringer: <https://github.blog/changelog/>
- Copilot i VS Code: <https://code.visualstudio.com/docs/copilot/overview>
- Learning paths: *GitHub Copilot Fundamentals Part 1 of 2* og *Part 2 of 2* på Microsoft Learn.

## I VS Code

| Gør | Sådan |
|---|---|
| Accepter / afvis forslag | **Tab** / **Esc** – ét ord: **Ctrl+→** |
| Næste / forrige alternativ | Hold musen over forslaget og brug pilene i værktøjslinjen – eller **F1** → *Show Next / Previous Inline Suggestion* |
| Bed om et forslag | **F1** → *Trigger Inline Suggestion* |
| Egen genvej (dansk tastatur) | **Ctrl+K Ctrl+S** → søg `inlineSuggest` → vælg selv tasterne |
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

- **Code review:** Reviewers → Copilot. Afgiver "Comment" som standard; kan godkende, hvis en admin slår Copilot approvals til. Læser instructions fra PR'ens head-branch. Automatisk via
  rulesets.
- **Copilot in the cloud** (tidligere *coding agent*): tildel et issue til Copilot, Agents-fanen, `@copilot` i en PR
  eller `/delegate` fra CLI'en. Arbejder på `copilot/…`, åbner en PR. Workflows kræver godkendelse; den, der bad om
  opgaven, kan ikke godkende.
- **Spaces:** samlet kontekst (repoer, filer, issues, noter), som Copilot svarer ud fra. Alle planer.
- **PR-resumé:** Copilot-ikonet i PR-beskrivelsen.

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
