## Why

MCP clients require OAuth 2.1 discovery, dynamic registration, PKCE, and audience-bound tokens.
Polar is a confidential client without DCR or PKCE, so the server must proxy the flow and keep the
Polar token server-side.

## What Changes

- Add `PolarOAuthProxy` on top of FastMCP's `OAuthProxy` and a `PolarTokenVerifier`.
- Enable protected-resource and authorization-server discovery, DCR, PKCE S256, external consent,
  encrypted upstream-token storage, and refresh/revocation behavior.
- Add end-to-end auth tests with a mocked Polar token endpoint.

## Capabilities

### New Capabilities

- `oauth-auth`: OAuth 2.1 authorization-server and resource-server behavior.

### Modified Capabilities

None.

## Impact

- `src/auth/polar.py`, settings, and tests.
- Depends on `add-mcp-runtime`.
