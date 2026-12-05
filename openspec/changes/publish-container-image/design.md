## Context

See `proposal.md` — Why. The current Dockerfile runs the FastAPI app, which is being removed.

## Decisions

- Multi-stage build with `uv`; install from the locked project, not a prebuilt wheel, so the image
  matches the tested source.
- Run as UID 10001, expose 8000, and add a `/health` healthcheck.
- Label `io.modelcontextprotocol.server.name="io.github.thelazzziest/polar-mcp"` for registry
  ownership.
- Build `linux/amd64` and `linux/arm64` in the release workflow.

## Risks / Trade-offs

- Image size → use a slim base and prune the uv cache.
- Healthcheck needs `curl` or a Python one-liner → prefer a Python one-liner to keep the image slim.
