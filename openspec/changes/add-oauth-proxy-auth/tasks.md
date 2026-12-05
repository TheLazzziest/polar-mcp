## 1. Provider

- [ ] 1.1 Spike FastMCP 4.2 `OAuthProxy`: confirm hook signatures, upstream token shape, `x_user_id` vs `user_id`, and the `httpx2` boundary; record the findings in `docs/oauth.md`.
- [ ] 1.2 Implement `PolarTokenVerifier`, `PolarOAuthProxy._extract_upstream_claims`, and the storage factory; verify claims and backend-selection tests.
- [ ] 1.3 Add `src/auth/providers/oauth.py` and wire it through the provider autodiscovery; verify the proxy is selected only in OAuth mode.
- [ ] 1.4 Implement the OAuth provider's `resolve()` from `upstream_claims`; verify two grants resolve to different users.

## 2. Flow tests

- [ ] 2.1 Add the 401 → PRM → AS metadata → DCR → authorize (mocked Polar) → callback → token → tool-call test; verify via ASGI transport.
- [ ] 2.2 Add PKCE mismatch, wrong-audience, expired-token, revoked-grant, and refresh tests; verify each required error.
- [ ] 2.3 Add the token-passthrough assertion: no response, error, or log line contains the Polar token; verify with a captured-response test.
