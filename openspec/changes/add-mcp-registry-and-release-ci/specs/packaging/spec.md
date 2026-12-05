## Purpose

Publish every distribution artifact from a reproducible, validated release pipeline.

## ADDED Requirements

### Requirement: MCP Registry metadata

The repository MUST contain a valid `server.json` listing PyPI, OCI, and MCPB packages with the same name and version as the release.

#### Scenario: Validate metadata

- **WHEN** CI runs `mcp-publisher validate server.json`
- **THEN** validation succeeds

#### Scenario: Publish to the registry

- **WHEN** the release workflow runs with GitHub OIDC
- **THEN** the server version appears in the official MCP Registry

### Requirement: CI on every pull request

CI MUST run linting, tests, a wheel build, a Docker build without push, and manifest validation, and MUST fail on any error.

#### Scenario: Broken route template

- **WHEN** a pull request reintroduces a literal `{param}` in a request URL
- **THEN** CI fails on the route-template test

### Requirement: Tag-driven release

A `v*` tag MUST publish to PyPI with trusted publishing, push multi-arch images, attach the MCPB bundle with its SHA-256, and publish registry metadata.

#### Scenario: Version mismatch

- **WHEN** the tag is `v0.2.0` but `pyproject.toml` says `0.1.0`
- **THEN** the release fails before publishing anything

#### Scenario: Successful release

- **WHEN** the tag matches the project version
- **THEN** PyPI, GHCR, Docker Hub, the release asset, and the registry all update

### Requirement: Version consistency

The project version, MCPB manifest, `server.json`, and image tags MUST agree.

#### Scenario: Manifest drift

- **WHEN** `server.json` disagrees with `pyproject.toml`
- **THEN** CI fails the consistency check
