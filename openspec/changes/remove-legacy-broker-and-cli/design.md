## Context

See `proposal.md` — Why. Every replacement behavior is covered by the preceding changes.

## Decisions

- Delete rather than deprecate: the old broker exposed the Polar token to callers and cannot be made
  MCP-compliant without becoming the new server.
- Keep `state.json` only as a test fixture; revoke the token it contains.
- Acceptance script exercises both auth modes and every tier against the container image.

## Risks / Trade-offs

- Anyone scripting the old REST endpoints loses them → document the replacement and the breaking
  change in the release notes.
- Removing FastAPI also removes `/docs` → the MCP Inspector and `docs/tools.md` replace it.
