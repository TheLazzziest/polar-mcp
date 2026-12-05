## 1. Metadata

- [ ] 1.1 Add `server.json` and `smithery.yaml`; verify `mcp-publisher validate server.json`.
- [ ] 1.2 Add the version/tag consistency script and a CI check; verify a mismatch fails.

## 2. Pipelines

- [ ] 2.1 Add `.github/workflows/ci.yml`; verify a pull request runs lint, tests, wheel build, Docker build, and manifest validation.
- [ ] 2.2 Add `.github/workflows/release.yml` with PyPI trusted publishing and multi-arch GHCR + Docker Hub pushes; verify with a pre-release tag.
- [ ] 2.3 Add the MCPB asset and registry OIDC steps; verify a dry run publishes the asset and the registry entry.
