## Purpose

Expose Polar exercises and daily activity as curated MCP tools and resources.

## ADDED Requirements

### Requirement: Exercise and activity tools

The server MUST expose `list_exercises`, `get_exercise`, `export_exercise`, `list_activities`, `get_activity`, `list_activity_samples`, and `get_activity_samples` in the `core` tier.

#### Scenario: List exercises

- **WHEN** a client calls `list_exercises`
- **THEN** the result contains the current user's exercises

#### Scenario: Get an exercise with detail flags

- **WHEN** a client calls `get_exercise` with `samples` and `zones`
- **THEN** the request forwards both flags and returns the detailed exercise

#### Scenario: Activity by date

- **WHEN** a client calls `get_activity` with `YYYY-MM-DD`
- **THEN** the result contains that day's activity

### Requirement: Exercise exports as resources

The server MUST return a `ResourceLink` for GPX, TCX, and FIT exports and MUST serve the file through a resource read with the correct MIME type and a size cap.

#### Scenario: Export an exercise

- **WHEN** a client calls `export_exercise(format="gpx")`
- **THEN** the result links to `polar://users/{uid}/exercises/{id}.gpx` and the read returns GPX
