## Why

Publishing must be reproducible and discoverable. The official MCP Registry lists servers by
manifest and verifies ownership of the underlying package.

## What Changes

- Add `server.json` for the PyPI, OCI, and MCPB packages plus ownership markers.
- Add PR CI and a tag-driven release pipeline: PyPI trusted publishing, multi-arch images, the MCPB
  asset, and registry publication with GitHub OIDC.
- Enforce version/tag consistency.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `packaging`: registry metadata, CI, and release.

## Impact

- `server.json`, `smithery.yaml`, `.github/workflows/*`.
- Depends on `publish-python-package`, `publish-container-image`, and `publish-claude-bundle`.
