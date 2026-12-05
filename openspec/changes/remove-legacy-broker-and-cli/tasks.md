## 1. Removal

- [ ] 1.1 Delete the legacy modules and their tests; verify `uv run pytest` passes and no import references remain.
- [ ] 1.2 Remove the unused dependencies and update the lockfile; verify `uv sync --locked` and `uv build`.

## 2. Acceptance and docs

- [ ] 2.1 Add the acceptance script covering OAuth and static modes across all tiers; verify it passes against the container.
- [ ] 2.2 Finalize `docs/oauth.md` and add `docs/threat-model.md`, `docs/tools.md`, and `docs/deployment.md`; verify every documented command runs.
- [ ] 2.3 Revoke the token stored in `state.json`, keep it as a fixture, and update `CHANGELOG.md`; verify no secret remains in the tree.
