# Day 0 plan: gameroom777distributor.com

Written 2 January 2027 under the owner brief (seo-ops/PROMPT.md). Evidence: audit.md, pages.csv, keywords.csv, log.md in this folder. Search Console window: 5 Dec 2026 to 1 Jan 2027 unless stated.

## Where the site stands

- Impressions: 4 in the last 7 days, 35 in the last 28 days over 18 pages. Target: 1,000 a week.
- Google shows almost no query text for this site (most queries are below its privacy threshold). Known: "buy gameroom credits" /buy-game-room-credits/ at 2 to 4.3 and home at 10.7.
- Index status (URL Inspection, 2 Jan): 25 of 34 pages indexed, up from 9 of 24 on 26 Dec. Not indexed: /gameroom-777-online/ and /about/ (unknown to Google); /gameroom-777-download/, /fish-table-games-online/, /blog/how-to-play-bingo/, /services/, /industries/, /sitemap/, /privacy/ (discovered, not indexed).
- So the brief's "almost nothing indexed" is out of date: indexing is now mostly solved, and the gap is impressions. Most indexed pages target brand terms that Google gives to the official gameroom777.com, or terms with almost no searches.

## Indexing checks (brief 7.3, step 1)

Every crawl blocker the brief lists was checked and none is present:
- robots.txt allows all crawlers, including the AI crawlers, and names the sitemap.
- sitemap.xml lists all 34 pages, all return 200, none is noindex or canonicalised away.
- Every page has a self-referencing absolute canonical; no page has noindex.
- Pages are static HTML: navigation, footer and content links are in the server HTML. No JavaScript rendering is involved.
- 0 broken internal links, 0 orphan pages; every money page has 5 or more links in from main content.
- Lighthouse mobile: home 94, money pages 99 to 100, SEO 100.

So Google can crawl everything. The 9 pages that are not indexed are "Discovered, currently not indexed": Google knows the URL and has chosen not to crawl it yet. For a new domain with no external links, that is a crawl priority problem, not a technical one. What moves it: real links from other sites (section 8, owner), pages that are clearly unique (rule 2B.5), and steady internal links from indexed pages (done 1 and 2 Jan: 68 new links across the 4 sites).

Network footprint worth knowing about: all 4 sites share one phone number, one email, one page template and a sitewide link to the same Gamebridge hub. That is honest (one business), but it is also how Google recognises a group of sites. Unique text on each site (2B.5) matters more because of it.

## Uniqueness against the other 3 sites (brief 7.3, step 2)

Only 2 pages share more than 30% of their text with a page on another site:
- /privacy/: 90% shared with the Crown Codex privacy page.
- /sweepstakes-laws-by-state/: 63% shared with the Cash Frenzy hub.
Every other page shares 29% or less (pricing 29%, services 22%, about 20%). Full table in audit.md.

## One intent, one page (7.0)

| Intent | Target page |
|---|---|
| game room distributor | / (home) |
| game room agent, game room agent and distributor | /game-room-distributor/ |
| game room admin panel | /game-room-admin-panel/ |
| game room backend, gameroom backend (260 a month) | /game-room-backend/ |
| game room api | /game-room-api-integration/ |
| buy game room credits | /buy-game-room-credits/ |
| game room 777 online, gameroom online (5,400) | /gameroom-777-online/ (brief 7.3) |
| game room 777 login, gameroom login (590) | /gameroom-777-login/ |
| game room 777 download, game room apk (390) | /gameroom-777-download/ |
| game room games, gameroom games (1,000) | /game-room-games/ |
| fish table games online (880) | /fish-table-games-online/ |
| [state] sweepstakes laws | one page per state (AR, GA, LA, NM, OK, TX) |

Volumes: OpenSEO, US, measured 26 Dec 2026.

## Keep and improve (priority order)

1. The 9 priority pages of brief 7.3: all are in sitemap.xml and linked from the home page or a hub (checked in audit.md, links in). Each is unique (cross-site share 0% to 22%). /blog/how-to-play-bingo/ is still to be requested in Search Console by the owner.
2. /gameroom-777-online/: make it the main "game room 777 online" page. Free to edit from 8 Jan.
3. /game-room-admin-panel/: 7.0 target, free now.
4. /buy-game-room-credits/: already 2 to 4.3 on "buy gameroom credits"; CTR work (Step 2). Free now.
5. /sweepstakes-laws-by-state/: rewrite as a unique hub table (status, official source, date checked). Free from 9 Jan.
6. State pages: rule 2B items below.

## Merge

None. No two pages share more than 40% of their text.

## Noindex

- /privacy/: noindex,follow and remove from sitemap.xml (90% shared with another site's privacy page).

## Return 410

None.

## Redirect

None new. The 15 December redirects of old blog posts (redirects.json) stay. Search Console's "Page with redirect" entries for /buy-game-room-credits/index.html and /game-room-admin-panel/index.html are correct redirects to the clean URLs.

## Missing pages to create (needs owner approval of the topic list)

- Game Room sign up ("gameroom sign up", 50 a month, difficulty 0): no page on this site covers how a player or agent signs up. Only if the owner approves, and written from what the site already publishes.

## Technical fixes (no approval needed; daily loop, respecting the 7-day rule)

1. sitemap.xml: 33 lastmod dates older than the page's last change. Set each to the real date.
2. Dashes (rule 3.6): 9 on 4 pages (list in audit.md).
3. Law pages 2B.1: add "checked on [date]" to each official source. /oklahoma-sweepstakes-laws/ links no official (.gov or legislature) source; Arkansas and Georgia link one each.
4. Law pages 2B.3: add an age and eligibility line to each state page.
5. Images: 1 without width and height, 1 not WebP, 4 below the fold without lazy loading. The 18 "missing alt" images are decorative icons and correctly use alt="".
6. AEO: Organization sameAs, About page Person schema. [[TODO: owner input: founder or team name, real profile URLs]].

## Competitor check (10 buyer keywords)

Saved Google results of 23 Dec (competitor sites are not reachable from this workspace):
- "gameroom 777", "gameroom 777 login", "game room online", "gameroom backend": the official gameroom777.com is 1st; bookings.gameroomad.com (an unrelated venue), Google Play and other game panels (agent.gamevault999.com, agentserver.noble777.com) follow.
- "game room distributor": arcade machine suppliers (mossdistributing.com, betson.com, gameroomsupplier.com). Google reads this as physical game room equipment, so the home page should lead with "Game Room 777" wording to match the online game intent.
- "game room credits": local venues and arcades. "gameroom api": developer sites. Neither has a sweepstakes competitor, which leaves room for a clear page.
[[TODO: owner input: network access or OpenSEO credits to measure competitor word counts, H2 topics, prices and FAQs]].

## Owner decisions needed

1. Approve the noindex of /privacy/ on all 4 sites.
2. Approve or drop the Game Room sign up page.
3. Rule 1 and outside links: see the Crown Codex plan.
4. Off-page (section 8): this site needs its first real links more than any content change. [[TODO: owner input: which forums, partner listings or social profiles exist for Game Room Distributors]].

## Owner decisions: approved 2 January 2027

The owner approved the recommendations above ("Approve recommendations").

- The Game Room sign up page is approved as a topic (one new page on a day when Steps 1 to 4 are done).
- Outside links (rule 1): keep links to the official game sites and to official sources (required by 2B.1); replace news sources with official ones over time, one page at a time under the 7-day rule.
- /privacy/: noindex,follow and removed from sitemap.xml.
- Still open, needs owner input (not covered by the approval): founder or team name for About and Person schema; real social or directory profile URLs for Organization sameAs; off-page profiles and listings.
