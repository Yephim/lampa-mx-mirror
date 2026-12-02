# lampa-mx-mirror

Dockerized reverse-proxy mirror for the Lampa web UI served at [lampa.mx](http://lampa.mx/). The container accepts browser traffic and forwards it to the origin with the correct `Host` header so the static app loads as on the official site. The same Compose file can run **[TorrServer](https://github.com/YouROK/TorrServer)** next to it, with HTTP authentication enabled.

This is a **personal infrastructure** mirror (availability, your network, your domain). It does not redistribute application source beyond what the origin already serves to browsers.

## Requirements

- Docker Engine and Docker Compose v2 (or compatible: Podman with compose)

## Quick start

```bash
cp .env.example .env
# optional: edit .env (set TORRSERVER_USER / TORRSERVER_PASSWORD for TorrServer)
python3 scripts/init-torrserver-auth.py
docker compose up -d --build
```

Open the Lampa mirror at `http://localhost:8080` (or the host port from `PUBLISH_PORT`). From another machine on your network, use `http://<this-host-LAN-IP>:8080` (same port).

TorrServer UI and API: `http://localhost:8090` by default (see `TORRSERVER_PUBLISH_PORT`). The browser will prompt for HTTP basic credentials from `torrserver-data/config/accs.db` (created by the init script).

## Environment

| Variable | Default | Description |
|----------|---------|-------------|
| `PUBLISH_BIND` | `0.0.0.0` | Host IP to bind the published port (`0.0.0.0` = all IPv4 interfaces; `127.0.0.1` = local only) |
| `PUBLISH_PORT` | `8080` | Published HTTP port on the host |
| `MIRROR_UPSTREAM` | `lampa.mx` | Origin hostname (no scheme) |
| `MIRROR_HOST` | `lampa.mx` | `Host` header sent to the origin |
| `MIRROR_SCHEME` | `http` | `http` or `https` to reach the origin |
| `NGINX_RESOLVER` | `127.0.0.11` | DNS resolver inside Docker (embedded DNS) |
| `TORRSERVER_USER` | `lampa` | Login name written into `accs.db` when you run the init script (not read by the container directly) |
| `TORRSERVER_PASSWORD` | `change-me` | Password written into `accs.db` when you run the init script |
| `TORRSERVER_PORT` | `8090` | HTTP port **inside** the TorrServer container |
| `TORRSERVER_PUBLISH_BIND` | `0.0.0.0` | Host bind address for TorrServer published port |
| `TORRSERVER_PUBLISH_PORT` | `8090` | Host port mapped to TorrServer |
| `TORRSERVER_RDB` | `0` | `1` starts TorrServer with read-only settings DB (`TS_RDB`) |
| `TORRSERVER_SEARCHWA` | `0` | `1` allows torrent search without auth when HTTP auth is on (`TS_SEARCHWA`) |

If direct `https` to the origin fails on your network (some TLS/Cloudflare setups), keep `MIRROR_SCHEME=http` and terminate TLS in front of this container (e.g. another reverse proxy or a CDN).

### TorrServer and authentication

The stack uses the upstream image [`ghcr.io/yourok/torrserver`](https://github.com/YouROK/TorrServer) with **`TS_HTTPAUTH=1`**. Credentials live in **`torrserver-data/config/accs.db`** in JSON form, as [documented upstream](https://github.com/YouROK/TorrServer#authentication). Run **`python3 scripts/init-torrserver-auth.py`** after editing `TORRSERVER_USER` / `TORRSERVER_PASSWORD` in `.env` so the file is created before the first `docker compose up` (the directory `torrserver-data/` is gitignored). If `accs.db` already exists, the script does nothing; to rotate the password, edit or delete that file, then restart the `torrserver` service.

## External access (LAN / internet)

Compose publishes the mirror on **`PUBLISH_BIND`:`PUBLISH_PORT`** (default **all IPv4 interfaces** on port **8080**). TorrServer is published separately on **`TORRSERVER_PUBLISH_BIND`:`TORRSERVER_PUBLISH_PORT`** (default **8090**). Open the corresponding ports in the host firewall if needed, for example on Ubuntu with UFW: `sudo ufw allow 8080/tcp` and `sudo ufw allow 8090/tcp` (adjust if you changed the variables). For exposure to the public internet, put TLS and access control in front of this stack (reverse proxy, VPN, or cloud load balancer); do not rely on plain HTTP alone on untrusted networks.

## Publish to GitHub

```bash
cd lampa-mx-mirror
git init
git add .
git commit -m "Initial commit: Docker mirror for lampa.mx"
git branch -M main
git remote add origin https://github.com/<your-username>/lampa-mx-mirror.git
git push -u origin main
```

Create the empty repository in the GitHub UI first, or install [GitHub CLI](https://cli.github.com/) and run `gh repo create lampa-mx-mirror --public --source=. --remote=origin --push`.

## License

MIT
