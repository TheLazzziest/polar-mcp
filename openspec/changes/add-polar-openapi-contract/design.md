## Context

See `proposal.md` — Why. The current models are hand-written and fail on a recorded payload.

## Goals / Non-Goals

**Goals:** one source of truth for Polar types; reproducible regeneration; CI drift detection.

**Non-Goals:** changing request dispatch or any MCP behavior.

## Decisions

- Generate models with `datamodel-code-generator` (Pydantic v2) instead of hand-maintaining them.
  Alternative: patch the existing models field by field; rejected because 20 endpoint families
  would keep drifting.
- Commit the generated output and add a `--check` mode so CI fails on spec drift.
- Keep a thin re-export module (`src/clients/polar/generated/__init__.py`) so downstream imports
  do not depend on generated file names.

## Risks / Trade-offs

- Generated models can be verbose and inconsistent about kebab-case aliases → configure an alias
  generator and enable `populate_by_name`.
- Spec provenance and licensing → record the source URL, retrieval date, and SHA-256 next to the
  vendored file.
