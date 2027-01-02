# Day 0 technical audit: gameroom777distributor.com

Run 2 January 2027 from the repository files (the live site is not reachable from this workspace; the files are what Railway serves). Google index status from the URL Inspection API on 2 January 2027. Search Console data: 5 Dec 2026 to 1 Jan 2027 (28 days) and 3 Oct 2026 to 1 Jan 2027 (90 days), in data/ (not committed).

## Summary

| Check | Result |
|---|---|
| Pages (index.html files) | 34 |
| In sitemap.xml | 34 |
| Indexed by Google | 25 of 34 |
| robots.txt: sitemap referenced | yes |
| robots.txt: AI crawlers allowed | GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended (all) |
| Indexable pages missing from sitemap | 0  |
| Sitemap URLs that are missing or noindex | 0  |
| Sitemap lastmod older than the last commit of the page | 33 |
| Canonical not self-referencing | 0 |
| Pages with noindex | 0 |
| Titles over 60 characters | 0 |
| Descriptions over 160 characters | 0 |
| Descriptions under 110 characters | 0 |
| Duplicate titles | 0 |
| Pages without exactly one H1 | 0 |
| Pages with skipped heading levels | 0 |
| Broken internal links | 0 |
| Links with tracking parameters | 0 |
| Orphan pages (0 links in) | 0 |
| Money pages with fewer than 5 links in from main content | 0 |
| Generic anchors in main content ("read more", "learn more", ...) | 0 |
| Invalid JSON-LD blocks | 0 |
| FAQ schema questions not found in visible text | 0 |
| Em or en dashes in visible text, title or description | 9 on 4 pages |
| Em or en dashes in JSON-LD | 0 |
| Images without width and height | 1 of 206 |
| Images without alt text | 18 |
| Images not WebP, AVIF or SVG | 1 |
| Images below the first in main content without loading="lazy" | 4 |
| Pages under 600 unique words | 25 of 34 |
| Pages sharing over 40% of text with a sibling of the same type | 0 |
| Pages sharing over 30% of text with a page on another of the 4 sites | 2 |
| Pages with a visible "Updated" date | 30 of 34 |
| Pages with a "Short answer" block | 28 of 34 |
| llms.txt | present; money pages not listed: none |
| Phone numbers shown (pages) | {'+1 (956) 375-1210': 34} |
| Emails shown (pages) | {'info@gamebridgedistributor.com': 34} |

## Rendering

Every page is a static HTML file. Main content, navigation and footer links are in the server HTML; nothing depends on JavaScript to render. This rules out "URL is unknown to Google" being caused by client-side rendering.

## Titles, descriptions and H1 against the main keyword

| URL | Main keyword | Title (chars) | Keyword in title | Desc chars | Keyword in H1 |
|---|---|---|---|---|---|
| / | game room distributor | Gameroom777 Distributor | Game Room 777 Agents & Credits (56) | yes | 154 | yes |
| /about/ | about game room distributors | About Game Room Distributors | Run by Gamebridge API (52) | yes | 156 | yes |
| /arkansas-sweepstakes-laws/ | arkansas sweepstakes laws | Arkansas Sweepstakes Laws: AG Lawsuit and Exits (2026) (54) | yes | 151 | yes |
| /blog/ | game room blog | Game Room Blog | Bingo, Blackjack, Keno, Skill Games, Taxes (59) | yes | 153 | yes |
| /blog/blackjack-double-down-split/ | when to double down and split in blackjack | When to Double Down and Split in Blackjack: Simple Rules (56) | yes | 153 | yes |
| /blog/blackjack-insurance/ | blackjack insurance explained | Blackjack Insurance Explained: Should You Take It? (50) | yes | 150 | yes |
| /blog/how-to-play-bingo/ | how to play bingo | How to Play Bingo: 75-Ball and 90-Ball Rules Explained (54) | yes | 148 | yes |
| /blog/how-to-play-blackjack/ | how to play blackjack | How to Play Blackjack: Rules and Basic Strategy Chart (53) | yes | 140 | yes |
| /blog/keno-vs-bingo/ | keno vs bingo | Keno vs Bingo: What Is the Difference? Rules and Odds (53) | yes | 144 | yes |
| /blog/skill-games-2026/ | skill games explained | Skill Games Explained: Pennsylvania and Virginia (2026) (55) | yes | 150 | yes |
| /blog/sweepstakes-winnings-taxes/ | do you pay taxes on sweepstakes winnings? guide | Do You Pay Taxes on Sweepstakes Winnings? 2026 Guide (52) | yes | 152 | no |
| /buy-game-room-credits/ | buy game room credits | Buy Game Room Credits | 6% Rate, 5,000-Point Minimum (52) | yes | 147 | yes |
| /contact/ | contact game room distributors | Contact Game Room Distributors | WhatsApp & Email (49) | yes | 145 | yes |
| /faq/ | game room faq | Game Room FAQ | Distributor, Backend, Credits & API (51) | yes | 142 | yes |
| /fish-table-games-online/ | fish table games online | Online Fish Table Games: How to Play Fish Tables (2026) (55) | yes | 148 | yes |
| /game-room-admin-panel/ | game room admin panel | Game Room Admin Panel | Sub-Agents, Permissions and Logs (56) | yes | 155 | yes |
| /game-room-api-integration/ | game room api | Game Room API and Backend Access for Agents (43) | yes | 139 | yes |
| /game-room-backend/ | game room backend | Gameroom Backend Login | Game Room 777 Agent Panel (50) | yes | 154 | yes |
| /game-room-distributor/ | game room agent | Game Room Agent and Distributor | Prepaid Distributor Seat (58) | yes | 143 | yes |
| /game-room-games/ | game room 777 games | Game Room Games: Fish Tables, Slots, Keno and Bingo (51) | no | 150 | yes |
| /gameroom-777-download/ | game room 777 download | Gameroom APK & Game Room 777 Download | Safe Install Guide (58) | yes | 154 | yes |
| /gameroom-777-login/ | game room 777 login | Gameroom Login | Game Room 777 Player and Agent Login Help (58) | yes | 150 | yes |
| /gameroom-777-online/ | game room 777 online | Gameroom Online | Play Game Room 777 Online on Phone or PC (58) | yes | 149 | yes |
| /georgia-sweepstakes-laws/ | georgia sweepstakes laws | Georgia Sweepstakes Laws: COAM Rules and Online Sweeps (54) | yes | 153 | yes |
| /industries/ | who we work with | Who We Work With | Game Room Agents, Stores & Distributors (58) | yes | 150 | yes |
| /louisiana-sweepstakes-laws/ | louisiana sweepstakes casino ban | Louisiana Sweepstakes Casino Ban: Act 182 Explained (51) | yes | 150 | no |
| /new-mexico-sweepstakes-laws/ | new mexico sweepstakes laws | New Mexico Sweepstakes Laws: What the Regulator Says (52) | yes | 155 | yes |
| /oklahoma-sweepstakes-laws/ | oklahoma sweepstakes ban | Oklahoma Sweepstakes Ban: SB 1589 Explained (2026) (50) | yes | 148 | yes |
| /pricing/ | game room credits price | Game Room Distributor Rate | 6% with 5,000-Point Minimum (56) | no | 147 | no |
| /privacy/ | privacy and cookies | Privacy and Cookies | Game Room Distributors (44) | yes | 152 | yes |
| /services/ | game room services | Game Room Services: Distributor, Backend, Credits & API (55) | yes | 157 | yes |
| /sitemap/ | site map | Site Map | Game Room Distributors (33) | yes | 135 | yes |
| /sweepstakes-laws-by-state/ | sweepstakes game laws by state | Sweepstakes Game Laws by State: Texas, Oklahoma & More (54) | yes | 153 | no |
| /texas-sweepstakes-laws/ | are game rooms legal in texas? eight-liner laws | Are Game Rooms Legal in Texas? Eight-Liner Laws (2026) (54) | yes | 151 | no |

## Structured data by page

| URL | Types |
|---|---|
| / | Answer, ContactPoint, FAQPage, Organization, Question, WebPage, WebSite |
| /about/ | AboutPage, BreadcrumbList, ContactPoint, ListItem, Organization |
| /arkansas-sweepstakes-laws/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage |
| /blog/ | Blog, BlogPosting, BreadcrumbList, ContactPoint, ListItem, Organization |
| /blog/blackjack-double-down-split/ | Answer, BlogPosting, BreadcrumbList, ContactPoint, FAQPage, ImageObject, ListItem, Organization, Question, Thing |
| /blog/blackjack-insurance/ | Answer, BlogPosting, BreadcrumbList, ContactPoint, FAQPage, ImageObject, ListItem, Organization, Question, Thing |
| /blog/how-to-play-bingo/ | Answer, BlogPosting, BreadcrumbList, ContactPoint, FAQPage, ImageObject, ListItem, Organization, Question, Thing |
| /blog/how-to-play-blackjack/ | Answer, BlogPosting, BreadcrumbList, ContactPoint, FAQPage, ImageObject, ListItem, Organization, Question, Thing |
| /blog/keno-vs-bingo/ | Answer, BlogPosting, BreadcrumbList, ContactPoint, FAQPage, ImageObject, ListItem, Organization, Question, Thing |
| /blog/skill-games-2026/ | Answer, BlogPosting, BreadcrumbList, ContactPoint, FAQPage, ImageObject, ListItem, Organization, Place, Question, Thing |
| /blog/sweepstakes-winnings-taxes/ | Answer, BlogPosting, BreadcrumbList, ContactPoint, FAQPage, ImageObject, ListItem, Organization, Question, Thing |
| /buy-game-room-credits/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage, WebSite |
| /contact/ | BreadcrumbList, ContactPage, ContactPoint, ListItem, Organization |
| /faq/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage, WebSite |
| /fish-table-games-online/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage |
| /game-room-admin-panel/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage, WebSite |
| /game-room-api-integration/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage, WebSite |
| /game-room-backend/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage, WebSite |
| /game-room-distributor/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage, WebSite |
| /game-room-games/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage |
| /gameroom-777-download/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage |
| /gameroom-777-login/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage |
| /gameroom-777-online/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage |
| /georgia-sweepstakes-laws/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage |
| /industries/ | AboutPage, BreadcrumbList, ContactPoint, ListItem, Organization |
| /louisiana-sweepstakes-laws/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage |
| /new-mexico-sweepstakes-laws/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage |
| /oklahoma-sweepstakes-laws/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage |
| /pricing/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage |
| /privacy/ | BreadcrumbList, ContactPoint, ListItem, Organization, WebPage |
| /services/ | AboutPage, BreadcrumbList, ContactPoint, ListItem, Organization |
| /sitemap/ | BreadcrumbList, ContactPoint, ListItem, Organization, WebPage |
| /sweepstakes-laws-by-state/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage |
| /texas-sweepstakes-laws/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage |

## Internal links

| URL | Links in (any) | Links in (main content) | Links out | Generic anchors |
|---|---|---|---|---|
| /sitemap/ | 33 | 0 | 33 |  |
| /privacy/ | 33 | 1 | 19 |  |
| /about/ | 33 | 2 | 19 |  |
| /industries/ | 33 | 2 | 19 |  |
| /services/ | 33 | 2 | 19 |  |
| /arkansas-sweepstakes-laws/ | 4 | 4 | 24 |  |
| /blog/blackjack-double-down-split/ | 4 | 4 | 23 |  |
| /georgia-sweepstakes-laws/ | 4 | 4 | 21 |  |
| /louisiana-sweepstakes-laws/ | 4 | 4 | 23 |  |
| /new-mexico-sweepstakes-laws/ | 4 | 4 | 23 |  |
| /faq/ | 33 | 5 | 19 |  |
| /fish-table-games-online/ | 6 | 6 | 21 |  |
| /oklahoma-sweepstakes-laws/ | 6 | 6 | 22 |  |
| /blog/skill-games-2026/ | 7 | 7 | 25 |  |
| /blog/sweepstakes-winnings-taxes/ | 8 | 8 | 25 |  |
| /game-room-games/ | 32 | 8 | 24 |  |
| /blog/ | 33 | 9 | 26 |  |
| /texas-sweepstakes-laws/ | 9 | 9 | 21 |  |
| /blog/blackjack-insurance/ | 10 | 10 | 26 |  |
| /blog/how-to-play-bingo/ | 10 | 10 | 25 |  |
| /blog/how-to-play-blackjack/ | 10 | 10 | 26 |  |
| /contact/ | 33 | 10 | 19 |  |
| /game-room-api-integration/ (money) | 33 | 10 | 19 |  |
| /gameroom-777-download/ | 33 | 10 | 19 |  |
| /pricing/ (money) | 33 | 10 | 19 |  |
| /blog/keno-vs-bingo/ | 11 | 11 | 25 |  |
| /gameroom-777-online/ | 33 | 11 | 24 |  |
| /buy-game-room-credits/ (money) | 33 | 12 | 19 |  |
| /gameroom-777-login/ | 33 | 12 | 19 |  |
| /sweepstakes-laws-by-state/ | 33 | 12 | 26 |  |
| /game-room-admin-panel/ (money) | 33 | 13 | 18 |  |
| /game-room-backend/ (money) | 33 | 17 | 19 |  |
| /game-room-distributor/ (money) | 33 | 22 | 19 |  |
| / (money) | 33 | 33 | 42 |  |

## Duplicate and thin content

Body text = the <main> element. Shared text = share of 5-word phrases (brand names normalised, so a copied page with the game name swapped still counts) also found on another page. Unique words = words not inside any phrase shared with another page of the 4 sites.

| URL | Words | Unique words | Shared with sibling | Sibling | Shared with other sites | Closest other-site page |
|---|---|---|---|---|---|---|
| /privacy/ | 346 | 0 | 0% |  | 90% | crowncodex/privacy/ |
| /sweepstakes-laws-by-state/ | 619 | 66 | 0% |  | 63% | crowncodex/sweepstakes-laws-by-state/ |
| /pricing/ | 545 | 28 | 24% | /gameroom-777-login/ | 29% | cashfrenzy/pricing/ |
| /services/ | 484 | 76 | 0% |  | 22% | crowncodex/services/ |
| /sitemap/ | 248 | 51 | 0% | /about/ | 21% | cashfrenzy/sitemap/ |
| /about/ | 496 | 78 | 12% | /faq/ | 20% | cashfrenzy/about/ |
| /contact/ | 266 | 28 | 21% | /about/ | 18% | cashfrenzy/contact/ |
| /fish-table-games-online/ | 784 | 374 | 8% | /game-room-games/ | 18% | vegassweep/blog/what-are-fish-games/ |
| /industries/ | 496 | 142 | 0% |  | 16% | crowncodex/industries/ |
| /faq/ | 955 | 15 | 6% | /about/ | 13% | crowncodex/faq/ |
| /oklahoma-sweepstakes-laws/ | 712 | 449 | 16% | /louisiana-sweepstakes-laws/ | 13% | crowncodex/california-sweepstakes-laws/ |
| /new-mexico-sweepstakes-laws/ | 764 | 532 | 16% | /louisiana-sweepstakes-laws/ | 11% | crowncodex/new-jersey-sweepstakes-laws/ |
| /arkansas-sweepstakes-laws/ | 791 | 553 | 15% | /new-mexico-sweepstakes-laws/ | 10% | crowncodex/colorado-sweepstakes-laws/ |
| /louisiana-sweepstakes-laws/ | 818 | 551 | 15% | /new-mexico-sweepstakes-laws/ | 10% | crowncodex/new-jersey-sweepstakes-laws/ |
| /georgia-sweepstakes-laws/ | 897 | 660 | 15% | /texas-sweepstakes-laws/ | 9% | cashfrenzy/ohio-sweepstakes-laws/ |
| /texas-sweepstakes-laws/ | 1057 | 740 | 12% | /georgia-sweepstakes-laws/ | 8% | cashfrenzy/florida-sweepstakes-laws/ |
| /game-room-distributor/ | 958 | 388 | 13% | /game-room-admin-panel/ | 8% | cashfrenzy/cash-frenzy-distributor/ |
| /gameroom-777-download/ | 1200 | 513 | 16% | /gameroom-777-online/ | 7% | crowncodex/blog/add-website-to-home-screen/ |
| /blog/ | 357 | 199 | 0% |  | 6% | cashfrenzy/blog/ |
| /blog/keno-vs-bingo/ | 906 | 565 | 17% | /blog/how-to-play-bingo/ | 5% | cashfrenzy/blog/how-to-play-keno/ |
| /blog/skill-games-2026/ | 1120 | 764 | 10% | /blog/how-to-play-bingo/ | 5% | cashfrenzy/pennsylvania-sweepstakes-laws/ |
| /blog/blackjack-double-down-split/ | 866 | 623 | 10% | /blog/blackjack-insurance/ | 5% | cashfrenzy/blog/how-to-play-roulette/ |
| /buy-game-room-credits/ | 624 | 272 | 20% | /game-room-api-integration/ | 4% | cashfrenzy/buy-cash-frenzy-credits/ |
| /game-room-api-integration/ | 846 | 403 | 15% | /game-room-admin-panel/ | 3% | cashfrenzy/cash-frenzy-api-integration/ |
| /gameroom-777-login/ | 965 | 218 | 14% | /game-room-backend/ | 3% | cashfrenzy/cash-frenzy-login/ |
| /blog/how-to-play-bingo/ | 1022 | 702 | 15% | /blog/keno-vs-bingo/ | 3% | cashfrenzy/blog/how-to-play-keno/ |
| /game-room-games/ | 759 | 265 | 24% | /gameroom-777-online/ | 3% | crowncodex/crown-codex-login/ |
| /blog/how-to-play-blackjack/ | 1018 | 718 | 13% | /blog/blackjack-insurance/ | 3% | crowncodex/blog/progressive-jackpots/ |
| /gameroom-777-online/ | 835 | 218 | 23% | /gameroom-777-download/ | 3% | crowncodex/ |
| / | 1908 | 831 | 0% |  | 3% | cashfrenzy/ |
| /blog/sweepstakes-winnings-taxes/ | 886 | 665 | 11% | /blog/how-to-play-bingo/ | 2% | cashfrenzy/blog/how-to-play-keno/ |
| /game-room-backend/ | 1006 | 542 | 13% | /gameroom-777-login/ | 2% | crowncodex/crown-codex-backend/ |
| /game-room-admin-panel/ | 902 | 474 | 14% | /game-room-api-integration/ | 2% | crowncodex/crown-codex-backend/ |
| /blog/blackjack-insurance/ | 1303 | 1057 | 10% | /blog/how-to-play-blackjack/ | 2% | crowncodex/blog/how-crash-games-work/ |

## Cannibalisation (queries with 2 or more pages, last 28 days)

None in the last 28 days.

## External links (domains linked from the site)

wa.me (34 pages), t.me (34 pages), m.me (34 pages), facebook.com (34 pages), gamebridgedistributor.com (32 pages), covers.com (4 pages), law.justia.com (4 pages), deadspin.com (3 pages), lasvegasadvisor.com (3 pages), pokernews.com (3 pages), sbcamericas.com (3 pages), sweepsy.com (2 pages), ghacks.net (2 pages), casino.org (2 pages), gambling.com (2 pages), casinobeats.com (2 pages), en.wikipedia.org (2 pages), pokerlistings.com (2 pages), thedailytexan.com (2 pages), tcss.legis.texas.gov (2 pages), statutes.capitol.texas.gov (2 pages), pokerfuse.com (1 pages), dfa.arkansas.gov (1 pages), ky3.com (1 pages), livescore.com (1 pages), fanduel.com (1 pages), squawka.com (1 pages), adventuregamers.com (1 pages), spotlightpa.org (1 pages), penncapital-star.com (1 pages), inquirer.com (1 pages), pennlive.com (1 pages), nbcphiladelphia.com (1 pages), rg.org (1 pages), readwrite.com (1 pages), governor.virginia.gov (1 pages), irs.gov (1 pages), bakerlaw.com (1 pages), jdsupra.com (1 pages), taxfoundation.org (1 pages), kiplinger.com (1 pages), next.io (1 pages), bonus.com (1 pages), strafe.com (1 pages), track360.io (1 pages), android-developers.googleblog.com (1 pages), malwarebytes.com (1 pages), support.apple.com (1 pages), androidauthority.com (1 pages), gbi.georgia.gov (1 pages), law.counselstack.com (1 pages), assets.noviams.com (1 pages), readingroom.law.gsu.edu (1 pages), leagle.com (1 pages), gamblinginsider.com (1 pages), loeb.com (1 pages), lgcb.dps.louisiana.gov (1 pages), legiscan.com (1 pages), bettorsinsider.com (1 pages), legis.la.gov (1 pages), gcb.nm.gov (1 pages), srca.nm.gov (1 pages), sourcenm.com (1 pages), wsn.com (1 pages), caselaw.findlaw.com (1 pages), sos.state.tx.us (1 pages), harriscountyso.org (1 pages), click2houston.com (1 pages), sccgmanagement.com (1 pages), guides.sll.texas.gov (1 pages)

## Google index status (URL Inspection, 2 January 2027)

| URL | Status |
|---|---|
| https://gameroom777distributor.com/about/ | URL is unknown to Google |
| https://gameroom777distributor.com/fish-table-games-online/ | Discovered - currently not indexed |
| https://gameroom777distributor.com/gameroom-777-download/ | Discovered - currently not indexed |
| https://gameroom777distributor.com/gameroom-777-online/ | URL is unknown to Google |
| https://gameroom777distributor.com/industries/ | Discovered - currently not indexed |
| https://gameroom777distributor.com/privacy/ | Discovered - currently not indexed |
| https://gameroom777distributor.com/services/ | Discovered - currently not indexed |
| https://gameroom777distributor.com/sitemap/ | Discovered - currently not indexed |
| https://gameroom777distributor.com/blog/how-to-play-bingo/ | Discovered - currently not indexed |

## Sitemap lastmod older than the page's last change

/, /buy-game-room-credits/, /game-room-admin-panel/, /game-room-backend/, /game-room-distributor/, /game-room-api-integration/, /faq/, /about/, /contact/, /pricing/, /gameroom-777-login/, /blog/, /blog/skill-games-2026/, /blog/sweepstakes-winnings-taxes/, /blog/how-to-play-bingo/, /blog/how-to-play-blackjack/, /blog/keno-vs-bingo/, /blog/blackjack-insurance/, /privacy/, /gameroom-777-online/, /gameroom-777-download/, /sweepstakes-laws-by-state/, /texas-sweepstakes-laws/, /oklahoma-sweepstakes-laws/, /game-room-games/, /georgia-sweepstakes-laws/, /louisiana-sweepstakes-laws/, /fish-table-games-online/, /arkansas-sweepstakes-laws/, /new-mexico-sweepstakes-laws/, /blog/blackjack-double-down-split/, /services/, /industries/

## Pages with em or en dashes (rule 3.6)

/ (1), /blog/how-to-play-bingo/ (5), /blog/skill-games-2026/ (2), /buy-game-room-credits/ (1)
