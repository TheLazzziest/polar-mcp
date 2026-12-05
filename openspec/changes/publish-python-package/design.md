## Context

See `proposal.md` — Why. FastMCP 4 requires `pydantic>=2.12`, and the project currently pins older
FastAPI/Starlette ranges that are no longer needed.

## Decisions

- Distribution `polar-accesslink-mcp`; script `polar-mcp`; Python `>=3.13` retained.
- Dependencies: `fastmcp>=4.2,<5`, `pydantic>=2.12`, `httpx`, `authlib`, `gpxpy`, `tcxreader`,
  `pydantic-settings`. Drop `fastapi`, `typer`, `uvicorn`, `python-multipart`.
- Build backend remains the existing one; `uv build` is the release command.
- README contains `mcp-name: io.github.thelazzziest/polar-mcp` for registry ownership.

## Risks / Trade-offs

- Renaming is a breaking change for anyone installing the old package → document the migration.
- FastMCP 4 pulls `httpx2`; keep it out of our own modules to avoid two HTTP stacks in tool code.
