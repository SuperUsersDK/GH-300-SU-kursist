# Ø05 – løsning

## Et godt resultat

- **Review:** Copilot finder typisk de fleste problemer i `report.py`: hårdkodet token (`API_TOKEN`), mutable default
  (`sites=[]`), fil uden `with`/encoding, bare `except: pass`, `os.system` med strengsammensætning (command injection)
  og `dives[0]` på en tom liste. Med standardindstillingerne afgiver Copilot et **Comment**-review –
  ikke Approve eller Request changes – og det tæller ikke som en godkendelse. Har en admin slået Copilot approvals
  til (GA 28. oktober 2026), kan Copilot godkende, og godkendelsen tæller så med i de krævede godkendelser.
- **Instructions:** med `python-review.instructions.md` (se `løsning/.github/instructions/`) bliver kommentarerne mere
  målrettede mod jeres regler. Code review læser instructions fra PR'ens **head-branch** – derfor skulle filen
  committes på samme branch.
- **Content exclusions:** se `løsning/admin/content-exclusion.yml`. Repo-niveau er en liste af stier; org-niveau er en
  mapning fra repo (eller `"*"` for alle) til stier. En sti, der starter med `/`, er fra repoets rod; uden `/`
  matcher den overalt.
- **Admin:** `løsning/admin/copilot_admin.py`. Rapporten viser `jonas-dyk`, `ketut-bali` og `sofus-reef` som
  inaktive (`maja-hav` er allerede ved at blive opsagt; `anna-admin` var aktiv for præcis 30 dage siden).

## Typiske fejl

- **Ingen Copilot under Reviewers:** planen har ikke code review (Free har kun "Review selection" i VS Code), eller
  org-politikken er slået fra.
- **Instructions committet på `main`** i stedet for PR-branchen – det nye review bruger dem ikke.
- **Eksemplet er ikke kopieret og omdøbt:** `examples/python-review.instructions.example.md` læses ikke af Copilot.
  Det skal ligge som `.github/instructions/python-review.instructions.md` – og kommentaren øverst skal slettes.
- **`"data/**"` i stedet for `"/data/**"`** – uden `/` rammer reglen også `tests/data/` og alle andre `data`-mapper.
- **`>=` i stedet for `>`** ved 30 dage – fanges af `test_exactly_30_days_is_not_inactive`.
- **Testen til `copilot_events` skrives af Copilot med forkerte forventede tal.** Regn dem selv efter.

## Værd at huske

Audit log: søg på `action:copilot`; hændelser som `copilot.cfb_seat_assignment_created`, `copilot.cfb_seat_cancelled`,
`copilot.content_exclusion_changed`. Prompts og svar står **ikke** i audit loggen. REST API til licenser:
`GET /orgs/{org}/copilot/billing/seats`, `POST`/`DELETE /orgs/{org}/copilot/billing/selected_users` og
`.../selected_teams`.
