# games-site

Source for four static distributor websites hosted on Railway (project `gamebridge-api`).

| Folder | Domain | Railway service |
|---|---|---|
| `vegassweep-site/` | vegassweepdistributor.com | `vegassweep-site` |
| `cashfrenzy-site/` | cashfrenzy777distributor.com | `cashfrenzy-site` |
| `gameroom-site/` | gameroom777distributor.com | `gameroom-site` |
| `crowncodex-site/` | crowncodexofficialdistributor.com | `crowncodex-site` |

Each folder is a self-contained site: plain HTML, CSS, JS and images, no build step.
A small Python server (`server.py`) serves the files, and the `Dockerfile` starts it.

## Preview locally

```bash
cd gameroom-site
python3 server.py
```

Then open http://localhost:8080/

## Deploy

The Railway services are deployed with the Railway CLI, not from this repository.
From inside a site folder:

```bash
railway up --ci -s gameroom-site -e production -p gamebridge-api
```

Use the matching service name for each folder.

## History

- First commit: the sites exactly as they were live on Dec 13, 2026.
- Second commit: SEO and technical fixes (see `CHANGES.md`). These are not live until deployed.
