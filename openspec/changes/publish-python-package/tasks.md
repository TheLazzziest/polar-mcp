## 1. Packaging

- [ ] 1.1 Rename the project and add `[project.scripts] polar-mcp`; verify `uv build` produces a wheel and sdist.
- [ ] 1.2 Update dependencies, classifiers, and the README; verify `mcp-name: io.github.thelazzziest/polar-mcp` is present.
- [ ] 1.3 Verify `uvx --from dist/*.whl polar-mcp --help` starts and exits cleanly.
- [ ] 1.4 Add a package-contents test that the generated models and tool modules are included.
