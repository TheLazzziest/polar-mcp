## Context

See `proposal.md` — Why. The service layer already exposes these operations.

## Decisions

- Tool names are verb-first (`list_exercises`, `get_exercise`, `export_exercise`).
- `export_exercise` returns a `ResourceLink`; the resource handler streams the file with a size cap.
- All date parameters are `YYYY-MM-DD`; ranges are validated before the request.
- Read-only tools carry `readOnlyHint=True` and `openWorldHint=True`.

## Risks / Trade-offs

- Exercise payloads can be large with `samples=true` → document the flag and cap resource size.
- Polar serves FIT as `application/octet-stream` → verify the parser through the service layer.
