# Day 0 plan: vegassweepdistributor.com

Written 2 January 2027 under the owner brief (seo-ops/PROMPT.md). Evidence: audit.md, pages.csv, keywords.csv, log.md in this folder. Search Console window: 5 Dec 2026 to 1 Jan 2027 unless stated.

## Where the site stands

- Impressions (last 7 days, 26 Dec to 1 Jan): 131. Target: 1,000 a week.
- Pages with the most impressions (28 days): /blog/sweepstakes-redemption-explained/ 102 at 44.4; home 25 at 7.6; /virginia-sweepstakes-laws/ 18 at 13 ("virginia gambling laws" at 3, "gambling laws in virginia" at 6.7); /sweepstakes-laws-by-state/ 12 at 68.6; /vegas-sweeps-credits-and-points/ 10 at 11; /play-vegas-sweeps-online/ 7 at 6.3.
- Index status (URL Inspection, 2 Jan): 32 of 36 indexed. Not indexed: /buy-vegas-sweeps-credits/, /vegas-sweeps-sign-up/, /sitemap/ (unknown to Google), /blog/ (discovered).
- Crawl checks all pass: robots.txt, sitemap (36 of 36 pages), self canonicals, no noindex, static HTML, 0 broken links, 0 orphans.
- Lighthouse mobile: 93 to 97 on the home page and 5 money pages, SEO 100. The only performance issue on any of the 4 sites: the Teko Google Font blocks rendering on every Vegas page (about 1.6 s estimated saving).

## One intent, one page (7.0)

| Intent | Target page | Status |
|---|---|---|
| vegas sweeps distributor | / (home) | Home ranks 7.6 overall |
| become a vegas sweeps distributor, vegas sweeps agent | /become-vegas-sweeps-distributor/ | One page for both (no agent page; "vegas sweeps agent" has 20 searches a month) |
| vegas sweeps backend, vegas sweeps agent login | /vegas-sweeps-backend-panel/ | |
| vegas sweeps api | /vegas-sweeps-api/ | 61.1 |
| buy vegas sweeps credits | see OWNER DECISION 1 | Split over 7 pages: home 11.6, credits-and-points 14, how-to-become post 27, promo 27.3, official 27.5, pricing 33, faq 36 |
| vegas sweeps promo | /vegas-sweeps-promo-9-percent/ | 28.3 |
| vegas sweeps login | /vegas-sweeps-login/ | |
| vegas sweeps download, vegas sweeps apk | /vegas-sweeps-download/ | |
| [state] sweepstakes laws | one page per state (AL, KY, NC, SC, TN, VA) | Each state is on this site only |

## Keep and improve (priority order)

1. /sweepstakes-laws-by-state/ (brief 7.2): rebuild as a real hub with a table of this site's states (status, official source link, date checked) linking to each state page. This also fixes rule 2B.5: 67% of its text today is shared with the Game Room hub. Free to edit from 5 Jan.
2. /blog/sweepstakes-redemption-explained/ (102 impressions, 31 to 60): answer block with verified facts only, a table by payment method, a step list and FAQ schema. The page already links the ID verification post. Free from 8 Jan.
3. "buy vegas sweeps credits" consolidation after OWNER DECISION 1. The pages involved are free between now (buy page, promo, pricing) and 8 Jan (credits-and-points, faq, official).
4. /virginia-sweepstakes-laws/: rewritten on 2 Jan (title, cited slot machine section, FAQ). Next: 2B.1 and 2B.3 items below, then use it as the quality template for the other state pages. Free from 9 Jan.
5. /vegas-sweeps-promo-9-percent/ (28.3) and /become-vegas-sweeps-distributor/ (11): CTR and striking distance. Both free now.

## Merge

None. No two pages share more than 40% of their text.

## Noindex

- /privacy/: 71% of its text is shared with the Game Room privacy page (2B.5). Proposed: noindex,follow and remove from sitemap.xml. One page, inside the brief's limit.

## Return 410

None.

## Redirect

None.

## Missing pages to create (needs owner approval of the topic list)

Volumes from OpenSEO, US, measured 26 Dec 2026. Nothing urgent: every measured brand keyword already has a page (download 880, login 720, backend 720, apk 140, agent login 70). Non-brand candidates that no page on any of the 4 sites targets yet:
- none with enough volume and commercial intent today. Proposal: no new Vegas page until the redemption and hub work is done.

## Technical fixes (no approval needed; daily loop, respecting the 7-day rule)

1. Load the Teko font without blocking rendering (same font, same look; loaded with display=swap after first paint). Sitewide template change.
2. sitemap.xml: 33 lastmod dates older than the page's last change. Set each to the real date.
3. Dashes (rule 3.6): 4 on 1 page (list in audit.md).
4. Law pages 2B.1: add "checked on [date]" to each official source; Tennessee has only one official source link.
5. Law pages 2B.3: add an age and eligibility line to each state page.
6. FAQ schema: 1 question in JSON-LD is not in the visible text (audit.md). Fix so the schema matches the page.
7. Images: 1 below the fold without lazy loading. The 6 "missing alt" images are decorative icons and correctly use alt="".
8. AEO: Organization sameAs and About page Person schema. [[TODO: owner input: founder or team name, real profile URLs]].

## Competitor check (10 buyer keywords)

Saved Google results of 23 Dec (live pages of competitors are not reachable from this workspace; see the Crown Codex plan for the same note):
- The official game holds most brand queries: m.lasvegassweeps.com and agent.lasvegassweeps.com are 1 to 2 for distributor, backend, login, agent, download, api and buy credits.
- Other sellers: backend.vegas-roll.com, sweepvegas.com, internetcafe.games, eliteentertainment.games, sweepstakesdistributor.com, gammasweep.com.
- "buy vegas sweeps credits" top 5 includes unrelated stores (gamechampions.com, store.vegasinfinite.com): a clear buy page can win this intent.
[[TODO: owner input: allow the competitor hosts in the workspace network or add OpenSEO credits to measure their word counts, H2 topics, prices and FAQs]].

## Owner decisions needed

1. "buy vegas sweeps credits": the brief names /vegas-sweeps-credits-and-points/ as the target, but the site already has /buy-vegas-sweeps-credits/ with "Buy Vegas Sweeps Credits" in its URL, title and H1 (it has no impressions and Google does not know the URL yet). Rule 7.0 wants the keyword in the URL. Recommended: target /buy-vegas-sweeps-credits/, keep /vegas-sweeps-credits-and-points/ on "vegas sweeps credits and points" (what the balance means) and link it to the buy page with the exact anchor. Or keep the brief's choice and re-target the buy page to "how to load Vegas Sweeps credits". Which one?
2. Rule 1 and outside links: same question as on the other sites (official game links, official sources, news sources). See the Crown Codex plan.

## Owner decisions: approved 2 January 2027

The owner approved the recommendations above ("Approve recommendations").

- "buy vegas sweeps credits" belongs to /buy-vegas-sweeps-credits/. /vegas-sweeps-credits-and-points/ keeps "vegas sweeps credits and points" and links to the buy page with the exact anchor (free from 8 Jan).
- Outside links (rule 1): keep links to the official game sites and to official sources (required by 2B.1); replace news sources with official ones over time, one page at a time under the 7-day rule.
- /privacy/: noindex,follow and removed from sitemap.xml.
- Still open, needs owner input (not covered by the approval): founder or team name for About and Person schema; real social or directory profile URLs for Organization sameAs; off-page profiles and listings.
