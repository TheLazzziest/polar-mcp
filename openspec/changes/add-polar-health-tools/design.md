## Context

See `proposal.md` — Why. These endpoints are user-token scoped and mostly date/range based.

## Decisions

- One tool per operation family, with explicit `date`, `from`, and `to` arguments.
- Validate that ranges are ordered and within the API's documented windows before calling Polar.
- Tag every tool with the `health` tier; no writes.

## Risks / Trade-offs

- The spec's date-range limits may change → centralize the limits in constants and test the
  boundary values.
