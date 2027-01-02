# Day 0 plan: cashfrenzy777distributor.com

Written 2 January 2027 under the owner brief (seo-ops/PROMPT.md). Evidence: audit.md, pages.csv, keywords.csv, log.md in this folder. Search Console window: 5 Dec 2026 to 1 Jan 2027 unless stated.

## Where the site stands

- Impressions: 1 in the last 7 days, 3 in the last 28 days (all on the home page, "cash frenzy 777" at 77 and "cash frenzy777" at 54). Treated as not indexed (brief 7.4).
- Index status (URL Inspection, 2 Jan): 8 of 32 pages indexed. 16 are "Discovered, currently not indexed" and 8 are "URL is unknown to Google" (list in audit.md).

## Indexing checks (brief 7.4, same as 7.3 step 1)

All pass, as on Game Room: robots.txt allows all crawlers and names the sitemap; sitemap.xml lists all 32 pages, all 200 and indexable; self canonicals everywhere; no noindex; static HTML with server-rendered links; 0 broken links; 0 orphans; Lighthouse mobile 97 to 100, SEO 100. The pages Google has not indexed are "Discovered" or "unknown": a crawl priority problem for a new domain with no outside links, not a blocker in the code.

## Uniqueness against the other 3 sites (brief 7.4, same as 7.3 step 2)

- /privacy/: 93% shared with the Crown Codex privacy page.
- /sweepstakes-laws-by-state/: 62% shared with the Crown Codex hub.
- Everything else 28% or less (contact 28%, about 26%, pricing 25%, sitemap 25%). Full table in audit.md.

## Priority pages (brief 7.4)

All 10 are in sitemap.xml and linked from the home page, the blog index or the state hub:
/cash-frenzy-official-links/, /cash-frenzy-login/, /cash-frenzy-apk-download/, /cash-frenzy-games/, /blog/how-to-play-roulette/, /faq/, /pricing/, /florida-sweepstakes-laws/, /pennsylvania-sweepstakes-laws/, /michigan-sweepstakes-laws/.
The owner should request indexing for these in Search Console (list in daily/2027-01-02.md).

## One intent, one page (7.0)

| Intent | Target page |
|---|---|
| cash frenzy distributor | / (home) |
| cash frenzy agent, agent and distributor | /cash-frenzy-distributor/ |
| cash frenzy admin panel | /cash-frenzy-admin-panel/ |
| cash frenzy backend | /cash-frenzy-backend/ |
| cash frenzy api | /cash-frenzy-api-integration/ |
| buy cash frenzy credits | /buy-cash-frenzy-credits/ |
| cash frenzy login (720), cash frenzy 777 login (320) | /cash-frenzy-login/ |
| cash frenzy apk (1,900), cash frenzy download (590) | /cash-frenzy-apk-download/ |
| cash frenzy 777 official link | /cash-frenzy-official-links/ |
| cash frenzy games | /cash-frenzy-games/ |
| [state] sweepstakes laws | one page per state (FL, IL, IN, MI, OH, PA) |

Volumes: OpenSEO, US, measured 26 Dec 2026. Not targeted by standing rule: "cash frenzy free coins" and "cash frenzy casino" (a different social casino app).

## Keep and improve (priority order)

1. Hubs in the main navigation (brief 7.4): the state law hub (/sweepstakes-laws-by-state/) exists but is not in the menu; the game guides live on /blog/. Add a "State laws" menu item and label the blog item so it reads as the game guide hub. Sitewide template change (menu), so no 7-day lock.
2. /sweepstakes-laws-by-state/: rewrite as a unique hub table (status, official source, date checked). It links no official source today. Free from 5 Jan.
3. /cash-frenzy-apk-download/ and /cash-frenzy-login/: highest-volume brand intents. Apk page free now; login free from 8 Jan.
4. /cash-frenzy-official-links/: free from 6 Jan.
5. State pages: rule 2B items below; Florida is free now.

## Merge

None. No two pages share more than 40% of their text.

## Noindex

- /privacy/: noindex,follow and remove from sitemap.xml (93% shared with another site's privacy page).

## Return 410

None.

## Redirect

None.

## Missing pages to create (needs owner approval of the topic list)

- None proposed yet. "is cash frenzy legit" (70 a month) is the only unserved query with volume, and it mostly refers to the Cash Frenzy Casino social app, which the standing rules exclude.

## Technical fixes (no approval needed; daily loop, respecting the 7-day rule)

1. Dashes (rule 3.6): 31 on 12 pages plus 4 in JSON-LD, the most of the 4 sites (list in audit.md).
2. sitemap.xml: 31 lastmod dates older than the page's last change.
3. Law pages 2B.1: add "checked on [date]" to each official source; Florida, Indiana and Michigan link one official source each, the hub none.
4. Law pages 2B.3: add an age and eligibility line to each state page.
5. Images: 1 without width and height, 1 not WebP, 4 below the fold without lazy loading. The 15 "missing alt" images are decorative and correctly use alt="".
6. AEO: Organization sameAs, About page Person schema. [[TODO: owner input: founder or team name, real profile URLs]].

## Competitor check (10 buyer keywords)

Saved Google results of 23 Dec (competitor sites are not reachable from this workspace):
- The official cashfrenzy777.com and its agent server (agentserver.cashfrenzy777.com) hold 1 to 2 for backend, agent, login, apk, api.
- Another distributor, cashfrenzyofficialdistributor.com, is 1st for "cash frenzy distributor" and 5th for backend and api. whalesweepstakes.com, internetcafe.games and eliteentertainment.games also rank.
- App stores and the Cash Frenzy Casino app (Google Play, App Store, bolegames.helpshift.com) fill "cash frenzy apk", "login" and "credits".
[[TODO: owner input: network access or OpenSEO credits to measure competitor word counts, H2 topics, prices and FAQs]].

## Owner decisions needed

1. Approve the noindex of /privacy/.
2. Rule 1 and outside links: see the Crown Codex plan.
3. Off-page (section 8): like Game Room, this site needs its first real links. [[TODO: owner input: available profiles and listings]].

## Owner decisions: approved 2 January 2027

The owner approved the recommendations above ("Approve recommendations").

- Menu: add a "State laws" item and show the blog as the game guide hub (brief 7.4).
- Outside links (rule 1): keep links to the official game sites and to official sources (required by 2B.1); replace news sources with official ones over time, one page at a time under the 7-day rule.
- /privacy/: noindex,follow and removed from sitemap.xml.
- Still open, needs owner input (not covered by the approval): founder or team name for About and Person schema; real social or directory profile URLs for Organization sameAs; off-page profiles and listings.
