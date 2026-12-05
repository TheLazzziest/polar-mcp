## Context

See `proposal.md` — Why. The registry is functional but has several correctness bugs, and there is
no layer between the HTTP client and the future MCP tools.

## Goals / Non-Goals

**Goals:** correct request construction; one token per call; a service API tools can depend on.

**Non-Goals:** adding new Polar endpoints or MCP code.

## Decisions

- Replace `string.Template` substitution with an explicit `{name}` / `{name:type}` resolver.
  `string.Template` only understands `$`, which is why URLs contain literal braces today.
- Make the route registry per-class (not a base-class `ClassVar`) and expose a `routes()` iterator
  so MCP tool registration can enumerate it.
- Introduce `src/services/*` that take `(token, params)` and return domain results. Tools depend on
  services, not on the client internals.
- Use one `httpx.AsyncClient` per call, authenticated with `BearerAuth`. No process-global token.
- Error taxonomy: `PolarAuthError`, `PolarNotFoundError`, `PolarRateLimitError(reset)`, and a
  generic `PolarAPIError(status, message)`.

## Risks / Trade-offs

- A client per call has connection-setup overhead → acceptable at Polar's rate limits; revisit with
  a pooled client keyed by token only if profiling shows a problem.
- Generated model names may differ from the existing hand-written ones → the service layer is the
  only place that adapts them.
