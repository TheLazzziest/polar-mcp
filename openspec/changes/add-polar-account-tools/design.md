## Context

See `proposal.md` — Why. `delete_polar_user` is irreversible and webhooks are partner-level
(client-credentials) operations.

## Decisions

- User tools live in the `users` tier; `delete_polar_user` carries `destructiveHint=True`.
- Webhook tools live in the `admin` tier and are off by default.
- Webhook tools require the public callback URL to be configured; they fail fast otherwise.

## Risks / Trade-offs

- Accidental deletion → require an explicit confirmation argument? The MCP annotation alone is not
  enforcement; document the risk and keep the tool out of the default tier only if operators ask.
  Decision: keep delete in `users` but annotate it; revisit if misuse appears.
