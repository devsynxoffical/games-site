# Day 0 plan: crowncodexofficialdistributor.com

Written 2 January 2027 under the owner brief (seo-ops/PROMPT.md). Evidence: audit.md, pages.csv, keywords.csv, log.md in this folder. Search Console window: 5 Dec 2026 to 1 Jan 2027 unless stated.

## Where the site stands

- Impressions (last 7 days, 26 Dec to 1 Jan): 1,441. This is the only site above the 1,000 a week target.
- Best positions: "crown codex backend login" home 6.7 (136 impressions), "crown codex mobi" home 7.4 (139), "crowncodex backend login" home 3.3, "crown codex backend" home 9.8 and /crown-codex-backend/ 11.5, "crown codex distributor" home 10.1, "crown codex admin panel" home 10.4 and /crown-codex-admin-panel/ 21.3.
- Index status (URL Inspection, 2 Jan): 32 of 32 indexed.
- The site passes every crawl check: robots.txt, sitemap, self canonicals, no noindex, static HTML, 0 broken links, 0 orphans. Lighthouse mobile: home 97, money pages 100, SEO 100 on all six.
- Main problem: cannibalisation. Up to 15 URLs share one query, and the home page wins most brand queries because the dedicated pages are not clearly stronger (audit.md, Cannibalisation).
- Note on the brief's blog examples: the 14 old agent blog posts (first-load-test, empty-seat, shift-notes and others) were removed and 301 redirected to /crown-codex-distributor/ in December. They still appear in the 28-day data because Google has not dropped them yet. No re-targeting is possible or needed; the redirects pass their signals to the distributor page.

## One intent, one page (7.0)

| Intent | Target page | Status |
|---|---|---|
| crown codex distributor | / (home) | Recommended. Home already ranks 10.1 and its title was set to "Crown Codex Distributor" on 1 Jan. OWNER DECISION 1 |
| crown codex agent and distributor | /crown-codex-distributor/ | Best page today (13.1) |
| crown codex agent | /crown-codex-agent/ | Page exists (built 30 Dec) but ranks 70; home ranks 23.3. OWNER DECISION 1 |
| crown codex admin panel | /crown-codex-admin-panel/ | Home outranks it (10.4 vs 21.3) |
| crown codex backend | /crown-codex-backend/ | Home 9.8, backend page 11.5 |
| crown codex backend login, crown codex login | /crown-codex-login/ | Login page 5.6 is already best on "backend login" |
| crown codex api | /crown-codex-api-integration/ | 21.5, close to home 22.7 |
| buy crown codex credits, crown codex credits, crown codex promo | /buy-crown-codex-credits/ | Home 25.1 vs buy page 26.4 |
| crown codex mobi, crown codex official link | /crown-codex-official-links/ | Home wins today (7.4) |
| [state] sweepstakes laws | one page per state (AZ, CA, CO, MO, NJ, NY) | Each state is on this site only |

How each fix is done (brief 7.0): the target page gets the keyword in its title, H1, first sentence and URL; each page that currently ranks for it gets a different angle and one link to the target with the exact keyword as anchor. Blog posts never target money keywords.

## Keep and improve (priority order)

1. /crown-codex-admin-panel/: make it the clear winner for "crown codex admin panel" (what it is, features, screenshots with checked alt text, how to log in, how to add sub-agents, FAQ). Free to edit from 8 Jan (7-day rule).
2. /crown-codex-backend/: remove admin panel as a main topic, keep backend features and backend login; link to the admin panel page with the exact anchor. Free from 8 Jan.
3. /crown-codex-api-integration/: remove admin panel as a main topic; striking distance on "crown codex api" (21.5). Free to edit now.
4. /buy-crown-codex-credits/: striking distance on "crown codex credits" (26.4) and "crown codex promo" (45). Free from 8 Jan.
5. /crown-codex-official-links/: take "crown codex mobi" and "crown codex official link" from the home page. Free to edit now.
6. /crown-codex-agent/: after OWNER DECISION 1, strengthen and link from home with the anchor "Crown Codex agent". Free from 6 Jan.
7. Home: after the 7-day lock (8 Jan), move admin panel, backend, credits and API wording out of the title area so the home page stops competing; keep the links to each target page.
8. State pages: add the rule 2B items (see Technical fixes) starting with Colorado (brief 7.1).

## Merge

None. No two pages share more than 40% of their text (the highest sibling overlap is contact to about, 27%).

## Noindex

- /privacy/: 91% of its text is shared with the Cash Frenzy privacy page (2B.5). Proposed: noindex,follow and remove from sitemap.xml. One page, inside the brief's limit of 5.
- /blog/: ranks 35 to 60 for money queries (brief 7.1). Two options: noindex,follow, or a real intro with links to the money pages. Recommended: a real intro (keeps a crawlable hub for the guides). OWNER DECISION 2. Free from 8 Jan.

## Return 410

None. Every page has a purpose and links in; no junk URLs found.

## Redirect

None new. The 14 December redirects (redirects.json) stay.

## Missing pages to create (needs owner approval of the topic list)

OpenSEO has no measured volume for any "crown codex" keyword (too new for the data provider), so demand evidence comes only from Search Console. Candidates:
- None urgent. Every brand intent in Search Console already has a target page. New pages would add more cannibalisation risk than value right now.

## Technical fixes (no approval needed; daily loop, respecting the 7-day rule)

1. sitemap.xml: 30 lastmod dates are older than the page's last change. Set each to the real last-modified date.
2. Dashes (rule 3.6): 7 em or en dashes on 6 pages (list in audit.md). Replace with commas, colons or "to".
3. Law pages, rule 2B.1: add a "checked on [date]" note to each official source. Arizona, Colorado and Missouri link only one official (.gov or legislature) source each; add the statute or agency page.
4. Law pages, rule 2B.3: no page states age or eligibility. Add a short line (the minimum age the state law sets where the source says so, and "not available where banned").
5. /sweepstakes-laws-by-state/: 62% of its text is shared with the Cash Frenzy hub (2B.5). Rewrite as a unique hub table for this site's states: status, official source link, date checked.
6. Images: 1 without width and height, 1 not WebP, 4 below the fold without lazy loading. The 15 "missing alt" images are decorative (contact icons, lightbox placeholder) and correctly use alt="".
7. AEO (Step 6): Organization schema has no sameAs to real profiles; About has no Person schema. [[TODO: owner input: founder or team name for the About page, and the real social or directory profile URLs]].

## Competitor check (10 buyer keywords)

Live competitor pages are not reachable from this workspace (network blocked) and paid SERP credits are almost gone (17 OpenSEO credits, 0 Semrush units). The saved Google results of 23 Dec show who holds the top 5:
- Official game sites hold 1 to 2 on most brand queries: crowncodex.mobi and its agent panel zadkp.crowncodex.mobi (distributor, backend login, admin panel, agent).
- Other distributors: internetcafe.games (1st for "crown codex backend" and "crown codex agent"), eliteentertainment.games (distributor, backend).
- Unrelated "Codex" results (OpenAI Codex, codex.io, esoui.com) fill "crown codex api", "crown codex credits", "crown codex admin panel". Google is unsure of intent, which is why a clear, single target page can win these.
Gap: the word counts, H2 topics, prices and FAQ use of those pages could not be measured. [[TODO: owner input: allow internetcafe.games and eliteentertainment.games in this workspace's network, or add OpenSEO credits, to finish 4.5]].

## Owner decisions needed

1. Does "crown codex agent" belong to /crown-codex-agent/ (recommended, the page exists) or to /crown-codex-distributor/? Home keeps "crown codex distributor" (recommended).
2. /blog/: real intro with money links (recommended) or noindex,follow?
3. Rule 1 says never link to or mention sites outside the 4 sites and the Gamebridge hub. The site links to the official game site (crowncodex.mobi, agent panel), to official sources (required by 2B.1), and to news sources in each law page's Sources list (sbcamericas.com, covers.com and about 40 others). Proposed: keep the official game links and official sources, and replace news sources with official ones over time. Please confirm.

## Owner decisions: approved 2 January 2027

The owner approved the recommendations above ("Approve recommendations").

- "crown codex agent" belongs to /crown-codex-agent/; the home page keeps "crown codex distributor"; /crown-codex-distributor/ keeps "crown codex agent and distributor".
- /blog/: stays indexable and gets a real intro with links to the money pages (free to edit from 8 Jan).
- Outside links (rule 1): keep links to the official game sites and to official sources (required by 2B.1); replace news sources with official ones over time, one page at a time under the 7-day rule.
- /privacy/: noindex,follow and removed from sitemap.xml.
- Still open, needs owner input (not covered by the approval): founder or team name for About and Person schema; real social or directory profile URLs for Organization sameAs; off-page profiles and listings.
