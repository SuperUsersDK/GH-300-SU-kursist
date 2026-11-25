# GH-300 prøveeksamen – 20 spørgsmål

Ét svar pr. spørgsmål, medmindre der står "vælg to". Ca. 45 sekunder pr. spørgsmål. Uden Copilot og uden noter.

Spørgsmålenes fordeling ligger inden for eksamensguidens vægtintervaller: D1 Responsible AI (3) · D2 Features (6) · D3 Data og arkitektur (3) ·
D4 Prompt engineering (2) · D5 Produktivitet (3) · D6 Privacy og safeguards (3).

**1. (D1)** Hvilken er IKKE et af Microsofts principper for ansvarlig AI?
A) Transparency  B) Profitability  C) Inclusiveness  D) Accountability

**2. (D1)** Copilot foreslår en funktion, der hasher passwords. Den kompilerer, og testene er grønne. Hvad gør du?
A) Accepterer – testene er grønne
B) Accepterer – Copilot er trænet på kode af høj kvalitet
C) Reviewer algoritmen og parametrene og kører sikkerhedsscanning, før den merges
D) Afviser altid kode fra Copilot, der har med sikkerhed at gøre

**3. (D1)** Du har accepteret et forslag fra Copilot og committet det. Koden viser sig at have en fejl i produktion.
Hvem har ansvaret for koden?
A) GitHub, fordi Copilot foreslog koden
B) Ingen – AI-genereret kode er undtaget fra almindeligt ansvar
C) Udvikleren og teamet, der committede og godkendte koden
D) Den, der skrev den offentlige kode, som modellen er trænet på

**4. (D3)** Hvad indgår typisk i prompten, når Copilot laver et inline-forslag i IDE'en? (vælg to)
A) Koden omkring cursoren  B) Hele repoets git-historik  C) Uddrag fra andre åbne filer  D) Alle filer i repoet

**5. (D3)** Hvilket udsagn om Copilot Business er rigtigt?
A) Prompts bruges til at træne modellen, medmindre en admin slår det fra
B) GitHub bruger ikke kundens data til at træne AI-modeller
C) Alle prompts gemmes i organisationens audit log
D) Data forlader aldrig udviklerens maskine

**6. (D3)** Copilot foreslår gang på gang en metode, der ikke findes i den version af biblioteket, I bruger – den
kom i en nyere version. Hvad hjælper mest?
A) At give Copilot den relevante dokumentation eller kode som kontekst, fx med `#`
B) At slå public code-filteret fra
C) At skifte fra chat til inline-forslag
D) At lægge biblioteket i en content exclusion

**7. (D6)** Organisationen vil undgå forslag, der matcher offentlig kode. Hvad slår I til?
A) Content exclusions for alle repoer  B) Copilot code review  C) Audit log-streaming
D) Politikken for "suggestions matching public code" sat til Block

**8. (D6)** Hvilken regel på repo-niveau udelukker KUN mappen `docs` i repoets rod og alt i den?
A) `"docs"`  B) `"docs/**"`  C) `"/docs/**"`  D) `"**/docs"`

**9. (D6)** Hvad beskytter content exclusions IKKE mod?
A) At indhold når Copilot via et symbolsk link eller en tredjeparts-MCP-server
B) Inline-forslag i udelukkede filer
C) At Copilot Chat i VS Code bruger den udelukkede fils indhold direkte som kontekst
D) At Copilot code review læser udelukkede filer

**10. (D4)** Du skriver: "Konvertér datoer. Eksempel: 14.06.2026 → 2026-06-14. Eksempel: 1.7.2026 → 2026-07-01."
Hvad kaldes teknikken?
A) Zero-shot  B) Few-shot  C) Chain-of-thought  D) Fine-tuning

**11. (D4)** Du har diskuteret databasedesign i en chat i en time og vil nu skrive CSS. Svarene bliver mærkelige. Hvad
er det bedste næste skridt?
A) Skifte model  B) Skrive en længere prompt  C) Slå inline-forslag fra  D) Starte en ny chat

**12. (D2)** Hvor lægger du regler, som Copilot skal følge i hele repoet?
A) `.github/copilot-instructions.md`  B) `.vscode/settings.json`  C) `README.md`  D) `.github/CODEOWNERS`

**13. (D2)** Teamet bruger Local harness i VS Code og vil have samme prompt til at oprette nye API-endpoints, så
svarene bliver ensartede. Hvad bruger de?
A) En custom instructions-fil  B) Content exclusions  C) En prompt-fil i `.github/prompts/`, kørt med `/navn`
D) Et GitHub Actions-workflow

**14. (D2)** Du vil køre Copilot CLI i et script uden interaktion og på forhånd tillade, at den kører `git status`.
Hvad skriver du?
A) `copilot --interactive "Vis status for repoet"`
B) `copilot /git "Vis status for repoet"`
C) `copilot -p "Vis status for repoet" --allow-tool 'shell(git status)'`
D) `copilot --resume "Vis status for repoet"`

**15. (D2)** Hvilken type review afgiver Copilot som standard på en pull request?
A) Approve, så PR'en kan merges
B) Et "Comment"-review
C) Request changes, hvis den finder fejl
D) Intet review – den skriver kun et resumé

**16. (D2)** Du tildeler et issue til Copilot. Hvad sker der?
A) Copilot committer direkte på `main`
B) Copilot svarer i en kommentar med et forslag til kode
C) Copilot arbejder på en `copilot/`-branch og åbner en draft pull request knyttet til issuet
D) Issuet lukkes automatisk, når Copilot har læst det

**17. (D2)** Du er org-ejer. Hvilke to kilder bruger du til henholdsvis at se historikken over tildelinger og
fjernelser af licenser og at se aktuelle licenser med seneste registrerede aktivitet? (vælg to)
A) Audit log filtreret på `action:copilot`
B) Copilot-chatloggen for hver bruger
C) Content exclusion-indstillingerne
D) `GET /orgs/{org}/copilot/billing/seats`

**18. (D5)** Du skal modernisere en gammel funktion uden tests. Hvad gør du FØRST?
A) Beder Copilot om at omskrive hele modulet
B) Får Copilot til at skrive karakteriseringstests, der fastlåser den nuværende adfærd
C) Sletter funktionen og skriver den forfra
D) Slår content exclusions til for filen

**19. (D5)** Du skal teste en parser med realistiske kundedata. Hvad er den bedste fremgangsmåde?
A) Kopiere et udtræk af produktionsdata ind i prompten
B) Bede Copilot generere syntetiske testdata ud fra skemaet, inkl. kanttilfælde
C) Slå content exclusions fra, så Copilot kan læse databasen
D) Kun teste med tomme felter

**20. (D5)** Copilot har skrevet en testsuite, og alle tests er grønne. Hvad viser bedst, at testene er gode?
A) At dækningen er over 90 %
B) At de fejler, når du med vilje indfører en kendt fejl i koden
C) At der er mange tests
D) At Copilot selv vurderer dem som gode
