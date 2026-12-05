## Purpose

Allow a single-user deployment to authenticate with a pre-issued Polar token while keeping the HTTP surface safe.

## ADDED Requirements

### Requirement: Static token mode

When `POLAR_ACCESS_TOKEN` or `POLAR_TOKEN_FILE` is configured, the server MUST run without OAuth routes and MUST use that token for Polar requests.

#### Scenario: Start with an environment token

- **WHEN** the server starts with `POLAR_ACCESS_TOKEN` set
- **THEN** tools work without an OAuth flow and `/authorize` and `/register` are not mounted

#### Scenario: Start with a token file

- **WHEN** the server starts with `POLAR_TOKEN_FILE` set
- **THEN** the token is read from the file and the path is not logged

### Requirement: Static-mode bind safety

A static-mode server MUST bind loopback by default and MUST refuse a non-loopback bind without `POLAR_MCP_API_KEY`.

#### Scenario: Unsafe static bind

- **WHEN** static mode binds a non-loopback host without an API key
- **THEN** startup fails with an explanatory error

#### Scenario: Protected static bind

- **WHEN** a non-loopback bind is configured with `POLAR_MCP_API_KEY`
- **THEN** requests without that bearer are rejected

### Requirement: stdio for local bundles

The server MUST offer stdio transport only in static mode and MUST document it as the Claude Desktop bundle path.

#### Scenario: stdio starts

- **WHEN** the process is launched with stdio transport in static mode
- **THEN** MCP initialization succeeds
