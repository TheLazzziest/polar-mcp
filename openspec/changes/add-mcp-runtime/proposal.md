## Why

There is no MCP server. Every tool family needs one runtime with settings, registration,
identity context, tiers, and a single error boundary, or each slice will reinvent them.

## What Changes

- Add a FastMCP 4 application with `/mcp` and `/health`.
- Add environment-backed settings and auto-discovered tool modules.
- Add tier filtering, tool annotations, a context helper, and a redacting error boundary.
- Authentication is intentionally out of scope for this change.

## Capabilities

### New Capabilities

- `mcp-server`: the MCP endpoint, tool registration, tiers, identity contract, and error boundary.

### Modified Capabilities

None.

## Impact

- `src/mcp/server.py`, `src/mcp/context.py`, `src/mcp/registry.py`, `src/core/settings.py`, tests.
- Depends on `harden-polar-client-and-services`.
