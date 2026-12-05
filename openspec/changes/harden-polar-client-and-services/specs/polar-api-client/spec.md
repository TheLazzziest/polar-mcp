## Purpose

Provide a compiler-checked Polar client whose requests, authentication, and failures are correct per call.

## ADDED Requirements

### Requirement: Path parameter substitution

The client MUST substitute path parameters, including type modifiers such as `{exercise_id:str}`, into the request URL.

#### Scenario: Get a single exercise

- **WHEN** the client calls `get_exercise(exercise_id="abc")`
- **THEN** the request URL is `/v3/exercises/abc` and contains no template braces

### Requirement: Query parameter handling

The client MUST merge route-level and call-level query parameters, MUST omit unset values, and MUST serialize booleans as Polar expects.

#### Scenario: Exercise detail flags

- **WHEN** the client requests an exercise with `samples=true` and `zones=true`
- **THEN** the outgoing query contains both flags and omits unset `route`

### Requirement: Per-request authentication

The client MUST accept a Polar bearer token for each call and MUST NOT use a process-wide token or client.

#### Scenario: Header carries the caller token

- **WHEN** a service call is made on behalf of a user
- **THEN** the `Authorization` header is `Bearer <that user's token>`

#### Scenario: Concurrent calls stay isolated

- **WHEN** two calls run concurrently with different tokens
- **THEN** each request carries its own token

### Requirement: Client-credentials transport

The client MUST support a client-credentials transport for partner-level operations such as webhooks, using Basic auth with the Polar client id and secret.

#### Scenario: Webhook call

- **WHEN** a webhook operation runs
- **THEN** the request uses Basic auth and never a user bearer token

### Requirement: Complete v3 registry

The route registry MUST cover every operation in the vendored spec and MUST raise a clear error for an unimplemented route.

#### Scenario: Unknown route

- **WHEN** a caller requests a method and path absent from the registry
- **THEN** the client raises an error naming the method and path

### Requirement: Rate-limit and error mapping

The client MUST expose Polar rate-limit headers and MUST map `401`, `403`, `404`, and `429` to distinct domain errors; `429` MUST carry the reset value.

#### Scenario: Rate limit response

- **WHEN** Polar returns `429` with `RateLimit-Reset: 42`
- **THEN** the raised error is a rate-limit error with reset `42`

#### Scenario: Not found

- **WHEN** Polar returns `404` for an exercise
- **THEN** the raised error identifies the missing exercise
