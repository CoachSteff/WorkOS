# Integrations (documented, not activated)

Reference notes for external integrations. **None are auto-activated.** Calendar and email default
to **read-only** and **draft-only**; sending or modifying external data always requires explicit
approval, and nothing external is contacted without approval.

For each integration, document: purpose, read permissions, write permissions, data classification,
default behaviour, approval requirements, failure handling.

| Integration | Read | Write | Default behaviour | Approval |
|---|---|---|---|---|
| Calendar | with approval | never auto | read-only | send/modify → explicit |
| Email | with approval | draft only | read + draft only | send → explicit |
| Filesystem | scoped dirs | scoped dirs | explicit dirs only | destructive → explicit |
| Web research | yes | n/a | read-only | publish → explicit |
| MCP services | per server | per server | disabled until configured | side effects → explicit |
| n8n | per flow | per flow | read/draft first | triggers → explicit |
| Local models | yes | n/a | allowed | n/a |

Credentials are never stored here or in any git-controlled file — use the OS keychain, a secure
credential manager, or the connector's own auth.
