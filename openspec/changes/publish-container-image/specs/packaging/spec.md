## Purpose

Provide a self-contained OCI image that runs the MCP server with the same behavior as the Python package.

## ADDED Requirements

### Requirement: OCI image

The project MUST publish multi-arch images to GHCR and Docker Hub that run as a non-root user, expose the MCP port, and carry the MCP registry name label.

#### Scenario: Run the image

- **WHEN** a user runs the image with static-token environment configuration
- **THEN** the container serves `/mcp` and `/health`

#### Scenario: Registry ownership label

- **WHEN** the image manifest is inspected
- **THEN** `io.modelcontextprotocol.server.name` matches `server.json`
