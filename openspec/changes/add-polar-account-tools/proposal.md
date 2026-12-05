## Why

Users need registration, lookup, and deletion; partners need webhook administration. These are
write and admin operations and must be tiered and annotated rather than mixed into the read tools.

## What Changes

- Add user registration, lookup, and deletion tools with destructive annotations.
- Add webhook administration behind the `admin` tier.
- Add tests for tier gating and destructive hints.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `mcp-server`: user and admin tools.

## Impact

- `src/mcp/tools/{users,webhooks}.py`, tests.
- Depends on `add-mcp-runtime`; parallel with the other tool slices.
