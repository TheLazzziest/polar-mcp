## 1. Users

- [ ] 1.1 Implement register, get, and delete user tools with annotations; verify per-tool tests.
- [ ] 1.2 Verify `delete_polar_user` uses `/v3/users/{user-id}` and the caller's token; verify the delete-path test.

## 2. Webhooks

- [ ] 2.1 Implement create/list/get/update/delete/activate/deactivate webhook tools behind `admin`; verify they are absent by default.
- [ ] 2.2 Verify the missing-public-URL error and the admin-tier snapshot.
