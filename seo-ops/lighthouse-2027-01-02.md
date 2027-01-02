# Lighthouse mobile, 2 January 2027

Home page and 5 money pages per site, run against each site's own server.py locally (the live domains are not reachable from this workspace). Lighthouse 12, mobile, simulated throttling.

| Page | Performance | Accessibility | Best practices | SEO | LCP | CLS | TBT | Render-blocking |
|---|---|---|---|---|---|---|---|---|
| cashfrenzy / | 97 | 100 | 100 | 100 | 2.6 s | 0.003 | 0 ms | none |
| cashfrenzy /buy-cash-frenzy-credits/ | 100 | 100 | 100 | 100 | 1.5 s | 0 | 0 ms | none |
| cashfrenzy /cash-frenzy-admin-panel/ | 100 | 100 | 100 | 100 | 1.5 s | 0 | 40 ms | none |
| cashfrenzy /cash-frenzy-api-integration/ | 100 | 100 | 100 | 100 | 1.5 s | 0 | 0 ms | none |
| cashfrenzy /cash-frenzy-backend/ | 100 | 100 | 100 | 100 | 1.5 s | 0 | 20 ms | none |
| cashfrenzy /cash-frenzy-distributor/ | 100 | 100 | 100 | 100 | 1.5 s | 0 | 40 ms | none |
| crowncodex / | 97 | 100 | 100 | 100 | 2.5 s | 0 | 50 ms | none |
| crowncodex /buy-crown-codex-credits/ | 100 | 100 | 100 | 100 | 1.1 s | 0 | 20 ms | none |
| crowncodex /crown-codex-admin-panel/ | 100 | 100 | 100 | 100 | 1.3 s | 0 | 30 ms | none |
| crowncodex /crown-codex-api-integration/ | 100 | 100 | 100 | 100 | 1.2 s | 0 | 0 ms | none |
| crowncodex /crown-codex-backend/ | 100 | 100 | 100 | 100 | 1.4 s | 0 | 20 ms | none |
| crowncodex /crown-codex-distributor/ | 100 | 100 | 100 | 100 | 1.2 s | 0 | 20 ms | none |
| gameroom / | 94 | 100 | 100 | 100 | 3.0 s | 0 | 40 ms | none |
| gameroom /buy-game-room-credits/ | 100 | 100 | 100 | 100 | 0.9 s | 0 | 0 ms | none |
| gameroom /game-room-admin-panel/ | 100 | 100 | 100 | 100 | 1.6 s | 0 | 30 ms | none |
| gameroom /game-room-api-integration/ | 100 | 100 | 100 | 100 | 1.4 s | 0 | 0 ms | none |
| gameroom /game-room-backend/ | 99 | 100 | 100 | 100 | 2.0 s | 0 | 10 ms | none |
| gameroom /game-room-distributor/ | 100 | 100 | 100 | 100 | 1.5 s | 0 | 10 ms | none |
| vegassweep / | 93 | 100 | 100 | 100 | 2.6 s | 0.005 | 0 ms | Est savings of 1,720 ms |
| vegassweep /become-vegas-sweeps-distributor/ | 94 | 100 | 100 | 100 | 2.5 s | 0.03 | 0 ms | Est savings of 1,600 ms |
| vegassweep /vegas-sweeps-api/ | 94 | 100 | 100 | 100 | 2.4 s | 0.062 | 0 ms | Est savings of 1,670 ms |
| vegassweep /vegas-sweeps-backend-panel/ | 97 | 100 | 100 | 100 | 1.8 s | 0.087 | 0 ms | Est savings of 710 ms |
| vegassweep /vegas-sweeps-credits-and-points/ | 94 | 100 | 100 | 100 | 2.4 s | 0.062 | 0 ms | Est savings of 1,610 ms |
| vegassweep /vegas-sweeps-promo-9-percent/ | 94 | 100 | 100 | 100 | 2.5 s | 0.031 | 0 ms | Est savings of 1,680 ms |

INP needs real visits (field data); with 0 to 50 ms total blocking time in the lab it is not a concern. The one fix: Vegas loads the Teko Google Font in a render-blocking way on every page.
