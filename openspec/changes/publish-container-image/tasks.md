## 1. Image

- [ ] 1.1 Rewrite the Dockerfile as a multi-stage uv build with non-root UID, port 8000, healthcheck, and OCI label; verify `docker build`.
- [ ] 1.2 Verify a container run in static mode reaches `/health` and lists tools.
- [ ] 1.3 Update `.dockerignore` and add an image-size smoke check; verify the build context excludes tests and caches.
