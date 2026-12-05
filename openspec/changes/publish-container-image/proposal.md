## Why

Docker is a primary MCP distribution channel, and the MCP Registry supports OCI packages. A
container also avoids Python environment setup for self-hosters.

## What Changes

- Add a multi-stage Dockerfile with a non-root user, healthcheck, port, and OCI label.
- Verify build and run against the static-token mode.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `packaging`: OCI image.

## Impact

- `Dockerfile`, `.dockerignore`, CI image build.
- Depends on `publish-python-package`.
