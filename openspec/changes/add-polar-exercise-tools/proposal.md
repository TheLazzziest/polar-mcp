## Why

Exercises and daily activity are the core user value and the only endpoint families already
modelled. They are the first vertical slice that proves the runtime.

## What Changes

- Add tools for listing, getting, and exporting exercises, and for listing and getting daily
  activity and samples.
- Add exercise export resource templates.
- Add per-tool tests.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `mcp-server`: exercise and activity tools and export resources.

## Impact

- `src/mcp/tools/{exercises,activity}.py`, tests.
- Depends on `add-mcp-runtime`; parallel with auth and the other tool slices.
