---
title: Internal read-only access
description: Let visitors on the organisation's internal network open selected projects without signing in, read-only. Off by default; the settings, the proxy rules, the Helm values and the threat model.
---

# :material-lan-connect:{ style="color: #009688" } Internal read-only access

<span class="ver-badge">v1.25.0+</span>

An instance behind single sign-on (SSO) can let people on the organisation's internal network open selected projects without signing in. They can read them and cannot change them. Typical uses: a dashboard on a lab screen, a link pasted into an internal wiki, a colleague with no account.

It is **off by default** and needs three decisions:

1. **The administrator turns it on** for the instance and lists the internal networks and the host names internal visitors use.
2. **A project owner opens a project** to it, with the **Internal read-only access** switch on the project's Permissions page. The switch asks for an explicit acknowledgement, and turning it off takes effect at once.
3. **The visitor chooses to browse read-only** on the sign-in page. Signing in stays available.

Without all three, nothing changes: a request without a token gets a 401 as before. Opening a project to everyone, from any network and without an account, is a different decision: the **Public** position of [project visibility](project-visibility.md).

## What an internal reader can and cannot do { #reader }

An internal reader is a visitor without a token whose request comes from an allowed network. Such a visitor:

- **sees only the projects whose owner opened them**, plus the Public projects where the instance allows those. Not Instance projects, not projects shared with everyone, not any other project. The lists of projects and dashboards show those only;
- **reads at viewer level**: dashboards, their figures, tables and maps, filter values, data collection schemas and images;
- **cannot write anything**: no save, edit, delete, comment, annotation, version or token. Those routes keep answering 401;
- **cannot reach the account or admin pages**: the profile, groups, tokens, admin and the CLI configuration answer 401;
- **may export, only if the administrator also allows it** (`DEPICTIO_AUTH_INTERNAL_ANONYMOUS_EXPORTS_ENABLED`). The [offline copy and the HTML report](../../features/offline-exports.md#public-visitors) then come with the limits that apply to visitors of a public project: no figure source code, no Python runtime, author code removed from the report. Exports are rate-limited per address and fail closed when Redis is down.

The viewer shows an **Internal read-only access** marker at the bottom of every page, with a **Sign in** button, for as long as the visitor browses this way.

## Settings { #settings }

| Variable | Default | Meaning |
| --- | --- | --- |
| `DEPICTIO_AUTH_INTERNAL_ANONYMOUS_ENABLED` | `false` | Master switch. Ignored in public and single-user mode |
| `DEPICTIO_AUTH_INTERNAL_ANONYMOUS_ALLOWED_NETWORKS` | empty | The visitors' networks as CIDRs, comma-separated (`10.20.0.0/16,192.168.40.0/24`). Empty keeps the feature off |
| `DEPICTIO_AUTH_INTERNAL_ANONYMOUS_TRUSTED_PROXIES` | empty | Every reverse proxy between those visitors and the API, as CIDRs. Only these proxies' `X-Forwarded-For` and `X-Real-IP` headers are believed |
| `DEPICTIO_AUTH_INTERNAL_ANONYMOUS_ALLOWED_HOSTS` | empty | **Required.** The host names internal visitors use (the `Host` header, port ignored), comma-separated. A request addressed to any other name is not admitted, which stops DNS rebinding. Empty keeps the feature off |
| `DEPICTIO_AUTH_INTERNAL_ANONYMOUS_EXPORTS_ENABLED` | `false` | A second opt-in: also allow offline copies and report renders |

The server refuses to start when a network is malformed or covers every address (`/0`). An empty network or host list does not stop it: the feature stays off, and a missing host list is logged as an error. All variables are also in the [environment reference](../../installation/env-reference.md#authentication).

## Get the trusted proxies right { #proxies }

The API decides by address, so it must see the visitor's real one.

- When the TCP peer is **not** a trusted proxy, its own address is used and any `X-Forwarded-For` or `X-Real-IP` header is ignored. A client cannot claim an address.
- A peer that is not a trusted proxy but sends `X-Forwarded-For`, `X-Real-IP` or `Forwarded` is refused, rather than judged by the proxy's own address. A forgotten `..._TRUSTED_PROXIES` therefore fails closed: with the bundled image every request reaches the API from the viewer's nginx, and nobody is admitted until that nginx is listed. A corporate forward proxy that adds `X-Forwarded-For` must be listed too.
- When the peer **is** a trusted proxy, `X-Forwarded-For` is read from the right: the first hop that is not itself a trusted proxy is the visitor. Anything further left could have been written by the client.

In the Docker image, the viewer's nginx proxies `/depictio/api` to the backend, so the trusted proxies are that nginx plus whatever sits in front of it (an ingress controller, a load balancer).

**Keep the infrastructure out of the allowed networks.** If a load balancer or node rewrites the source address (SNAT, for instance a Kubernetes Service with `externalTrafficPolicy: Cluster`), every visitor from the internet arrives with a node address. When that range is inside an allowed network, every visitor from the internet is an internal reader. Allow only the visitors' ranges (office, VPN), and keep client addresses intact on the way in (`externalTrafficPolicy: Local`, or the PROXY protocol).

## Kubernetes (Helm) { #helm }

Set the variables under `backend.env`; networks, proxies and hosts accept a comma-separated string or a YAML list. The chart's `examples/values-internal-readonly.yaml` is a complete example. It also uses `extraIngresses`, a chart value added in v1.25.0 that creates further Ingress objects. An internal ingress on an internal ingress class, with its own host name, TLS and a source-range allowlist, leaves the public ingress to the SSO users:

```yaml
extraIngresses:
  - name: internal
    ingressClassName: nginx-internal
    annotations:
      nginx.ingress.kubernetes.io/whitelist-source-range: "10.20.0.0/16"
    hosts:
      - host: depictio.intranet.example.org
        paths:
          - path: /
            service: { name: depictio-viewer, port: 80 }
```

Each entry becomes `<release>-<name>-ingress`. A path names a chart Service by its suffix (`depictio-viewer`, `depictio-backend`).

## Check it { #check }

From a machine on an internal network:

```bash
curl -s https://depictio.intranet.example.org/depictio/api/v1/auth/me/optional | jq .internal_readonly
# {"available": true, "exports": false, "scope": "internal"}
```

`available` is true only when this request qualifies **and** at least one project is open. Run the same request from outside: it must say `false` (or `"scope": "public"` where the instance allows [Public projects](project-visibility.md#public-behind-sign-in), which that visitor reads only). Then open the project's Permissions page as an owner and turn the switch on. Only owners and administrators can change it; on a published (locked) project, only an administrator. Creating, updating or importing a project never sets it.

## Threat model { #threat-model }

**What is protected.** The data and dashboards of every project that was not opened, every write, and other users' tokens and settings. An opened project is read as a public project is: its members are listed with their email addresses, as on its Permissions page.

**Who is trusted.** Anyone whose request reaches the API from an allowed network through the listed proxies. There is no account, so there is no audit trail per person and no way to revoke one person's access. To shut the door, close the project or turn the feature off.

| Threat | Mitigation |
| --- | --- |
| A client outside forges `X-Forwarded-For` or `X-Real-IP` | Headers are read only from trusted proxies, rightmost untrusted hop first |
| Infrastructure rewrites source addresses into an allowed range | A trusted proxy's own address is never admitted. Allowed networks must exclude node, pod and load-balancer ranges |
| A proxy missing from the trusted list relays everyone from its own internal address | A peer that is not trusted and sends a forwarding header is refused |
| A misconfiguration opens everything | `/0` and malformed networks stop the server. An empty network or host list keeps the feature off. It is ignored in public and single-user mode |
| The reader reads more than intended | It gets the opened projects at viewer level only, never Instance projects or projects shared with everyone. Routes are default-deny and listed one by one |
| A stale or forged token is downgraded to the reader | A request carrying any token never becomes the reader: an invalid token is a 401 |
| A foreign web page reads the instance through an internal browser | DNS rebinding: the allowed host names are required. Cross-origin: a request the browser marks `Sec-Fetch-Site: cross-site` or `same-site` never becomes the reader, whatever CORS allows |
| Exports exhaust the workers, or one visitor sees another's export | Limits per resolved address, failing closed; jobs belong to the visitor's address plus a random session id |

**Known limitation.** A filter that reaches another data collection through a link (other than a region link) is resolved on the caller's behalf with the caller's token. An internal reader has none, so such a link does not narrow the linked components for it: they show every row. Filters on a component's own collection, and region links, apply as usual.

**Residual risk.** Anyone on an allowed network can read an opened project, so treat opening a project like posting its dashboards on the intranet. Address-based trust is only as good as the network's own boundaries: a VPN that admits contractors admits them here too.

## See also

- [Project visibility](project-visibility.md)
- [Authentication modes](../guides/authentication-modes.md) and [Single sign-on](../../installation/sso/index.md)
- [Security](../../features/security.md#internal-read-only-access)
