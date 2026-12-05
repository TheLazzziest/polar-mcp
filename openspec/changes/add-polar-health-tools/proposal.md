## Why

Physical information, continuous heart rate, cardio load, SleepWise, and body temperature are
documented v3 data families that users cannot reach through MCP.

## What Changes

- Add tools for each health family with date and range validation.
- Add per-family tests.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `mcp-server`: health data tools.

## Impact

- `src/mcp/tools/health.py`, tests.
- Depends on `add-mcp-runtime`; parallel with the other tool slices.
