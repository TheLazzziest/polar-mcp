## Why

Claude Desktop installs local MCP servers from `.mcpb` bundles, and Claude Code users need
copy-paste configuration. Both need documented, tested launch paths for this server.

## What Changes

- Add an MCPB `manifest.json` using the UV runtime and static-token mode.
- Add `mcpb validate`/`pack` and a release asset with SHA-256.
- Add Claude Code and Claude Desktop documentation plus `.mcp.json`.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `packaging`: MCPB bundle and Claude client configuration.

## Impact

- `manifest.json`, docs, release workflow hook.
- Depends on `publish-python-package` and `add-static-token-mode`.
