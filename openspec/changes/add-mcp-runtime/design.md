## Context

See `proposal.md` — Why. FastMCP 4.2 is current and is built on MCP SDK v2; it uses `httpx2`
internally while our Polar client uses `httpx` + Authlib.

## Goals / Non-Goals

**Goals:** a stable tool contract; zero central edits when adding a tool family; consistent errors.

**Non-Goals:** OAuth, static tokens, and the concrete Polar tools.

## Decisions

- Autodiscover modules under `src/mcp/tools/` so parallel changes only add files instead of editing
  a shared registry. Each module exposes `register(mcp, services)`.
- Tiers are a startup filter (`POLAR_TOOL_TIERS`) applied to tool tags; tier names follow
  workspace-mcp: `core`, `health`, `users`, `admin`.
- Tools receive an `Identity` object resolved by an injectable resolver. In this change the
  resolver returns a configured identity; authentication changes add provider modules under
  `src/auth/providers/` and are auto-discovered, so they never edit `server.py`.
- `src/core/settings.py` defines the full settings schema now, including future auth and storage
  fields, so later parallel changes never edit it.
- `src/auth/__init__.py` owns the provider protocol and autodiscovery; parallel auth changes add
  one module each (`providers/oauth.py`, `providers/static.py`).
- `tests/conftest.py` owns shared fixtures (`settings`, `mcp_client`, `token`) so tool changes add
  test files without editing it.
- Keep `httpx` inside the Polar client. Never pass an `httpx` client to FastMCP; if a FastMCP API
  needs a client, use `httpx2`.
- One error boundary maps domain errors to `ToolError` and redacts token-shaped strings.

## Risks / Trade-offs

- Auto-discovery hides registration in imports → a snapshot test lists every expected tool.
- The identity resolver is a temporary seam → the auth change must replace it before release; the
  runtime test asserts it is not left as a constant.
