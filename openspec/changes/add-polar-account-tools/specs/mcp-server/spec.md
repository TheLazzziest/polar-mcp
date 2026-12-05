## Purpose

Expose Polar account and webhook administration with explicit tiers and safety hints.

## ADDED Requirements

### Requirement: User account tools

The server MUST expose `register_polar_user`, `get_polar_user`, and `delete_polar_user` in the `users` tier; the delete tool MUST carry `destructiveHint`.

#### Scenario: Register a user

- **WHEN** a client calls `register_polar_user`
- **THEN** Polar registers the member and the tool returns the user

#### Scenario: Delete is annotated

- **WHEN** a client lists the tools
- **THEN** `delete_polar_user` has `destructiveHint: true`

### Requirement: Admin webhook tools

Webhook administration MUST be available only in the `admin` tier and MUST fail fast when no public callback URL is configured.

#### Scenario: Admin tier is off

- **WHEN** the default tier set is active
- **THEN** no webhook tool is listed

#### Scenario: Missing callback URL

- **WHEN** an admin calls `create_webhook` without a configured public URL
- **THEN** the tool returns a configuration error
