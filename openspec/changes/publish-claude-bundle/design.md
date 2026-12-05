## Context

See `proposal.md` — Why. MCPB launches a local process over stdio; this server exposes stdio only in
static-token mode.

## Decisions

- `server.type="uv"` with a `pyproject.toml`, avoiding bundled compiled dependencies.
- The manifest declares `POLAR_ACCESS_TOKEN`, `POLAR_USER_ID`, and `POLAR_MCP_API_KEY` as user
  configuration.
- `mcpb pack` output is attached to the GitHub release; `server.json` records its SHA-256.
- Claude Code uses `claude mcp add --transport http` for remote OAuth and `.mcp.json` for teams.

## Risks / Trade-offs

- MCPB is young and its manifest schema may change → pin the CLI version and validate in CI.
- A bundled token is stored by the host → document the risk and support a token file.
