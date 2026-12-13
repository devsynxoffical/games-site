Vegas Sweep (latest site, vegassweepdistributor.com) - website source
Domain: https://vegassweepdistributor.com/
Exported: Dec 13, 2026 (PKT). This is the exact source that is live on the domain
(every page, image and file was compared byte-for-byte with the live site).

WHAT IS IN THIS FOLDER
- Static website: plain HTML, CSS, JS and images. There is no build step.
- Each page is a folder with an index.html inside (for example pricing/index.html, vegas-sweeps-api/index.html).
  Edit those HTML files directly. The home page is index.html.
- assets/ holds the CSS, JavaScript, images and the live chat widget.
- sitemap.xml and robots.txt are served as they are. If you add or remove a page,
  update sitemap.xml too.
- The 32-character .txt file in the root is a public IndexNow key file. Keep it.
- Note: this is the newer Vegas Sweep site on vegassweepdistributor.com (no 's' at the end
  of vegassweep). It is not the older vegassweepsdistributors.com site.

HOW TO PREVIEW LOCALLY
  python3 server.py
  then open http://localhost:8080/
  (server.py is a small Python web server. It sends www.vegassweepdistributor.com to vegassweepdistributor.com
  with a 301 redirect.)

HOW IT RUNS ON RAILWAY
- Railway project: gamebridge-api
- Railway service: vegassweep-site
- The Dockerfile uses python:3.12-slim and starts: python server.py
  The server listens on the PORT environment variable (default 8080).
- To deploy changes from this folder (needs Railway CLI access to the account):
    railway up --ci -s vegassweep-site -e production -p gamebridge-api

This folder contains no passwords, tokens or API keys.

UPDATE Dec 13, 2026: this copy has SEO/technical fixes applied on top of the live version and has not been deployed yet.
See CHANGES.md in the repository root.
