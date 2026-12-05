## 1. Mode selection

- [ ] 1.1 Add `src/auth/providers/static.py` using the settings fields defined in `add-mcp-runtime`; verify the provider is selected in static mode.
- [ ] 1.2 Implement the static provider's `resolve()`; verify a tool call uses the configured user.
- [ ] 1.3 Add the loopback default and the `POLAR_MCP_API_KEY` guard; verify startup failure and protected-request tests.

## 2. stdio

- [ ] 2.1 Register stdio transport only in static mode; verify an in-memory stdio initialization test.
- [ ] 2.2 Add a test that OAuth routes and stdio are mutually exclusive with OAuth mode; verify the route table.
