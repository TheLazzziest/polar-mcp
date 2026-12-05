# Change graph

Thirteen small changes replace the former `add-polar-mcp-server` monolith. Each change is
independently reviewable and shippable; the dependency graph determines the order.

## Tracks and parallelism

```
Foundation (sequential)
  1 add-polar-openapi-contract
        |
  2 harden-polar-client-and-services
        |
  3 add-mcp-runtime
        |
        +----------------+----------------+----------------+
        |                |                |                |
  4 add-oauth-     5 add-static-    6 add-polar-     9 publish-python-
    proxy-auth       token-mode     exercise-tools     package
        |                |                |                |
        |                |          7 add-polar-    10 publish-container-
        |                |            health-tools       image
        |                |                |                |
        |                |          8 add-polar-    11 publish-claude-
        |                |            account-tools     bundle
        |                |                |                |
        +----------------+----------------+----------------+
                                      |
                        12 add-mcp-registry-and-release-ci
                                      |
                        13 remove-legacy-broker-and-cli
```

- **After change 3**, changes **4, 5, 6, 7, 8, and 9** can run in parallel.
- **Change 10** depends on **9**; **change 11** depends on **9** and **5**.
- **Change 12** depends on **9, 10, and 11** (CI can start earlier, release cannot).
- **Change 13** depends on **4, 5, 6, 7, 8** and is always last.

## File ownership (parallel safety)

| Change | Owns |
|---|---|
| 1 | `docs/specs/`, `scripts/`, `src/clients/polar/generated/`, `tests/test_polar_models.py` |
| 2 | `src/clients/base/`, `src/clients/polar/{client,contexts}.py`, `src/services/`, `tests/test_client.py` |
| 3 | `src/mcp/{server,context,registry}.py`, `src/core/settings.py`, `src/auth/__init__.py`, `tests/conftest.py`, `tests/test_mcp_runtime.py` |
| 4 | `src/auth/providers/oauth.py`, `docs/oauth.md`, `tests/test_oauth.py` |
| 5 | `src/auth/providers/static.py`, `tests/test_static_mode.py` |
| 6 | `src/mcp/tools/{exercises,activity}.py`, their tests |
| 7 | `src/mcp/tools/health.py`, its tests |
| 8 | `src/mcp/tools/{users,webhooks}.py`, their tests |
| 9 | `pyproject.toml` metadata/scripts, `README.md` (change 3 adds dependencies first) |
| 10 | `Dockerfile`, `.dockerignore` |
| 11 | `manifest.json`, Claude docs, `.mcp.json` |
| 12 | `server.json`, `smithery.yaml`, `.github/workflows/` |
| 13 | deletions, `docs/{threat-model,tools,deployment}.md`, acceptance script |

Tool modules are auto-discovered, so changes 6, 7, and 8 add files and never edit a shared registry.

Change 3 freezes the settings schema and the `src/auth` provider protocol. Changes 4 and 5 each add
one provider module (`providers/oauth.py`, `providers/static.py`) and are auto-discovered, so they
never edit `src/mcp/server.py`, `src/core/settings.py`, or each other's files.

Changes 3 and 9 both edit `pyproject.toml`: change 3 adds dependencies, change 9 renames and updates
metadata. They are sequential (9 depends on 3), so this is not a parallel conflict.

## Working in parallel

1. Land 1–3 on `main` first; they are the contract.
2. Create one git worktree per parallel change (`git worktree add ../polar-<change> <branch>`).
3. Keep the interfaces fixed: `PolarClient(token)`, `src.services.*`, `Identity`, `register(mcp)`.
4. Rebase on `main` daily; run `openspec validate <change> --strict` before review.
5. Merge order follows the graph, not the calendar. Archive each change when its tasks are done.
