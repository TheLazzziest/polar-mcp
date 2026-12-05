## Why

Users should run the server with `uvx`, not clone the repository. `polar-mcp` is already taken on
PyPI, so the distribution needs a distinct name.

## What Changes

- Rename the distribution to `polar-accesslink-mcp` and expose the `polar-mcp` command.
- Update metadata and README; verify `uv build`.
- Add the `mcp-name` ownership marker for the MCP Registry.

## Capabilities

### New Capabilities

- `packaging`: Python distribution and uvx entrypoint.

## Impact

- `pyproject.toml`, README, tests.
- Depends on `add-mcp-runtime`.
