Game Room - website source
Domain: https://gameroom777distributor.com/
Exported: Dec 13, 2026 (PKT). This is the exact source that is live on the domain
(every page, image and file was compared byte-for-byte with the live site).

WHAT IS IN THIS FOLDER
- Static website: plain HTML, CSS, JS and images. There is no build step.
- Each page is a folder with an index.html inside (for example game-room-backend/index.html, blog/<post>/index.html).
  Edit those HTML files directly. The home page is index.html.
- assets/ holds the CSS, JavaScript, images and the live chat widget.
- sitemap.xml and robots.txt are served as they are. If you add or remove a page,
  update sitemap.xml too.
- redirects.json lists old URLs and where they 301 redirect to. Keep it.
- The two 32-character .txt files in the root are public IndexNow key files. Keep them.

HOW TO PREVIEW LOCALLY
  python3 server.py
  then open http://localhost:8080/
  (server.py is a small Python web server. It sends www.gameroom777distributor.com to gameroom777distributor.com
  with a 301 redirect.)

HOW IT RUNS ON RAILWAY
- Railway project: gamebridge-api
- Railway service: gameroom-site
- The Dockerfile uses python:3.12-slim and starts: python server.py
  The server listens on the PORT environment variable (default 8080).
- To deploy changes from this folder (needs Railway CLI access to the account):
    railway up --ci -s gameroom-site -e production -p gamebridge-api

This folder contains no passwords, tokens or API keys.

UPDATE Dec 13, 2026: this copy has SEO/technical fixes applied on top of the live version and has not been deployed yet.
See CHANGES.md in the repository root.
