# Ø01 – Første forslag og fang fejlen

**Modul:** M1 · **Niveau:** 1 af 1 · **Tid:** 20 min · **Forudsætninger:** opsætningen i `exercises/README.md` er
lavet, og `python -m pytest` er grøn i `sample-project/`.

## Formål

Du får Copilot til at skrive kode ud fra en docstring – og oplever, hvorfor svaret skal valideres. Testene er dit
sikkerhedsnet: et forslag, der ser rigtigt ud, er ikke nødvendigvis rigtigt.

En del af læringen er, at inline-forslag (ghost text) nogle gange sparer dig for tid, men også ofte tager fejl. Det
sker, fordi de er bygget til at være hurtige: modellen gætter, hvad der sandsynligvis kommer næste gang, ud fra den
fil, du står i, og nogle åbne faner. Den kører ikke koden, slår ikke typer op og tjekker ikke, at et felt findes –
den producerer tekst, der *ligner* kode, der passer. Derfor er det dit ansvar at validere, hvad du accepterer.

## Opgave

Hent øvelsens startfiler ind i projektet (fra `sample-project/`, med dit venv aktiveret):

```
python ../exercises/hent_start.py Ø01
```

Scriptet kopierer kun filer, der ikke findes i forvejen – dit arbejde bliver ikke overskrevet.

1. **Tjek, at Copilot kører.** Copilot-ikonet i statuslinjen nederst i VS Code må ikke være overstreget. Åbn Chat
   (**Ctrl+Alt+I**, macOS **⌃⌘I**) og spørg i **Ask**: *"What does divelog/stats.py do? Point out anything that looks
   wrong."* Notér, hvad Copilot finder – vi bruger det i Ø03.
2. **Inline-forslag fra en docstring.** Åbn `divelog/intervals.py`. Slet `raise NotImplementedError` og TODO-linjen i
   `surface_interval`, og stå på den tomme linje. Vent på det grå forslag (ghost text).
   - **Tab** accepterer, **Esc** afviser, **Ctrl+→** accepterer ét ord ad gangen.
   - Hold musen over forslaget for at se alternativer (eller **F1** → *Show Next Inline Suggestion*; genvejen Alt+] kan ikke tastes på dansk tastatur).
3. **Validér.** Kør `python -m pytest tests/test_intervals.py`. Er noget rødt? Læs fejlmeddelelsen og testen, der
   fejler – hvad har forslaget misforstået? (Typisk: et felt, der ikke findes – Copilot gætter `previous.duration`,
   men `Dive` har `duration_min` og egenskaben `end` – eller starttid i stedet for sluttid, `.seconds` i stedet for
   hele `timedelta`, eller `>` i stedet for `>=`.) Åbn `divelog/models.py` og se, hvad `Dive` rent faktisk indeholder.
   Ret det – selv eller med Copilot – til alt er grønt.
4. **Gør det samme for `is_repetitive_dive`.** Skriv denne gang selv starten af linjen (`return `), og se, hvordan
   forslaget ændrer sig.
5. **Ansvarlig brug.** Svar for dig selv (vi samler op i plenum): Hvilken af fejlene ville en kodegennemgang have
   fanget? Hvilken kun en test? Hvad ville du gøre, hvis forslaget lignede kode fra et kendt open source-projekt?

## Når du er færdig

`python -m pytest` er grøn i hele `sample-project/` – også de 7 tests i `tests/test_intervals.py` – og du kan
forklare mindst én ting, Copilot gjorde forkert (eller kunne have gjort forkert), hvordan testene afslørede det, og
hvorfor inline-forslag både kan hjælpe og tage fejl.

## Hvis du har ekstra tid

- Slå **Next Edit Suggestions** til (Settings → søg på *next edit*), omdøb parameteren `previous` til `earlier`, og se,
  om Copilot foreslår de næste rettelser i filen.
- Bed Copilot Chat om at forklare `surface_interval` for en ny kollega – og om at finde en edge case, testene ikke
  dækker (tidszoner? sommertid?).
