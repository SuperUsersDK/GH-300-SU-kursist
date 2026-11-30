# Øvelser – GH-300 GitHub Copilot (GH-300)

| Øvelse | Modul | Niveau | Tid | Emne |
|---|---|---|---|---|
| [Ø01](Ø01-foerste-forslag/README.md) | M1 | 1 af 1 | 20 min | Første forslag og fang fejlen |
| [Ø02](Ø02-vag-til-praecis/README.md) | M2 | 1 af 1 | 25 min | Fra vag prompt til præcis |
| [Ø03](Ø03-tests-legacy-sikkerhed/README.md) | M3 | 1 af 1 | 40 min | Tests, legacy-kode og sikkerhed |
| [Ø04](Ø04-agent-mode-og-cli/README.md) | M4 | 1 af 1 | 55 min | Agent mode, instructions og Copilot CLI |
| [Ø05](Ø05-pr-review-og-admin/README.md) | M5 | 1 af 1 | 35 min | Pull request, review og administration |

Alle øvelser foregår i det samme lille projekt, `sample-project/` – en dykkerlog i Python. Du bygger
videre på det hele dagen. Hver øvelse har en `README.md` (opgaven), `start/` (filer, du henter ind i projektet),
`løsning/` (referenceløsning med tests) og `løsning.md` (hvad et godt resultat er, og typiske fejl). Kig først i
løsningen, når du er færdig – eller er gået i stå.

## Det skal du have

- **VS Code** (nyeste version) med udvidelsen **GitHub Copilot** – logget ind med din GitHub-konto.
- **En Copilot-plan.** Copilot Free rækker til Ø01–Ø04. Til Ø05 (Copilot code review på en pull request) skal du have
  en betalt plan (Pro, Pro+, Max, Business eller Enterprise) eller Student. Har du ikke det, så lav Ø05 sammen med en
  sidemand, der har.
- **Python 3.11 eller nyere**, **git** og **GitHub CLI** (`gh`), logget ind (`gh auth login`).
- **Copilot CLI** til Ø04: `winget install GitHub.Copilot` (Windows) eller `npm install -g @github/copilot` (kræver
  Node.js 22+) – se Ø04.

## Opsætning (én gang)

Åbn mappen `sample-project/` i VS Code (**File → Open Folder**) – ikke hele kursusmappen. Så ser Copilot kun
projektet og ikke løsningerne. Åbn en terminal i VS Code (**Ctrl+`**):

> **Hvor læser jeg øvelserne?** Når du har åbnet `sample-project/`, ligger `exercises/` uden for Explorer, og denne
> README forsvinder derfor. Læs øvelserne på GitHub i browseren ved siden af VS Code, eller åbn den ene øvelses
> `README.md` som fil (**Ctrl+O**, derefter **Ctrl+Shift+V** for preview) – gør det, *efter* du har åbnet
> `sample-project/` som mappe. Åbn ikke `løsning/` eller `løsning.md` i VS Code, før du er færdig.

PowerShell (Windows):

```
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r ..\exercises\requirements.txt
python -m pytest
```

bash/zsh (macOS/Linux):

```
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r ../exercises/requirements.txt
python -m pytest
```

Alle tests skal være grønne, før du starter. Vælg `.venv` som Python-fortolker i VS Code, hvis den spørger.

## Hent øvelses startfiler

Fra `sample-project/`, med venv aktiveret:

```
python ../exercises/hent_start.py Ø01
```

(`/` virker også i PowerShell.) Scriptet kopierer øvelsens `start/` ind i projektet, men overskriver aldrig en fil,
der findes i forvejen.

## For instruktøren

`exercises/conftest.py` gør det muligt at teste `start/` og `løsning/` direkte i repoet – én mappe ad gangen:

```
uv run --with-requirements exercises/requirements.txt python -m pytest "exercises/Ø03-tests-legacy-sikkerhed/løsning"
```

`instructor/tjek_alt.py` kører det hele.
