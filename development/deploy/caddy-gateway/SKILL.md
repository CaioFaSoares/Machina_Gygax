---
name: coolify-https-gateway
description: Use when a service on a Coolify server must be reached over HTTPS but only a range of ports is open (80 and 443 are not reachable). Builds a Caddy gateway with DNS-01 certificates that routes many services through one open port by hostname.
---

# coolify-https-gateway

A Caddy reverse proxy built with xcaddy and the `caddy-dns/duckdns` module. Certificates are issued by DNS-01, so
no port 80 or 443 is needed. One open port serves many services, selected by hostname:
`<name>.<domain>:<port>`.

Files: `Dockerfile`, `Caddyfile`, `sites/example.caddy`, `compose.sidecar.yaml` (all in this directory).

## 1. Decide the scenario

| Scenario | Action |
| --- | --- |
| (a) The app has its own compose with a host-bound port | Add the sidecar to the app's compose. The app switches `ports` to `expose`; the gateway publishes the open port. |
| (b) The app already publishes a port and must not be touched | Add a `name.domain:port` block to an existing gateway, pointing at `host.docker.internal:<port>`. No change to the app. |
| (c) The app exists only on Coolify's internal network | The gateway joins the external `coolify` network and points at the container name. The app enables "Connect to Predefined Network". |
| (d) The app wants its own Caddy | The same sidecar in its compose, with another DuckDNS subdomain or another port. |

## 2. Steps in Coolify

The paths in `compose.sidecar.yaml` (`build: .`, `./Caddyfile`, `./sites`) are relative to this directory.

- Scenarios (b) and (c): deploy the kit as its own resource. Copy this directory into a repository, set Base
  Directory to it and Compose Location to `compose.sidecar.yaml`.
- Scenarios (a) and (d): copy this directory into the app's repository (for example as `gateway/`), paste the
  `gateway` service and the volumes into the app's compose, and prefix the three paths with that directory
  (`build: ./gateway`, `./gateway/Caddyfile`, `./gateway/sites`).

Then:

1. Use the Docker Compose build pack.
2. Leave Domains empty. Coolify's proxy owns 80 and 443, which are not reachable.
3. Set the environment variables: `GW_DOMAIN`, `GW_PORT`, `GW_UPSTREAM`, `DUCKDNS_TOKEN`; optional `GW_BIND`.
4. For scenario (c), uncomment the `coolify` network in both places. The external network exists on a Coolify
   server. `[run]` `docker compose config` passes on a machine without it; `[INFERENCE]` `up` fails there.
5. Deploy. The first build is slow because xcaddy compiles Caddy.

## 3. Address

Always `https://<name>.<domain>:<port>`. A link without the port lands on 443, which is another service.

DuckDNS sub-subdomains resolve to the base domain's IP. `[run]` observed by the owner with `dig` on a
sub-subdomain. The DuckDNS TXT record applies to all sub-subdomains. `[doc]` <https://www.duckdns.org/spec.jsp>

One certificate per name, no wildcard. `[INFERENCE]` A wildcard plus the apex in one issuance needs two TXT
records at the same time, which DuckDNS cannot hold.

`host.docker.internal` resolves through `extra_hosts: host-gateway`. `[doc]` Docker Compose reference, `extra_hosts`.

## 4. On-site lab (NAT hairpin)

LAN clients may not reach the server's public IP. Options:

- Local DNS (split-horizon), or `/etc/hosts` entries, pointing the names to the LAN IP. The certificate stays
  valid because it is bound to the name, not the address.
- Publish the port on the LAN interface too (`GW_BIND`), so the same URL works inside and outside.

## 5. Connect to an app catalog or launcher

Register the tool with the HTTPS URL, port included. If the gateway fronts the catalog host itself, that
host's public-URL setting must equal the URL including the port.

## 6. Failures

| Symptom | Cause |
| --- | --- |
| Another service's page appears | The URL lacks the port. |
| Nothing answers | Wrong or busy port. |
| Certificate error | Read the gateway logs: token or DNS problem. |
| `host.docker.internal` does not resolve | `extra_hosts` is missing. |
| The container name does not resolve | The `coolify` network is not joined. |

## 7. Verification

```sh
GW_DOMAIN=example.duckdns.org GW_PORT=12027 GW_UPSTREAM=host.docker.internal:8080 \
DUCKDNS_TOKEN=dummy docker compose -f compose.sidecar.yaml config
dig <name>.<domain>
curl -I https://<name>.<domain>:<port>
```

## 8. Limits

- A service is exactly as public as it already was. There is no login in front.
- DuckDNS is a dependency for issuance and renewal.
- Another DNS provider: swap the module in the `Dockerfile`.
