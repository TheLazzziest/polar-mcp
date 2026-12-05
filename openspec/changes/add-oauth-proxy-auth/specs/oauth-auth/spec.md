## Purpose

Authenticate MCP clients with OAuth 2.1, delegate Polar consent to the browser, and keep Polar tokens server-side.

## ADDED Requirements

### Requirement: Discovery

The server MUST serve protected-resource metadata and authorization-server metadata, and MUST advertise its dynamic registration endpoint.

#### Scenario: Resource metadata

- **WHEN** a client fetches `/.well-known/oauth-protected-resource/mcp`
- **THEN** the response names this resource and its authorization server

#### Scenario: Authorization server metadata

- **WHEN** a client fetches `/.well-known/oauth-authorization-server`
- **THEN** the response advertises `authorization_code`, `S256`, and registration

### Requirement: Dynamic registration and PKCE

The server MUST support public-client dynamic registration, MUST require PKCE S256 for code exchanges, and MUST reject unregistered redirect URIs.

#### Scenario: Register a public client

- **WHEN** a client posts `redirect_uris` to `/register`
- **THEN** the server returns a client id and no client secret

#### Scenario: PKCE is enforced

- **WHEN** a token request omits the matching `code_verifier`
- **THEN** the server returns `invalid_grant`

#### Scenario: Redirect URI is rejected

- **WHEN** a client registers a URI outside the allowlist
- **THEN** registration is rejected

### Requirement: Outer-loop Polar consent

The authorization endpoint MUST redirect the user agent to Polar, and the callback MUST exchange the code using the Polar client secret. No additional local consent screen SHALL be shown.

#### Scenario: Authorize redirects to Polar

- **WHEN** a client calls `/authorize` with PKCE parameters
- **THEN** the response redirects to the Polar authorization URL with server-side state

#### Scenario: Callback completes the exchange

- **WHEN** Polar redirects with a valid code and state
- **THEN** the server exchanges the code and redirects to the client's redirect URI

### Requirement: Audience-bound MCP tokens

The server MUST issue its own access tokens whose audience is the public `/mcp` URL and MUST use the Polar token only for server-to-server calls.

#### Scenario: Token audience

- **WHEN** a client exchanges an authorization code
- **THEN** the issued JWT has `aud` equal to the public MCP resource URL

#### Scenario: No token passthrough

- **WHEN** any response is returned to a client
- **THEN** it contains no Polar access token

### Requirement: Bearer-derived identity

The authenticated provider MUST resolve each request to the Polar user captured during the upstream exchange, and MUST NOT use a process-wide identity.

#### Scenario: Two grants are isolated

- **WHEN** two clients with different grants call the same tool
- **THEN** each call uses that client's Polar token and user id

#### Scenario: Identity comes from the token

- **WHEN** a tool call arrives with a valid MCP token
- **THEN** the resolver returns the `polar_user_id` from `upstream_claims`

### Requirement: Encrypted grant storage

Upstream tokens MUST be encrypted at rest, and the server MUST support `memory`, `disk`, and `redis` storage modes.

#### Scenario: Disk storage

- **WHEN** the server stores a grant with `POLAR_STORAGE=disk`
- **THEN** the on-disk value is encrypted and survives a restart

#### Scenario: Redis storage

- **WHEN** two instances share a Redis store and signing key
- **THEN** both validate the same grant

### Requirement: Expiry and revocation

Expired or revoked MCP tokens MUST receive `401`; a Polar-side revocation MUST surface as a re-authentication tool error.

#### Scenario: Revoked MCP token

- **WHEN** a client presents a token for a revoked grant
- **THEN** the request is rejected with `401`

#### Scenario: Revoked Polar token

- **WHEN** Polar rejects the stored token
- **THEN** the tool call returns a re-authentication error
