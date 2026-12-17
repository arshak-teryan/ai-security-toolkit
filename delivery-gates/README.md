# AI Security Gates for CI/CD

Ten checks for teams that build or ship software with AI. Each gate names one role that approves. That role answers for the risk.

**Status:** draft, not field-tested.

## How to use it

1. Copy the table. Replace the roles with names in your organisation.
2. Mark each gate as in place, partly in place or missing.
3. Start with the missing gates that touch personal data or agent actions.
4. Make the automated checks fail the build. Record who accepts an exception, and until when.
5. Run gates 5 to 8 again when the model, the provider's terms, the system prompt or a data source changes.

## The gates

| # | Stage | Gate | Passes when | Evidence to keep | Check | Approves | OWASP LLM 2026 |
|---|---|---|---|---|---|---|---|
| 1 | Plan | Use case approved | Purpose, data types and owner are written down | Signed use case record | Manual | Business owner | none (governance) |
| 2 | Code | No secrets in code or prompts | Secret scan finds nothing open | Scan report from the pipeline run | Automated | Engineering lead | LLM02 |
| 3 | Code | AI-written code reviewed | A person approves every change before merge | Pull request with reviewer and date | Partly | Engineering lead | LLM10 |
| 4 | Build | Dependencies checked | No unaccepted vulnerability or licence finding. AI-suggested packages are checked to be the intended ones | Scan report and list of accepted exceptions | Automated | Engineering lead | LLM04 |
| 5 | Build | Model origin known | Source, version, hash and licence are recorded | Model record | Partly | IT security | LLM04 |
| 6 | Build | Data origin, access and provider terms known | Sources are permitted. Retrieval respects user access rights. Provider terms on training, storage location and retention are accepted | Source list, access test result and dated copy of the terms | Partly | Data owner | LLM04, LLM05, LLM09 |
| 7 | Test | Attacks and wrong answers tested | A fixed test set meets the agreed threshold. Model output is validated before it reaches a database, shell, browser or tool | Test set version, threshold and results | Automated | IT security | LLM01, LLM07, LLM10 |
| 8 | Test | No data or hidden instructions leak | Tests with synthetic data show no leak | Leak test results | Automated | Data protection | LLM02, LLM08 |
| 9 | Release | Agent permissions limited | Tools and actions are listed. Irreversible actions need human approval | Tool list and approval rules | Partly | IT security | LLM03 |
| 10 | Operate | Limits, logging and stop switch | Usage limits, alerts, rollback and a contact exist | Limit settings, rollback test, named contact | Partly | IT operations | LLM06 |

## What this is not

A starting point, not legal or audit advice. Passing all gates does not make a system secure or compliant.

Reference: OWASP Top 10 for LLM Applications 2026. The mapping is the author's own and is not endorsed by OWASP.

Licence: CC BY 4.0. Credit: AI Security Toolkit by Arshak Teryan.
