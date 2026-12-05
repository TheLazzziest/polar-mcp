## 1. Vendor and generate

- [x] 1.1 Vendor `swagger.yaml` at `docs/specs/polar-swagger.yaml` with source URL, retrieval date, and SHA-256; verify the checksum matches.
- [x] 1.2 Add `scripts/codegen_polar.py` with a `--check` mode; verify `uv run python scripts/codegen_polar.py --check` passes on committed output.
- [x] 1.3 Generate Pydantic v2 models into `src/clients/polar/generated/` and add the stable re-export module; verify `python -c 'import src.clients.polar.generated'` succeeds.

## 2. Contract tests

- [x] 2.1 Add `exercise.json` plus one fixture per family under `tests/fixtures/polar/`; verify each fixture is valid JSON.
- [x] 2.2 Add `tests/test_polar_models.py` that validates every fixture and asserts the exercise model accepts a full exercise payload (anonymized); verify `uv run pytest tests/test_polar_models.py` passes.
- [x] 2.3 Wire the codegen check into CI; verify a deliberately stale model fails the check.
