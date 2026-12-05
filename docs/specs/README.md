# Vendored Polar AccessLink spec

| Field | Value |
|---|---|
| Source | https://www.polar.com/accesslink-api/swagger.yaml |
| Retrieved | 2026-12-05T19:17:52Z |
| OpenAPI version | 3.0.0 |
| API version | v3 |
| SHA-256 | `2f8a71103ca8968b3662135aa9b2929ca5cbc54bf87bf78f7e061b85440092d3` |

`polar-swagger.yaml` is vendored verbatim. Do not edit it by hand. Regenerate the
Pydantic models with:

```bash
uv run python scripts/codegen_polar.py
uv run python scripts/codegen_polar.py --check
```

`--check` fails when the committed models differ from the spec.

## Overlays

`overlay.yaml` records the only deviations from the published contract. The vendored
spec is never edited; the codegen script applies the overlay to a temporary copy.

- `exerciseHashId` → `Exercise`: the non-transaction endpoints return hash ids and
  the full payload (samples, zones, route), which is the domain `Exercise`.
- `exercise` → `ExerciseTransaction`: the transaction endpoints use integer ids and a
  reduced summary.
- `sample.sample-type` accepts an integer as well as a string; the live API returns
  integers.

Generated `date-time` fields use `datetime`, not `AwareDatetime`, because the
published examples are naive local timestamps.
