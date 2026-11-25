# Ø06 – løsning

Facit med forklaring. Domænerne: **D1** Responsible AI · **D2** Features · **D3** Data og arkitektur ·
**D4** Prompt engineering · **D5** Produktivitet · **D6** Privacy, content exclusions og safeguards.

| # | Svar | Domæne | Hvorfor |
|---|---|---|---|
| 1 | B | D1 | De seks principper er fairness, reliability & safety, privacy & security, inclusiveness, transparency og accountability. "Profitability" er ikke ét af dem. |
| 2 | C | D1 | Forslag skal valideres: læs, test, kør sikkerhedsscanning. At koden kompilerer, og at testene er grønne, er ikke nok til sikkerhedskode. |
| 3 | C | D1 | Accountability: mennesker har ansvaret. Den, der accepterer, committer og godkender koden, har ansvar for at gennemgå og validere koden, før den merges – også når Copilot foreslog den. |
| 4 | A, C | D3 | Inline-forslag kan bruge kode omkring markøren og relevante uddrag fra andre åbne filer. Hele repoet sendes ikke, og git-historikken heller ikke. |
| 5 | B | D3 | GitHub bruger ikke Business/Enterprise-data til at træne modeller. |
| 6 | A | D3 | Problemet er versionskonteksten: Copilot ved ikke, hvilken version I bruger. Angiv bibliotekets præcise version, og giv Copilot dokumentationen eller API-signaturen for den version. |
| 7 | D | D6 | Med Block filtreres forslag, der matcher GitHubs indeks over offentlig kode. Med Allow kan code referencing vise et match med link til kilden og licensoplysninger, hvis de findes. |
| 8 | C | D6 | `"/docs/**"` er det dokumenterede mønster for alle filer under `docs` i repoets rod. |
| 9 | A | D6 | Symlinks, remote-filsystemer, type-info fra IDE'en og tredjeparts-MCP-servere er ikke dækket. |
| 10 | B | D4 | To eksempler på input → output er few-shot. Zero-shot er uden eksempler. |
| 11 | D | D4 | Historikken i en chat er kontekst. Skifter du emne, giver en ny chat renere svar. |
| 12 | A | D2 | `.github/copilot-instructions.md` gælder hele repoet; `.github/instructions/*.instructions.md` med `applyTo` gælder udvalgte stier. |
| 13 | C | D2 | I Local harness-sessioner genbruges prompts med prompt-filer (`.github/prompts/*.prompt.md`), kørt med `/navn`. I VS Codes nuværende standard, Copilot harness, bruges en agent skill til det genbrugelige workflow. GH-300-guiden nævner stadig genbrug af prompt-filer. |
| 14 | C | D2 | `-p` kører én prompt uden interaktion, og `--allow-tool 'shell(git status)'` tillader netop den kommando på forhånd. Til alle git-underkommandoer bruges mønstret `shell(git:*)`. |
| 15 | B | D2 | Som standard afgiver Copilot et "Comment"-review og godkender ikke. En administrator kan dog aktivere Copilot-godkendelser, som så kan tælle med i repoets krav til godkendelser. |
| 16 | C | D2 | Cloud agenten arbejder på en `copilot/`-branch og åbner en draft PR knyttet til issuet. Den, der bad Copilot oprette PR'en, kan ikke selv godkende den, og repoets regler afgør, hvilke godkendelser et merge kræver. |
| 17 | A, D | D2 | Audit loggen (`action:copilot`) har historikken over tildelinger og fjernelser af licenser. Seats-endpointet viser de aktuelle tildelinger (med `created_at`) og seneste registrerede aktivitet (`last_activity_at`). |
| 18 | B | D5 | Karakteriseringstests først – de fastholder den observerede adfærd, så refaktoreringen kan kontrolleres for regressioner i de dækkede tilfælde. |
| 19 | B | D5 | Syntetiske sample data efter skemaet – med kanttilfælde – giver realistiske tests uden at sende persondata i prompten. |
| 20 | B | D5 | Indfør en kendt fejl: hvis en relevant test fejler, viser det, at suiten fanger netop den fejl. Ændrer du fx `>` til `>=`, skal en test ramme grænseværdien. Flere forskellige fejl kan afsløre flere huller i suiten. Dækning og antal siger ikke noget om assertions. |

## Score pr. domæne

D1: 1–3 · D3: 4–6 · D6: 7–9 · D4: 10–11 · D2: 12–17 · D5: 18–20. Fordelingen (3, 6, 3, 2, 3, 3 spørgsmål for
D1–D6) ligger inden for eksamens vægte; D2 "Use GitHub Copilot features" er størst med 25–30 %.
