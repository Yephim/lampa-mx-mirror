# lampa-mx-mirror

Dockerized reverse-proxy mirror for the Lampa web UI served at [lampa.mx](http://lampa.mx/). The container accepts browser traffic and forwards it to the origin with the correct `Host` header so the static app loads as on the official site.

This is a **personal infrastructure** mirror (availability, your network, your domain). It does not redistribute application source beyond what the origin already serves to browsers.

## Requirements

- Docker Engine and Docker Compose v2 (or compatible: Podman with compose)

## Quick start

```bash
cp .env.example .env
# optional: edit .env
docker compose up -d --build
```

Open `http://localhost:8080` (or the host port from `PUBLISH_PORT`).

## Environment

| Variable | Default | Description |
|----------|---------|-------------|
| `PUBLISH_PORT` | `8080` | Published HTTP port on the host |
| `MIRROR_UPSTREAM` | `lampa.mx` | Origin hostname (no scheme) |
| `MIRROR_HOST` | `lampa.mx` | `Host` header sent to the origin |
| `MIRROR_SCHEME` | `http` | `http` or `https` to reach the origin |
| `NGINX_RESOLVER` | `127.0.0.11` | DNS resolver inside Docker (embedded DNS) |

If direct `https` to the origin fails on your network (some TLS/Cloudflare setups), keep `MIRROR_SCHEME=http` and terminate TLS in front of this container (e.g. another reverse proxy or a CDN).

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
