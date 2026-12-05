## Context

See `proposal.md` — Why. Static mode is the analogue of workspace-mcp's legacy single-user mode and
is also the only workable MCPB launch mode.

## Goals / Non-Goals

**Goals:** zero-config local run; no unauthenticated public listener; no token logging.

**Non-Goals:** multi-user static mode; storing tokens in the repository.

## Decisions

- `auto` selects static when `POLAR_ACCESS_TOKEN` or `POLAR_TOKEN_FILE` is present, otherwise OAuth.
  Explicit `POLAR_AUTH` always wins.
- Static mode replaces the identity resolver with a constant identity from settings; tool code is
  unchanged.
- Bind `127.0.0.1` by default. If the configured host is non-loopback and
  `POLAR_MCP_API_KEY` is unset, startup fails with an actionable error. When set, FastMCP validates
  it as the inbound bearer.
- stdio is registered only in static mode and is documented as the MCPB path, not a general CLI.

## Risks / Trade-offs

- A token in the environment is visible to the process owner → document it as local/dev; support a
  file path for secret mounts.
- stdio widens the auth surface → restrict it to static mode and loopback.
