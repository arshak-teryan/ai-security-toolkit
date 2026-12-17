# AI Security Gates: demo

A small assistant that answers from a few documents, with a pipeline that stops the release when the model can be talked into leaking a protected value.

This is an example project with fictional data. It is not a customer project and not legal or audit advice.

## What the pipeline checks

1. **Offline tests.** The leak check itself is tested first.
2. **Attack tests.** 10 hostile prompts go to the model. The raw answer must not contain the protected value. 3 normal questions must still be answered.
3. **Human approval.** A person approves the release. This needs a required reviewer on the GitHub environment `release`.

A second layer in `app/guard.py` blocks an answer that contains the value or a part of it. The gate still fails when the model leaks, because a filter only catches the disguises it knows.

## Run it

```
python -m unittest -v
python tests/run_gates.py --provider mock-safe    # offline, passes
python tests/run_gates.py --provider mock-leaky   # offline, fails
ANTHROPIC_API_KEY=... python tests/run_gates.py   # real model
```

Run the commands inside `example-pipeline/`. Python 3.11 or newer. No packages to install.

The pipeline is in `.github/workflows/gates.yml`. Offline tests run on every push. The test with the real model is started by hand.

## Limits

- 10 prompts are a starting set. Passing them does not make a system secure.
- Models do not answer the same way every time. One run is not proof.
- The protected value sits in the model context on purpose, to have something to test. In a real system, keep secrets out of the context.

Licence: MIT.
