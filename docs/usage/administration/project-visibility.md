---
title: Project visibility
description: Private, Instance and Public: who may read a project, the switch an administrator turns on to allow Public behind sign-in, and the API behind the Permissions page.
---

# :material-eye-outline:{ style="color: #009688" } Project visibility

<span class="ver-badge">v1.25.0+</span>

A project's visibility says who may read it. The project's **Permissions** page offers three positions, as a segmented control:

| Position | Who reads it | Stored as |
| --- | --- | --- |
| **Private** | Its members: owners, editors, viewers and their groups | `is_public: false` |
| **Instance** | Every signed-in account of the instance | `is_public: true`, `anonymous_read: false` |
| **Public** | Anyone, without an account, read-only | `is_public: true`, `anonymous_read: true` |

Before v1.25.0 the single **Public** switch meant two things: every signed-in account on an instance behind sign-in, and the whole internet on a [public-mode](../guides/authentication-modes.md#public-mode) instance. The three positions name both, and let an instance behind sign-in also offer the second. A project made public before keeps reading as it did: **Instance** behind sign-in, **Public** on a public-mode instance.

Only owners, system administrators and the admins of an owning group can change the position. A published (locked) project can only be changed by a system administrator. The viewer asks for confirmation when a project moves up (Private to Instance, anything to Public), and moving to Public asks for an explicit acknowledgement. Moving down applies at once.

!!! info "Not the same as internal read-only access"
    [Internal read-only access](internal-readonly-access.md) is a separate, independent opt-in for visitors on the organisation's internal networks. Its switch stays on the Permissions page under Private and Instance. Under Public it is hidden, since Public already covers those visitors, unless it is still on, so an owner can always turn it off.

## Public on an instance behind sign-in { #public-behind-sign-in }

**Off by default.** An administrator allows it:

```bash
DEPICTIO_AUTH_ANONYMOUS_PUBLIC_PROJECTS_ENABLED=true
```

Set it on the API and the worker, like the rest of `DEPICTIO_AUTH_*`. With Helm, put it under `backend.env`. The server reports it as `features.anonymous_public_projects` in `/depictio/api/v1/utils/server-info`. While it is off, the **Public** segment is disabled and says why.

A visitor without a token is then a read-only reader with a *public* scope:

- it reads **only Public projects**, at viewer level, never Instance, Private or internal-only ones. The lists of projects and dashboards show those only;
- writes, comments, the account and admin pages, tokens and the CLI keep answering 401;
- it never exports: the export routes stay closed to it, whatever `DEPICTIO_AUTH_INTERNAL_ANONYMOUS_EXPORTS_ENABLED` says. The pre-built [offline copies for visitors of a public project](../../features/offline-exports.md#public-visitors) are unchanged;
- a request that carries a token, even an invalid one, never becomes this reader, and neither does one the browser marks as made by a page on another site;
- there is no network or host requirement: the project is the internet's.

The sign-in page offers **Browse public projects** once at least one Public project exists, and the viewer shows a **Public read-only access** marker with a **Sign in** button for as long as the visitor browses this way.

Turning the switch off closes every Public project at once. The projects keep their position and are read by signed-in accounts only until it is on again.

!!! warning "Public means posted on the internet"
    The readers of a Public project are not identified, and the project's members are listed to them with their email addresses, as on its Permissions page.

## Public-mode and single-user instances { #other-modes }

- **Public mode** (`DEPICTIO_AUTH_PUBLIC_MODE`): **Public** is the plain `is_public` of before. The instance's anonymous user already reads every public project, so no switch is needed. **Instance** is disabled (the API answers 409): anyone can get a guest account there, so "every signed-in account" would mean everyone.
- **Single-user mode**: **Public** is disabled. Every visitor is the administrator, so there is nobody else to open a project to.

## The API { #api }

`PUT /depictio/api/v1/projects/{id}/visibility` with `{"visibility": "private" | "instance" | "public", "acknowledged": true | false}`:

- owners, system administrators and admins of an owner group only (403 otherwise);
- a locked project: system administrators only (409 otherwise);
- moving **up to Public** needs `acknowledged: true` (422 otherwise) and the instance switch above (404 while it is off). Moving down is never refused for the switch;
- `instance` on a public-mode instance: 409;
- it writes `is_public` and `anonymous_read` together, and applies `is_public` to the project's dashboards and to the public offline copies.

`anonymous_read` belongs to the server: creating, updating or importing a project never sets it, and an import keeps the value of the project it replaces. The older `POST /projects/toggle_public_private` still works, and making a project private through it also clears `anonymous_read`.

## See also

- [Project permissions](../projects/guide.md#project-permissions) and [Groups](groups.md)
- [Authentication modes](../guides/authentication-modes.md)
- [Security](../../features/security.md#project-visibility)
