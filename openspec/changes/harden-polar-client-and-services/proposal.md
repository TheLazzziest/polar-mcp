## Why

The route registry sends literal `{exercise_id:str}` in URLs, shares one registry across all
clients, discards merged query parameters, calls the wrong delete path with no auth, and parses
FIT files with the TCX reader. MCP tools cannot be built on this foundation.

## What Changes

- Fix path templating, registry scoping, query merging, the user delete path/auth, and FIT parsing.
- Add a per-request `PolarClient` factory and a framework-free service layer.
- Normalize Polar errors and rate-limit headers into domain errors.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `polar-api-client`: path/query handling, per-request authentication, complete registry, error
  and rate-limit mapping.

## Impact

- `src/clients/base/*`, `src/clients/polar/{client,contexts}.py`, `src/services/*`, tests.
- Depends on `add-polar-openapi-contract` for generated models.
