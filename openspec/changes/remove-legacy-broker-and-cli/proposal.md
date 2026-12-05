## Why

The FastAPI broker and Typer CLI are replaced by the MCP server. Keeping them duplicates auth
surfaces, keeps unused dependencies that conflict with the FastMCP stack, and leaves a stubbed
`src/cli.py` that raises on import.

## What Changes

- Delete `src/web.py`, `src/cli.py`, `src/core/context.py`, `src/core/migrations.py`, and their tests.
- Remove `fastapi`, `typer`, `uvicorn`, and `python-multipart`.
- Add the end-to-end acceptance script and cross-cutting docs (OAuth sequence, threat model, tool
  reference, deployment).

## Capabilities

None. This is a removal after the replacement behavior is specified and implemented.

## Impact

- Deletes legacy code and dependencies; updates Docker and README.
- Depends on `add-oauth-proxy-auth`, `add-static-token-mode`, and all tool changes.
