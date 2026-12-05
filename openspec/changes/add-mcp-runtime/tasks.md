## 1. Runtime and settings

- [ ] 1.1 Add the full settings schema: auth mode, public URL, JWT signing key, storage backend, static-token fields, MCP API key, tiers, host/port; verify `ApplicationSettings()` with the complete env matrix.
- [ ] 1.2 Add `src/mcp/server.py` with `FastMCP`, `/mcp`, and `/health`; verify an in-memory `Client(mcp)` completes initialization.
- [ ] 1.3 Add `src/mcp/context.py` with the `Identity` model, the `src/auth` provider protocol and autodiscovery seam, and shared `tests/conftest.py` fixtures; verify a dummy provider and a test that replaces the resolver.

## 2. Tool framework

- [ ] 2.1 Add `src/mcp/registry.py` that autodiscovers `src/mcp/tools/*.py` and applies tier tags; verify a dummy module registers without central edits.
- [ ] 2.2 Add tool annotations and tier filtering; verify the `core`-only and default snapshots.
- [ ] 2.3 Add the error boundary and redaction; verify a synthetic token never appears in a tool error.
- [ ] 2.4 Add resource/prompt helpers with tier gating; verify a disabled-tier resource is absent.
