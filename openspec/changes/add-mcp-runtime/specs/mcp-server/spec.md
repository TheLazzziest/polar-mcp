## Purpose

Expose a single MCP runtime that hosts tiered Polar tools with consistent identity and error handling.

## ADDED Requirements

### Requirement: MCP endpoint and health

The server MUST expose the streamable HTTP MCP endpoint at `/mcp` and a `/health` endpoint.

#### Scenario: Health check

- **WHEN** a client requests `/health`
- **THEN** the server responds `200` with a status payload

#### Scenario: MCP handshake

- **WHEN** a client initializes against `/mcp`
- **THEN** the server completes initialization and lists the active tools

### Requirement: Tool registration and tiers

Tool modules MUST be discovered without editing a central registry, and the server MUST filter tools by `POLAR_TOOL_TIERS` (`core`, `health`, `users`, `admin`), defaulting to `core,health,users`.

#### Scenario: Default tier selection

- **WHEN** `POLAR_TOOL_TIERS` is unset
- **THEN** core, health, and user tools are listed and admin tools are not

#### Scenario: Explicit tier selection

- **WHEN** `POLAR_TOOL_TIERS=core`
- **THEN** only core tools are listed

### Requirement: Identity contract

Tools MUST NOT accept `user_id`, `polar_user_id`, or token arguments; the runtime MUST supply identity through a resolver.

#### Scenario: No identity in schemas

- **WHEN** a client lists the tools
- **THEN** no input schema contains a user identifier or token field

### Requirement: Error boundary and redaction

Domain failures MUST be returned as MCP tool errors, and errors MUST NOT contain access-token material.

#### Scenario: Rate limit

- **WHEN** a service raises a rate-limit error with a reset value
- **THEN** the tool error names rate limiting and includes the reset

#### Scenario: No token leakage

- **WHEN** any tool fails
- **THEN** the error text contains no token-shaped value

### Requirement: Resource and prompt framework

The runtime MUST provide shared helpers for resource templates and prompts and MUST gate them with the same tiers as tools.

#### Scenario: Tiered resource

- **WHEN** a resource belongs to a disabled tier
- **THEN** it is not listed
