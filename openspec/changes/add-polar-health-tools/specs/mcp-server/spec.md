## Purpose

Expose Polar health and recovery data through tiered MCP tools.

## ADDED Requirements

### Requirement: Health data tools

The server MUST expose tools for physical information, continuous heart rate, cardio load, SleepWise alertness, circadian bedtime, and body temperature in the `health` tier.

#### Scenario: Health tier is active

- **WHEN** the default tier set is used
- **THEN** the health tools are listed

#### Scenario: Invalid range

- **WHEN** a client passes `from` after `to`
- **THEN** the tool rejects the request before calling Polar
