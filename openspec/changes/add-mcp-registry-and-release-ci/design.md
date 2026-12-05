## Context

See `proposal.md` — Why. The existing workflow only builds and pushes a Docker image on `main`.

## Goals / Non-Goals

**Goals:** one tag publishes every artifact; registry metadata always matches the release.

**Non-Goals:** multi-registry syndication beyond the official registry and Smithery.

## Decisions

- `server.json` uses the current registry schema URL and lists `pypi`, `oci`, and `mcpb` entries.
- Ownership: README `mcp-name` for PyPI, OCI label for Docker, SHA-256 for MCPB, and
  `mcp-publisher login github-oidc` in CI.
- Release workflow is `workflow_dispatch`-able for a dry run and triggered by `v*` tags; it refuses
  a tag that differs from `pyproject.toml`.
- CI runs on every PR: ruff, pytest, wheel build, Docker build (no push), `mcp-publisher validate`,
  and `mcpb validate`.

## Risks / Trade-offs

- The registry is in preview and may break → pin the schema URL and validate in CI.
- Trusted publishing requires PyPI project setup → document the one-time configuration.
- Multi-arch builds are slow → cache with buildx and only publish on tags.
