## Purpose

Ship a one-click Claude Desktop bundle and documented Claude client configuration.

## ADDED Requirements

### Requirement: MCPB bundle

The project MUST build an `.mcpb` bundle with a UV-runtime manifest in static mode and MUST attach it to GitHub releases.

#### Scenario: Install in Claude Desktop

- **WHEN** a user opens the released `.mcpb` file
- **THEN** Claude installs the server and tools work after token configuration

#### Scenario: Bundle validation

- **WHEN** CI runs `mcpb validate`
- **THEN** the manifest passes

### Requirement: Claude client configuration

The documentation MUST include copy-paste configuration for Claude Code and Claude Desktop, covering remote HTTP with OAuth and local static-token usage.

#### Scenario: Add to Claude Code

- **WHEN** a user follows the documented `claude mcp add --transport http` command
- **THEN** Claude Code connects and completes the OAuth flow
