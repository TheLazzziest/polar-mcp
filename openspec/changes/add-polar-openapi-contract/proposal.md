## Why

The hand-written Polar models do not parse a recorded `exercise.json` payload: required fields are
missing and response shapes differ. Polar publishes an OpenAPI 3.0 contract; without it the 20
tool schemas and test fixtures will drift.

## What Changes

- Vendor the official `swagger.yaml` with source URL, retrieval date, and SHA-256.
- Add a reproducible codegen script that emits Pydantic v2 models.
- Add contract tests that validate recorded, anonymized fixtures.

## Capabilities

### New Capabilities

- `polar-api-client`: request and response models derived from the published contract.

### Modified Capabilities

None.

## Impact

- Adds `docs/specs/polar-swagger.yaml`, `scripts/codegen_polar.py`,
  `src/clients/polar/generated/`, and `tests/test_polar_models.py`.
- No runtime behavior changes; foundation for every later change.
