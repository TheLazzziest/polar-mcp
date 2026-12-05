## 1. Fix request construction

- [ ] 1.1 Replace `PathTemplate` substitution with a resolver for `{name}` and `{name:str|int|uuid}`; verify URL tests for every route leave no braces.
- [ ] 1.2 Make the registry instance-scoped and add a `routes()` iterator; verify two client instances do not share routes.
- [ ] 1.3 Merge route and call query parameters, drop unset values, and cover boolean serialization; verify the `samples`/`zones` test.
- [ ] 1.4 Fix the user delete path (`/v3/users/{user-id}`), add the auth header, and replace the FIT parser; verify each with a unit test.

## 2. Service layer

- [ ] 2.1 Add a `PolarClient` factory that builds `httpx.AsyncClient(auth=BearerAuth(token), base_url=...)`; verify the header test.
- [ ] 2.2 Add `src/services/{exercises,activity,users,health,webhooks}.py`; verify each family with `respx` tests.
- [ ] 2.3 Add the error taxonomy and rate-limit parsing; verify tests for `401`, `404`, and `429` with reset.
- [ ] 2.4 Add the client-credentials client factory for webhook operations; verify the Basic-auth test.
- [ ] 2.5 Add a CI guard that services import no FastAPI, Typer, or FastMCP symbols; verify the grep passes.
