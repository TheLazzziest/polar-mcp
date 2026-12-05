## Context

See `proposal.md` — Why. Polar v3 has no DCR, PKCE, refresh token, introspection, or userinfo
endpoint; its token response carries `x_user_id` (the current code aliases `user_id`).

## Goals / Non-Goals

**Goals:** zero bespoke OAuth protocol code; refuse token passthrough; keep Polar secrets server-side.

**Non-Goals:** split broker/resource-server deployment; enterprise SSO.

## Decisions

- Use FastMCP `OAuthProxy` (token factory + encrypted JTI store) rather than writing an
  authorization server. Alternatives rejected: Authlib AS core (no Starlette/FastAPI server
  integration in 1.6 and no RFC 8707), Hydra/Keycloak (extra service plus a Polar federation
  bridge; Polar is not OIDC).
- `PolarTokenVerifier` is a shape/scope check only: Polar has no introspection, so the proxy's
  encrypted store is the authority. Polar-side revocation surfaces on the next real API call.
- `PolarOAuthProxy._extract_upstream_claims` captures `x_user_id` (or `user_id`) into
  `upstream_claims.polar_user_id`; tools read it from `get_access_token()`.
- `require_authorization_consent="external"` so Polar's page is the only consent UI.
- Storage modes: `disk` (default, encrypted), `memory` (tests), `redis` (multi-instance, wrapped
  in `FernetEncryptionWrapper`).

## Risks / Trade-offs

- FastMCP 4 uses `httpx2` for upstream exchange; the Polar client stays on `httpx`/Authlib. Do not
  mix clients across the boundary.
- OAuthProxy hook signatures can change → pin `fastmcp>=4.2,<5` and keep the integration test.
- Losing `POLAR_JWT_SIGNING_KEY` invalidates all grants → document the key as durable state.
