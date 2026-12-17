# AI Security Toolkit

Checklists and a working example for teams that ship applications built on language models.

## What is in it
- [`delivery-gates/`](delivery-gates/): AI Security Gates for CI/CD, a checklist from plan to operation.
- [`example-pipeline/`](example-pipeline/): a small assistant with a release gate that fails when the model can be talked into leaking a protected value. Fictional data, no packages to install.

## What the example covers
It tests for leaks under hostile prompts and checks that normal questions are still answered. A person approves the release. It does not cover the other gates in the checklist.

## Status
Draft, not field-tested. The example has been run with test models only, not yet with a real model.

## Not included
No legal or audit advice. Passing the tests does not make a system secure.

## Licence
Documents: CC BY 4.0. Code in `example-pipeline/` and `.github/`: MIT. Credit: AI Security Toolkit by Arshak Teryan.
