# Ø05 – Pull request, review og administration

**Modul:** M5 · **Niveau:** 1 af 1 · **Tid:** 35 min · **Forudsætninger:** Ø04, `gh auth login`. Trin 2–3 kræver en
plan med Copilot code review (Pro, Pro+, Max, Business, Enterprise eller Student) – ellers arbejd sammen med en
sidemand.

## Formål

Du bruger Copilot på GitHub.com – PR-resumé og code review med jeres egne regler – og øver de administrative opgaver
en org-admin har: content exclusions, audit log og REST API'et til licenser.

## Opgave

Hent øvelsens startfiler ind i projektet (fra `sample-project/`, med dit venv aktiveret):

```
python ../exercises/hent_start.py Ø05
```

Scriptet kopierer kun filer, der ikke findes i forvejen – dit arbejde bliver ikke overskrevet.

Startfilerne indeholder også to **eksempler** i `examples/`: `python-review.instructions.example.md` (trin 3) og
`content-exclusion.example.yml` (trin 4). Ingen af dem bruges, som de ligger. Review-eksemplet kopierer du selv til
`.github/instructions/` og fjerner `.example` fra navnet. YAML-eksemplet viser kun formatet – du skriver dine egne
regler i `admin/content-exclusion.yml`.

1. **Læg projektet på GitHub (5 min).** Fra `sample-project/` – først alt undtagen den nye rapport, så rapporten på
   en branch:

   ```
   git init -b main
   git add .
   git reset divelog/report.py
   git commit -m "divelog with exercises 1-4"
   gh repo create divelog-<dit-navn> --private --source . --push
   git switch -c add-report
   git add divelog/report.py
   git commit -m "Add text report"
   git push -u origin add-report
   gh pr create --fill
   ```

2. **Resumé og review (10 min).** Åbn PR'en i browseren (`gh pr view --web`). Lad Copilot skrive beskrivelsen (Copilot-
   ikonet i beskrivelsesfeltet). Bed derefter om et review: **Reviewers → Copilot**. Hvor mange af problemerne i
   `report.py` finder den? Hvad slags review afgiver den (Comment, Approve eller Request changes)?
3. **Jeres egne review-regler (7 min).** Opret `.github/instructions/python-review.instructions.md` i
   `sample-project/` med `applyTo: "**/*.py"` og 4–6 regler, I vil have håndhævet (hemmeligheder i kode, `os.system`,
   bare `except:` …). Commit og push på **samme branch**, og bed om et nyt review (knappen ved Copilots navn). Hvad
   ændrede sig?

   Vil du starte fra eksemplet (fra `sample-project/`, mens du står på branchen `add-report`):

   PowerShell (Windows):

   ```
   New-Item -ItemType Directory .github\instructions -Force
   Copy-Item examples\python-review.instructions.example.md .github\instructions\python-review.instructions.md
   ```

   bash/zsh (macOS/Linux):

   ```
   mkdir -p .github/instructions
   cp examples/python-review.instructions.example.md .github/instructions/python-review.instructions.md
   ```

   Slet kommentaren øverst i filen, tilføj dine egne regler, og commit og push.
4. **Content exclusions (4 min).** Udfyld `admin/content-exclusion.yml` efter opgaven i filen. Formatet vises i
   `examples/content-exclusion.example.yml` (med andre stier end dem, du skal bruge). Du skal ikke gemme det på
   GitHub – content exclusions kræver Business eller Enterprise.
5. **Licenser og audit log (9 min).** `admin/seats.json` er svaret fra `GET /orgs/{org}/copilot/billing/seats`, og
   `admin/audit-log.json` er en audit log-eksport. Implementér `admin/copilot_admin.py` med Copilot, så
   `tests/test_copilot_admin.py` er grøn, og skriv selv testen til `copilot_events` (TODO i testfilen). Kør rapporten:
   `python -m admin.copilot_admin admin/seats.json admin/audit-log.json --today 2026-11-25`.

## Når du er færdig

- Du har en PR med Copilot-resumé og to Copilot-reviews – før og efter jeres instructions-fil.
- `admin/content-exclusion.yml` har regler på repo- og org-niveau.
- `python -m pytest` er grøn, og rapporten viser tre inaktive licenser.

## Hvis du har ekstra tid

- Bed Copilot rette fundene fra reviewet i PR'en – eller skriv `@copilot please fix the review comments` i en
  kommentar, hvis du har Copilot in the cloud.
- Slå automatisk review til for repoet: **Settings → Rules → Rulesets → New branch ruleset →** "Automatically request
  Copilot code review".
- Find i docs, hvilke af Copilot-REST-endpoints en almindelig bruger kan kalde, og hvilke der kræver org-ejer.
