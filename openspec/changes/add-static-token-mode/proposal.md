## Why

Local, container, and Claude Desktop users need to run with a Polar token from the environment,
without an OAuth browser flow, mirroring workspace-mcp's single-user mode.

## What Changes

- Add `POLAR_AUTH=auto|oauth|static` with `POLAR_ACCESS_TOKEN`, `POLAR_USER_ID`, and
  `POLAR_TOKEN_FILE`.
- Default static mode to loopback; a non-loopback bind requires `POLAR_MCP_API_KEY`.
- Add a stdio transport used only by the Claude Desktop bundle.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `oauth-auth`: static token mode and safe binding.

## Impact

- Settings, server factory, tests.
- Depends on `add-mcp-runtime`; parallel with `add-oauth-proxy-auth`.
