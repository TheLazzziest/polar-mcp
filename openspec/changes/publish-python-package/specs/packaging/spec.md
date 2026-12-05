## Purpose

Publish the server as an installable Python package that runs directly from uvx.

## ADDED Requirements

### Requirement: PyPI and uvx distribution

The project MUST publish `polar-accesslink-mcp` with a `polar-mcp` script, and `uvx polar-accesslink-mcp` MUST start the server.

#### Scenario: Start from uvx

- **WHEN** a user runs `uvx polar-accesslink-mcp --transport http --port 8000`
- **THEN** the MCP endpoint is reachable at `http://localhost:8000/mcp`

#### Scenario: Missing credentials

- **WHEN** the server starts with neither OAuth credentials nor a static token
- **THEN** it exits with an error naming the required variables
