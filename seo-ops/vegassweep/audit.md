# Day 0 technical audit: vegassweepdistributor.com

Run 2 January 2027 from the repository files (the live site is not reachable from this workspace; the files are what Railway serves). Google index status from the URL Inspection API on 2 January 2027. Search Console data: 5 Dec 2026 to 1 Jan 2027 (28 days) and 3 Oct 2026 to 1 Jan 2027 (90 days), in data/ (not committed).

## Summary

| Check | Result |
|---|---|
| Pages (index.html files) | 36 |
| In sitemap.xml | 36 |
| Indexed by Google | 32 of 36 |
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
| FAQ schema questions not found in visible text | 1 |
| Em or en dashes in visible text, title or description | 4 on 1 pages |
| Em or en dashes in JSON-LD | 0 |
| Images without width and height | 0 of 156 |
| Images without alt text | 6 |
| Images not WebP, AVIF or SVG | 0 |
| Images below the first in main content without loading="lazy" | 1 |
| Pages under 600 unique words | 30 of 36 |
| Pages sharing over 40% of text with a sibling of the same type | 0 |
| Pages sharing over 30% of text with a page on another of the 4 sites | 2 |
| Pages with a visible "Updated" date | 32 of 36 |
| Pages with a "Short answer" block | 30 of 36 |
| llms.txt | present; money pages not listed: none |
| Phone numbers shown (pages) | {'+1 (956) 375-1210': 36} |
| Emails shown (pages) | {'info@gamebridgedistributor.com': 36} |

## Rendering

Every page is a static HTML file. Main content, navigation and footer links are in the server HTML; nothing depends on JavaScript to render. This rules out "URL is unknown to Google" being caused by client-side rendering.

## Titles, descriptions and H1 against the main keyword

| URL | Main keyword | Title (chars) | Keyword in title | Desc chars | Keyword in H1 |
|---|---|---|---|---|---|
| / | vegas sweeps distributor | Vegas Sweeps Distributor | Login, Download & Agent Credits (58) | yes | 152 | yes |
| /about/ | about vegas sweep | About Vegas Sweep | Independent Vegas Sweeps Supplier (53) | yes | 127 | yes |
| /alabama-sweepstakes-laws/ | alabama sweepstakes laws | Alabama Sweepstakes Laws: Online Sweeps and Bingo Machines (58) | yes | 149 | yes |
| /become-vegas-sweeps-distributor/ | become a vegas sweeps distributor | Vegas Sweeps Distributor | Become an Agent or Distributor (57) | yes | 129 | yes |
| /blog/ | vegas sweeps blog | Vegas Sweeps Blog | Sweepstakes News and Game Guides (52) | yes | 142 | yes |
| /blog/how-sweepstakes-games-work/ | how do sweepstakes games work? coins, credits and agents | How Do Sweepstakes Games Work? Coins, Credits and Agents (56) | yes | 157 | no |
| /blog/how-to-become-sweepstakes-distributor/ | how to become a sweepstakes distributor | How to Become a Sweepstakes Distributor: Steps and Costs (56) | yes | 154 | yes |
| /blog/install-apk-android-safely/ | how to install an apk on android safely | How to Install an APK on Android Safely: Step by Step (53) | yes | 156 | yes |
| /blog/sweepstakes-casino-ban-states/ | sweepstakes casino bans by state | Sweepstakes Casino Bans by State: 2026 List and Dates (53) | yes | 153 | yes |
| /blog/sweepstakes-casino-id-verification/ | sweepstakes casino id verification | Sweepstakes Casino ID Verification (KYC): What You Need (55) | yes | 155 | yes |
| /blog/sweepstakes-casino-no-deposit-bonus/ | sweepstakes casino no deposit bonus | Sweepstakes Casino No Deposit Bonus: How It Works (49) | yes | 156 | yes |
| /blog/sweepstakes-redemption-explained/ | how to redeem sweeps coins | How to Redeem Sweeps Coins: Minimums and Wait Times (51) | yes | 151 | yes |
| /blog/what-are-fish-games/ | fish table games | Fish Table Games: What Fish Games Are and How They Work (55) | yes | 153 | yes |
| /buy-vegas-sweeps-credits/ | how to load vegas sweeps credits | Buy Vegas Sweeps Credits | Prepaid Recharge Steps for Agents (60) | no | 133 | no |
| /contact/ | contact vegas sweep | Contact Vegas Sweep | Customer Service Phone & WhatsApp (55) | yes | 149 | yes |
| /faq/ | vegas sweeps faq | Vegas Sweeps FAQ | Demo, Accounts, and Prepaid Loads (52) | yes | 147 | yes |
| /industries/ | who we work with | Who We Work With | Vegas Sweeps Agents & Distributors (53) | yes | 153 | yes |
| /kentucky-sweepstakes-laws/ | are sweepstakes casinos legal in kentucky? guide | Are Sweepstakes Casinos Legal in Kentucky? 2026 Guide (53) | yes | 160 | no |
| /north-carolina-sweepstakes-laws/ | are sweepstakes legal in north carolina? guide | Are Sweepstakes Legal in North Carolina? 2026 Guide (51) | yes | 149 | no |
| /play-vegas-sweeps-online/ | play vegas sweeps online | Play Vegas Sweeps Online | Browser Play, Login & Points (55) | yes | 145 | yes |
| /pricing/ | vegas sweeps credits price | Vegas Sweeps Pricing | Rate Example and Pack Math (49) | no | 126 | no |
| /privacy/ | privacy and cookies | Privacy and Cookies | Vegas Sweep (33) | yes | 135 | yes |
| /services/ | vegas sweeps services | Vegas Sweeps Services: Agent, Distributor & Credits (51) | yes | 157 | yes |
| /sitemap/ | site map | Site Map | Vegas Sweep (22) | yes | 123 | yes |
| /south-carolina-sweepstakes-laws/ | south carolina gambling and sweepstakes laws | South Carolina Gambling and Sweepstakes Laws: 2026 Guide (56) | yes | 142 | yes |
| /sweepstakes-laws-by-state/ | sweepstakes laws by state | Sweepstakes Laws by State: Tennessee, North Carolina & More (59) | yes | 144 | yes |
| /tennessee-sweepstakes-laws/ | tennessee sweepstakes casino ban | Tennessee Sweepstakes Casino Ban: SB 2136 Explained (51) | yes | 147 | no |
| /vegas-sweeps-api/ | vegas sweeps api | Vegas Sweeps API | Backend Access for Agents (44) | yes | 143 | yes |
| /vegas-sweeps-backend-panel/ | vegas sweeps backend | Vegas Sweeps Backend Login | Admin and Agent Panel Guide (56) | yes | 147 | yes |
| /vegas-sweeps-credits-and-points/ | buy vegas sweeps credits | Vegas Sweeps Credits and Points | How They Work (47) | no | 147 | no |
| /vegas-sweeps-download/ | vegas sweeps download | Vegas Sweeps Download | APK for Android & iPhone App Install (60) | yes | 152 | yes |
| /vegas-sweeps-login/ | vegas sweeps login | Vegas Sweeps Login (LasVegasSweeps) | Player & Agent Login (58) | yes | 150 | yes |
| /vegas-sweeps-official/ | vegas sweeps official | Vegas Sweeps Official Links | Independent Distributor (53) | yes | 134 | yes |
| /vegas-sweeps-promo-9-percent/ | vegas sweeps promo | Vegas Sweeps Promo Code? Our 9% Agent Promo, No Code (52) | yes | 154 | yes |
| /vegas-sweeps-sign-up/ | vegas sweeps sign up | Vegas Sweeps Sign Up | Player, Agent & Distributor Accounts (59) | yes | 150 | yes |
| /virginia-sweepstakes-laws/ | virginia gambling laws | Virginia Gambling Laws: Skill Games, Slots and Sweepstakes (58) | yes | 149 | no |

## Structured data by page

| URL | Types |
|---|---|
| / | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage, WebSite |
| /about/ | BreadcrumbList, ContactPoint, ListItem, Organization, WebPage, WebSite |
| /alabama-sweepstakes-laws/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage, WebSite |
| /become-vegas-sweeps-distributor/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage, WebSite |
| /blog/ | Blog, BlogPosting, BreadcrumbList, ContactPoint, ListItem, Organization, WebSite |
| /blog/how-sweepstakes-games-work/ | Answer, BlogPosting, BreadcrumbList, ContactPoint, FAQPage, ImageObject, ListItem, Organization, Question, Thing, WebSite |
| /blog/how-to-become-sweepstakes-distributor/ | Answer, BlogPosting, BreadcrumbList, ContactPoint, FAQPage, ImageObject, ListItem, Organization, Question, Thing, WebSite |
| /blog/install-apk-android-safely/ | Answer, BlogPosting, BreadcrumbList, ContactPoint, FAQPage, ImageObject, ListItem, Organization, Question, Thing, WebSite |
| /blog/sweepstakes-casino-ban-states/ | Answer, BlogPosting, BreadcrumbList, ContactPoint, FAQPage, ImageObject, ListItem, Organization, Question, Thing, WebSite |
| /blog/sweepstakes-casino-id-verification/ | Answer, BlogPosting, BreadcrumbList, ContactPoint, FAQPage, ImageObject, ListItem, Organization, Question, Thing, WebSite |
| /blog/sweepstakes-casino-no-deposit-bonus/ | Answer, BlogPosting, BreadcrumbList, ContactPoint, FAQPage, ImageObject, ListItem, Organization, Question, Thing, WebSite |
| /blog/sweepstakes-redemption-explained/ | Answer, BlogPosting, BreadcrumbList, ContactPoint, FAQPage, ImageObject, ListItem, Organization, Question, Thing, WebSite |
| /blog/what-are-fish-games/ | Answer, BlogPosting, BreadcrumbList, ContactPoint, FAQPage, ImageObject, ListItem, Organization, Question, Thing, WebSite |
| /buy-vegas-sweeps-credits/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage, WebSite |
| /contact/ | BreadcrumbList, ContactPoint, ListItem, Organization, WebPage, WebSite |
| /faq/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage, WebSite |
| /industries/ | BreadcrumbList, ContactPoint, ListItem, Organization, WebPage, WebSite |
| /kentucky-sweepstakes-laws/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage, WebSite |
| /north-carolina-sweepstakes-laws/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage, WebSite |
| /play-vegas-sweeps-online/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage, WebSite |
| /pricing/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage, WebSite |
| /privacy/ | BreadcrumbList, ContactPoint, ListItem, Organization, WebPage, WebSite |
| /services/ | BreadcrumbList, ContactPoint, ListItem, Organization, WebPage, WebSite |
| /sitemap/ | BreadcrumbList, ContactPoint, ListItem, Organization, WebPage, WebSite |
| /south-carolina-sweepstakes-laws/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage, WebSite |
| /sweepstakes-laws-by-state/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage, WebSite |
| /tennessee-sweepstakes-laws/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage, WebSite |
| /vegas-sweeps-api/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage, WebSite |
| /vegas-sweeps-backend-panel/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage, WebSite |
| /vegas-sweeps-credits-and-points/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage, WebSite |
| /vegas-sweeps-download/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage, WebSite |
| /vegas-sweeps-login/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage, WebSite |
| /vegas-sweeps-official/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage, WebSite |
| /vegas-sweeps-promo-9-percent/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage, WebSite |
| /vegas-sweeps-sign-up/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage, WebSite |
| /virginia-sweepstakes-laws/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage, WebSite |

## Internal links

| URL | Links in (any) | Links in (main content) | Links out | Generic anchors |
|---|---|---|---|---|
| /sitemap/ | 35 | 0 | 35 |  |
| /about/ | 35 | 1 | 20 |  |
| /privacy/ | 35 | 1 | 20 |  |
| /industries/ | 35 | 2 | 20 |  |
| /services/ | 35 | 2 | 20 |  |
| /alabama-sweepstakes-laws/ | 3 | 3 | 23 |  |
| /blog/how-to-become-sweepstakes-distributor/ | 4 | 4 | 22 |  |
| /blog/install-apk-android-safely/ | 4 | 4 | 21 |  |
| /blog/sweepstakes-casino-id-verification/ | 4 | 4 | 25 |  |
| /blog/sweepstakes-casino-no-deposit-bonus/ | 4 | 4 | 25 |  |
| /kentucky-sweepstakes-laws/ | 4 | 4 | 23 |  |
| /south-carolina-sweepstakes-laws/ | 4 | 4 | 23 |  |
| /blog/what-are-fish-games/ | 5 | 5 | 23 |  |
| /faq/ | 35 | 5 | 21 |  |
| /north-carolina-sweepstakes-laws/ | 5 | 5 | 23 |  |
| /vegas-sweeps-api/ (money) | 35 | 5 | 20 |  |
| /virginia-sweepstakes-laws/ | 5 | 5 | 23 |  |
| /blog/sweepstakes-redemption-explained/ | 6 | 6 | 28 |  |
| /vegas-sweeps-promo-9-percent/ (money) | 6 | 6 | 21 |  |
| /blog/how-sweepstakes-games-work/ | 7 | 7 | 23 |  |
| /tennessee-sweepstakes-laws/ | 7 | 7 | 22 |  |
| /vegas-sweeps-credits-and-points/ (money) | 35 | 7 | 21 |  |
| /vegas-sweeps-official/ | 35 | 7 | 20 |  |
| /vegas-sweeps-sign-up/ | 35 | 8 | 21 |  |
| /blog/sweepstakes-casino-ban-states/ | 9 | 9 | 23 |  |
| /vegas-sweeps-download/ | 35 | 9 | 21 |  |
| /sweepstakes-laws-by-state/ | 35 | 10 | 26 |  |
| /vegas-sweeps-login/ | 35 | 10 | 20 |  |
| /blog/ | 35 | 11 | 28 |  |
| /play-vegas-sweeps-online/ | 35 | 12 | 20 |  |
| /pricing/ (money) | 35 | 12 | 21 |  |
| /buy-vegas-sweeps-credits/ (money) | 35 | 13 | 21 |  |
| /contact/ | 35 | 14 | 20 |  |
| /vegas-sweeps-backend-panel/ (money) | 35 | 19 | 20 |  |
| /become-vegas-sweeps-distributor/ (money) | 35 | 24 | 21 |  |
| / (money) | 35 | 35 | 28 |  |

## Duplicate and thin content

Body text = the <main> element. Shared text = share of 5-word phrases (brand names normalised, so a copied page with the game name swapped still counts) also found on another page. Unique words = words not inside any phrase shared with another page of the 4 sites.

| URL | Words | Unique words | Shared with sibling | Sibling | Shared with other sites | Closest other-site page |
|---|---|---|---|---|---|---|
| /privacy/ | 205 | 42 | 0% |  | 71% | gameroom/privacy/ |
| /sweepstakes-laws-by-state/ | 547 | 76 | 0% |  | 67% | gameroom/sweepstakes-laws-by-state/ |
| /blog/what-are-fish-games/ | 600 | 264 | 5% | /blog/how-sweepstakes-games-work/ | 22% | gameroom/fish-table-games-online/ |
| /services/ | 403 | 93 | 0% |  | 22% | gameroom/services/ |
| /industries/ | 430 | 69 | 0% |  | 16% | crowncodex/industries/ |
| /tennessee-sweepstakes-laws/ | 757 | 475 | 8% | /kentucky-sweepstakes-laws/ | 13% | cashfrenzy/indiana-sweepstakes-laws/ |
| /sitemap/ | 247 | 72 | 0% |  | 12% | cashfrenzy/sitemap/ |
| /kentucky-sweepstakes-laws/ | 812 | 630 | 8% | /alabama-sweepstakes-laws/ | 9% | cashfrenzy/illinois-sweepstakes-laws/ |
| /south-carolina-sweepstakes-laws/ | 735 | 519 | 12% | /alabama-sweepstakes-laws/ | 8% | cashfrenzy/illinois-sweepstakes-laws/ |
| /blog/install-apk-android-safely/ | 874 | 542 | 1% | /blog/what-are-fish-games/ | 8% | gameroom/gameroom-777-download/ |
| /alabama-sweepstakes-laws/ | 761 | 592 | 12% | /south-carolina-sweepstakes-laws/ | 8% | cashfrenzy/illinois-sweepstakes-laws/ |
| /north-carolina-sweepstakes-laws/ | 788 | 570 | 8% | /south-carolina-sweepstakes-laws/ | 8% | gameroom/texas-sweepstakes-laws/ |
| /virginia-sweepstakes-laws/ | 1037 | 837 | 6% | /south-carolina-sweepstakes-laws/ | 7% | cashfrenzy/pennsylvania-sweepstakes-laws/ |
| /pricing/ | 436 | 194 | 13% | /vegas-sweeps-promo-9-percent/ | 5% | gameroom/pricing/ |
| /blog/sweepstakes-casino-no-deposit-bonus/ | 834 | 651 | 4% | /blog/sweepstakes-casino-id-verification/ | 4% | crowncodex/blog/what-is-a-sweepstakes-casino/ |
| /play-vegas-sweeps-online/ | 627 | 130 | 28% | /vegas-sweeps-login/ | 3% | gameroom/gameroom-777-download/ |
| /vegas-sweeps-download/ | 806 | 298 | 17% | /play-vegas-sweeps-online/ | 3% | gameroom/gameroom-777-download/ |
| /blog/sweepstakes-casino-ban-states/ | 997 | 701 | 2% | /blog/how-sweepstakes-games-work/ | 3% | crowncodex/blog/what-is-a-sweepstakes-casino/ |
| /blog/ | 262 | 121 | 0% |  | 2% | crowncodex/blog/what-is-a-sweepstakes-casino/ |
| /blog/how-to-become-sweepstakes-distributor/ | 647 | 199 | 2% | /blog/how-sweepstakes-games-work/ | 2% | crowncodex/crown-codex-agent/ |
| /faq/ | 1499 | 209 | 2% | /about/ | 2% | gameroom/faq/ |
| /become-vegas-sweeps-distributor/ | 638 | 114 | 9% | /vegas-sweeps-sign-up/ | 2% | crowncodex/crown-codex-distributor/ |
| /contact/ | 248 | 84 | 17% | /about/ | 2% | crowncodex/faq/ |
| /vegas-sweeps-login/ | 803 | 196 | 22% | /play-vegas-sweeps-online/ | 2% | gameroom/gameroom-777-download/ |
| /vegas-sweeps-promo-9-percent/ | 946 | 473 | 7% | /vegas-sweeps-api/ | 2% | gameroom/services/ |
| /blog/sweepstakes-casino-id-verification/ | 702 | 560 | 4% | /blog/sweepstakes-casino-no-deposit-bonus/ | 2% | crowncodex/blog/what-is-a-sweepstakes-casino/ |
| /vegas-sweeps-official/ | 711 | 306 | 10% | /vegas-sweeps-login/ | 2% | gameroom/faq/ |
| /vegas-sweeps-api/ | 726 | 347 | 9% | /vegas-sweeps-promo-9-percent/ | 2% | crowncodex/faq/ |
| /about/ | 411 | 125 | 11% | /contact/ | 2% | cashfrenzy/pricing/ |
| /vegas-sweeps-backend-panel/ | 597 | 163 | 13% | /vegas-sweeps-login/ | 2% | crowncodex/faq/ |
| /vegas-sweeps-sign-up/ | 879 | 161 | 12% | /vegas-sweeps-login/ | 2% | gameroom/gameroom-777-download/ |
| /vegas-sweeps-credits-and-points/ | 721 | 257 | 9% | /buy-vegas-sweeps-credits/ | 1% | crowncodex/faq/ |
| /buy-vegas-sweeps-credits/ | 536 | 194 | 13% | /vegas-sweeps-credits-and-points/ | 1% | gameroom/buy-game-room-credits/ |
| /blog/sweepstakes-redemption-explained/ | 1090 | 820 | 4% | /blog/how-sweepstakes-games-work/ | 1% | crowncodex/blog/what-is-a-sweepstakes-casino/ |
| /blog/how-sweepstakes-games-work/ | 758 | 281 | 6% | /blog/sweepstakes-redemption-explained/ | 1% | gameroom/pricing/ |
| / | 1184 | 626 | 0% |  | 1% | gameroom/services/ |

## Cannibalisation (queries with 2 or more pages, last 28 days)

| Query | Pages (position, impressions) | Intended page |
|---|---|---|
| buy vegas sweeps credits | / (11.6, 7); /vegas-sweeps-credits-and-points/ (14, 7); /blog/how-to-become-sweepstakes-distributor/ (27, 3); /vegas-sweeps-promo-9-percent/ (27.3, 3); /vegas-sweeps-official/ (27.5, 2); /pricing/ (33, 2); /faq/ (36, 1) | /vegas-sweeps-credits-and-points/ |
| vegas x distributor | /become-vegas-sweeps-distributor/ (8, 1); /blog/how-to-become-sweepstakes-distributor/ (31, 1) | not yet assigned |

## External links (domains linked from the site)

wa.me (36 pages), t.me (36 pages), facebook.com (36 pages), m.me (36 pages), agent.lasvegassweeps.com (36 pages), m.lasvegassweeps.com (36 pages), sweepsy.com (6 pages), next.io (5 pages), casinobeats.com (4 pages), sbcamericas.com (4 pages), gamblinginsider.com (4 pages), wsn.com (3 pages), casino.org (3 pages), covers.com (3 pages), deadspin.com (3 pages), law.justia.com (3 pages), legalsportsreport.com (2 pages), gambling.com (2 pages), casinos.com (2 pages), www4.ncleg.net (2 pages), nccriminallaw.sog.unc.edu (2 pages), tn.gov (2 pages), recordinglaw.com (1 pages), legiscan.com (1 pages), thealabamabaptist.org (1 pages), truthinadvertising.org (1 pages), igamingtoday.com (1 pages), alabamasupremecourtopinions.justia.com (1 pages), alabamaag.gov (1 pages), alreporter.com (1 pages), fox10tv.com (1 pages), android-developers.googleblog.com (1 pages), malwarebytes.com (1 pages), androidcentral.com (1 pages), nj.gov (1 pages), calmatters.digitaldemocracy.org (1 pages), nysenate.gov (1 pages), sportsbookreview.com (1 pages), casinoreports.com (1 pages), sweepschoice.com (1 pages), thelines.com (1 pages), rotowire.com (1 pages), venable.com (1 pages), win.gg (1 pages), lines.com (1 pages), irs.gov (1 pages), bonus.com (1 pages), strafe.com (1 pages), track360.io (1 pages), apps.legislature.ky.gov (1 pages), ag.ky.gov (1 pages), wvxu.org (1 pages), bettingusa.com (1 pages), wdrb.com (1 pages), spectrumnews1.com (1 pages), spectrumlocalnews.com (1 pages), carolinajournal.com (1 pages), wect.com (1 pages), foxcarolina.com (1 pages), ncleg.gov (1 pages), yahoo.com (1 pages), wrdw.com (1 pages), storage.courtlistener.com (1 pages), scag.gov (1 pages), sccourts.org (1 pages), sled.sc.gov (1 pages), live5news.com (1 pages), cdcgaming.com (1 pages), wsmv.com (1 pages), playusa.com (1 pages), open.pluralpolicy.com (1 pages), virginiamercury.com (1 pages), abc.virginia.gov (1 pages), axios.com (1 pages), augustafreepress.com (1 pages), cardinalnews.org (1 pages), americangaming.org (1 pages), governor.virginia.gov (1 pages), wdbj7.com (1 pages), dls.virginia.gov (1 pages), law.lis.virginia.gov (1 pages), valottery.com (1 pages)

## Google index status (URL Inspection, 2 January 2027)

| URL | Status |
|---|---|
| https://vegassweepdistributor.com/blog/ | Discovered - currently not indexed |
| https://vegassweepdistributor.com/buy-vegas-sweeps-credits/ | URL is unknown to Google |
| https://vegassweepdistributor.com/sitemap/ | URL is unknown to Google |
| https://vegassweepdistributor.com/vegas-sweeps-sign-up/ | URL is unknown to Google |

## Sitemap lastmod older than the page's last change

/, /become-vegas-sweeps-distributor/, /play-vegas-sweeps-online/, /vegas-sweeps-backend-panel/, /buy-vegas-sweeps-credits/, /pricing/, /faq/, /about/, /contact/, /vegas-sweeps-promo-9-percent/, /vegas-sweeps-credits-and-points/, /vegas-sweeps-official/, /vegas-sweeps-api/, /vegas-sweeps-login/, /vegas-sweeps-sign-up/, /blog/, /blog/sweepstakes-casino-ban-states/, /blog/how-sweepstakes-games-work/, /blog/what-are-fish-games/, /blog/how-to-become-sweepstakes-distributor/, /blog/install-apk-android-safely/, /privacy/, /vegas-sweeps-download/, /sweepstakes-laws-by-state/, /tennessee-sweepstakes-laws/, /north-carolina-sweepstakes-laws/, /blog/sweepstakes-casino-no-deposit-bonus/, /kentucky-sweepstakes-laws/, /alabama-sweepstakes-laws/, /blog/sweepstakes-casino-id-verification/, /services/, /industries/, /sitemap/

## Pages with em or en dashes (rule 3.6)

/ (4)
