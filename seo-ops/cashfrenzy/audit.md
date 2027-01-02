# Day 0 technical audit: cashfrenzy777distributor.com

Run 2 January 2027 from the repository files (the live site is not reachable from this workspace; the files are what Railway serves). Google index status from the URL Inspection API on 2 January 2027. Search Console data: 5 Dec 2026 to 1 Jan 2027 (28 days) and 3 Oct 2026 to 1 Jan 2027 (90 days), in data/ (not committed).

## Summary

| Check | Result |
|---|---|
| Pages (index.html files) | 32 |
| In sitemap.xml | 32 |
| Indexed by Google | 8 of 32 |
| robots.txt: sitemap referenced | yes |
| robots.txt: AI crawlers allowed | GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended (all) |
| Indexable pages missing from sitemap | 0  |
| Sitemap URLs that are missing or noindex | 0  |
| Sitemap lastmod older than the last commit of the page | 31 |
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
| Em or en dashes in visible text, title or description | 31 on 12 pages |
| Em or en dashes in JSON-LD | 4 |
| Images without width and height | 1 of 192 |
| Images without alt text | 15 |
| Images not WebP, AVIF or SVG | 1 |
| Images below the first in main content without loading="lazy" | 4 |
| Pages under 600 unique words | 27 of 32 |
| Pages sharing over 40% of text with a sibling of the same type | 0 |
| Pages sharing over 30% of text with a page on another of the 4 sites | 2 |
| Pages with a visible "Updated" date | 25 of 32 |
| Pages with a "Short answer" block | 26 of 32 |
| llms.txt | present; money pages not listed: none |
| Phone numbers shown (pages) | {'+1 (956) 375-1210': 32} |
| Emails shown (pages) | {'info@gamebridgedistributor.com': 32} |

## Rendering

Every page is a static HTML file. Main content, navigation and footer links are in the server HTML; nothing depends on JavaScript to render. This rules out "URL is unknown to Google" being caused by client-side rendering.

## Titles, descriptions and H1 against the main keyword

| URL | Main keyword | Title (chars) | Keyword in title | Desc chars | Keyword in H1 |
|---|---|---|---|---|---|
| / | cash frenzy distributor | Cash Frenzy 777 Distributor | Login, APK & Agent Credits (56) | yes | 147 | yes |
| /about/ | about cash frenzy distributors | About Cash Frenzy Distributors | Gamebridge API Partner (55) | yes | 147 | yes |
| /blog/ | cash frenzy blog | Cash Frenzy Blog | Keno, Slots and Distributor Guides (53) | yes | 133 | yes |
| /blog/fish-game-distributor/ | fish game distributors | Fish Game Distributors: How the Distributor Ladder Works (56) | yes | 148 | yes |
| /blog/how-to-play-keno/ | how to play keno | How to Play Keno: Rules, Odds and Payouts Explained (51) | yes | 143 | yes |
| /blog/how-to-play-roulette/ | how to play roulette | How to Play Roulette: Bets, Payouts and Odds Explained (54) | yes | 150 | yes |
| /blog/slot-paylines-explained/ | slot paylines explained | Slot Paylines Explained: Lines, Ways to Win and Bets (52) | yes | 141 | yes |
| /blog/slot-rtp-volatility/ | what is rtp in slots? rtp, volatility and hit rate | What Is RTP in Slots? RTP, Volatility and Hit Rate (50) | yes | 154 | yes |
| /blog/tumble-slots/ | tumble slots explained | Tumble Slots Explained: How Cascading Reels Work (48) | yes | 156 | yes |
| /buy-cash-frenzy-credits/ | buy cash frenzy credits | Buy Cash Frenzy Credits | 6% Promo from 5,000 Points (52) | yes | 148 | yes |
| /cash-frenzy-admin-panel/ | cash frenzy admin panel | Cash Frenzy Admin Panel | Helper Logins, Points & Access (56) | yes | 157 | yes |
| /cash-frenzy-api-integration/ | cash frenzy api | Cash Frenzy API Integration | Auto Sign-Ups & Point Loads (57) | yes | 145 | yes |
| /cash-frenzy-apk-download/ | cash frenzy apk download | Cash Frenzy APK Download | Android, iPhone & Browser (52) | yes | 150 | yes |
| /cash-frenzy-backend/ | cash frenzy backend | Cash Frenzy Backend Login | Agent Panel, Loads & Redeems (56) | yes | 152 | yes |
| /cash-frenzy-distributor/ | cash frenzy agent | Cash Frenzy Agent and Distributor | Prepaid Distributor Seat (60) | yes | 145 | yes |
| /cash-frenzy-games/ | cash frenzy games | Cash Frenzy 777 Games | Slots, Fish Tables, Keno & Lobby (56) | yes | 150 | yes |
| /cash-frenzy-login/ | cash frenzy login | Cash Frenzy 777 Login | Player Page & Agent Backend Sign-In (59) | yes | 147 | yes |
| /cash-frenzy-official-links/ | cash frenzy 777 official link | Cash Frenzy 777 Online | Official Play Link & Agent Login (57) | yes | 142 | yes |
| /contact/ | contact cash frenzy distributors | Contact Cash Frenzy Distributors | WhatsApp & Telegram (54) | yes | 147 | yes |
| /faq/ | cash frenzy faq | Cash Frenzy FAQ | Distributor, Backend, Credits & API (53) | yes | 144 | yes |
| /florida-sweepstakes-laws/ | are sweepstakes casinos legal in florida? guide | Are Sweepstakes Casinos Legal in Florida? 2026 Guide (52) | yes | 144 | no |
| /illinois-sweepstakes-laws/ | illinois sweepstakes laws and video gaming | Illinois Sweepstakes Laws and Video Gaming: 2026 Guide (54) | yes | 154 | yes |
| /indiana-sweepstakes-laws/ | indiana sweepstakes casino ban | Indiana Sweepstakes Casino Ban: HEA 1052 Explained (50) | yes | 155 | no |
| /industries/ | who we work with | Who We Work With | Cash Frenzy 777 Sellers & Distributors (57) | yes | 156 | yes |
| /michigan-sweepstakes-laws/ | michigan sweepstakes casino laws | Michigan Sweepstakes Casino Laws: MGCB Crackdown (2026) (55) | yes | 154 | yes |
| /ohio-sweepstakes-laws/ | ohio skill games and sweepstakes laws | Ohio Skill Games and Sweepstakes Laws: 2026 Guide (49) | yes | 157 | yes |
| /pennsylvania-sweepstakes-laws/ | pennsylvania skill games and sweepstakes laws | Pennsylvania Skill Games and Sweepstakes Laws (2026) (52) | yes | 155 | yes |
| /pricing/ | cash frenzy credits price | Cash Frenzy Distributor Rate | 6% Promo, 5,000-Point Min (56) | no | 156 | no |
| /privacy/ | privacy and cookies | Privacy and Cookies | Cash Frenzy Distributors (46) | yes | 154 | yes |
| /services/ | cash frenzy 777 services | Cash Frenzy 777 Services: Distributor, Backend & Credits (56) | yes | 158 | yes |
| /sitemap/ | site map | Site Map | Cash Frenzy Distributors (35) | yes | 139 | yes |
| /sweepstakes-laws-by-state/ | sweepstakes casino laws by state | Sweepstakes Casino Laws by State: Florida, Indiana & More (57) | yes | 148 | no |

## Structured data by page

| URL | Types |
|---|---|
| / | Answer, ContactPoint, FAQPage, Organization, Question, WebPage, WebSite |
| /about/ | AboutPage, BreadcrumbList, ContactPoint, ListItem, Organization |
| /blog/ | Blog, BlogPosting, BreadcrumbList, ContactPoint, ListItem, Organization |
| /blog/fish-game-distributor/ | Answer, BlogPosting, BreadcrumbList, ContactPoint, FAQPage, ImageObject, ListItem, Organization, Question, Thing |
| /blog/how-to-play-keno/ | Answer, BlogPosting, BreadcrumbList, ContactPoint, FAQPage, ImageObject, ListItem, Organization, Question, Thing |
| /blog/how-to-play-roulette/ | Answer, BlogPosting, BreadcrumbList, ContactPoint, FAQPage, ImageObject, ListItem, Organization, Question, Thing |
| /blog/slot-paylines-explained/ | Answer, BlogPosting, BreadcrumbList, ContactPoint, FAQPage, ImageObject, ListItem, Organization, Question, Thing |
| /blog/slot-rtp-volatility/ | Answer, BlogPosting, BreadcrumbList, ContactPoint, FAQPage, ImageObject, ListItem, Organization, Question, Thing |
| /blog/tumble-slots/ | Answer, BlogPosting, BreadcrumbList, ContactPoint, FAQPage, ImageObject, ListItem, Organization, Question, Thing |
| /buy-cash-frenzy-credits/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage, WebSite |
| /cash-frenzy-admin-panel/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage, WebSite |
| /cash-frenzy-api-integration/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage, WebSite |
| /cash-frenzy-apk-download/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage |
| /cash-frenzy-backend/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage, WebSite |
| /cash-frenzy-distributor/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage, WebSite |
| /cash-frenzy-games/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage |
| /cash-frenzy-login/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage |
| /cash-frenzy-official-links/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage |
| /contact/ | BreadcrumbList, ContactPage, ContactPoint, ListItem, Organization |
| /faq/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage, WebSite |
| /florida-sweepstakes-laws/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage |
| /illinois-sweepstakes-laws/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage |
| /indiana-sweepstakes-laws/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage |
| /industries/ | AboutPage, BreadcrumbList, ContactPoint, ListItem, Organization |
| /michigan-sweepstakes-laws/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage |
| /ohio-sweepstakes-laws/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage |
| /pennsylvania-sweepstakes-laws/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage |
| /pricing/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage |
| /privacy/ | BreadcrumbList, ContactPoint, ListItem, Organization, WebPage |
| /services/ | AboutPage, BreadcrumbList, ContactPoint, ListItem, Organization |
| /sitemap/ | BreadcrumbList, ContactPoint, ListItem, Organization, WebPage |
| /sweepstakes-laws-by-state/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage |

## Internal links

| URL | Links in (any) | Links in (main content) | Links out | Generic anchors |
|---|---|---|---|---|
| /sitemap/ | 31 | 0 | 31 |  |
| /privacy/ | 31 | 1 | 19 |  |
| /about/ | 31 | 2 | 19 |  |
| /industries/ | 31 | 2 | 19 |  |
| /services/ | 31 | 2 | 19 |  |
| /blog/how-to-play-roulette/ | 3 | 3 | 23 |  |
| /illinois-sweepstakes-laws/ | 4 | 4 | 22 |  |
| /michigan-sweepstakes-laws/ | 4 | 4 | 23 |  |
| /ohio-sweepstakes-laws/ | 4 | 4 | 23 |  |
| /pennsylvania-sweepstakes-laws/ | 4 | 4 | 22 |  |
| /cash-frenzy-login/ | 31 | 5 | 19 |  |
| /faq/ | 31 | 5 | 19 |  |
| /florida-sweepstakes-laws/ | 5 | 5 | 20 |  |
| /cash-frenzy-api-integration/ (money) | 31 | 7 | 19 |  |
| /cash-frenzy-apk-download/ | 31 | 7 | 19 |  |
| /cash-frenzy-games/ | 31 | 7 | 24 |  |
| /indiana-sweepstakes-laws/ | 7 | 7 | 22 |  |
| /blog/ | 31 | 8 | 25 |  |
| /blog/tumble-slots/ | 8 | 8 | 24 |  |
| /blog/fish-game-distributor/ | 9 | 9 | 24 |  |
| /blog/slot-paylines-explained/ | 9 | 9 | 24 |  |
| /blog/slot-rtp-volatility/ | 9 | 9 | 24 |  |
| /contact/ | 31 | 9 | 19 |  |
| /blog/how-to-play-keno/ | 10 | 10 | 25 |  |
| /cash-frenzy-admin-panel/ (money) | 31 | 10 | 20 |  |
| /pricing/ (money) | 31 | 10 | 19 |  |
| /sweepstakes-laws-by-state/ | 31 | 10 | 25 |  |
| /cash-frenzy-official-links/ | 31 | 11 | 19 |  |
| /buy-cash-frenzy-credits/ (money) | 31 | 12 | 19 |  |
| /cash-frenzy-backend/ (money) | 31 | 15 | 19 |  |
| /cash-frenzy-distributor/ (money) | 31 | 23 | 20 |  |
| / (money) | 31 | 31 | 39 |  |

## Duplicate and thin content

Body text = the <main> element. Shared text = share of 5-word phrases (brand names normalised, so a copied page with the game name swapped still counts) also found on another page. Unique words = words not inside any phrase shared with another page of the 4 sites.

| URL | Words | Unique words | Shared with sibling | Sibling | Shared with other sites | Closest other-site page |
|---|---|---|---|---|---|---|
| /privacy/ | 354 | 0 | 0% |  | 93% | crowncodex/privacy/ |
| /sweepstakes-laws-by-state/ | 638 | 84 | 0% |  | 62% | crowncodex/sweepstakes-laws-by-state/ |
| /contact/ | 272 | 56 | 22% | /about/ | 28% | crowncodex/contact/ |
| /about/ | 505 | 94 | 13% | /faq/ | 26% | crowncodex/about/ |
| /pricing/ | 590 | 57 | 15% | /cash-frenzy-official-links/ | 25% | gameroom/pricing/ |
| /sitemap/ | 218 | 38 | 0% |  | 25% | gameroom/sitemap/ |
| /services/ | 497 | 86 | 0% |  | 23% | crowncodex/services/ |
| /industries/ | 466 | 55 | 0% |  | 23% | crowncodex/industries/ |
| /indiana-sweepstakes-laws/ | 744 | 435 | 16% | /illinois-sweepstakes-laws/ | 14% | crowncodex/california-sweepstakes-laws/ |
| /faq/ | 1088 | 39 | 6% | /about/ | 12% | crowncodex/faq/ |
| /blog/ | 316 | 130 | 0% |  | 12% | crowncodex/blog/ |
| /illinois-sweepstakes-laws/ | 802 | 560 | 14% | /indiana-sweepstakes-laws/ | 12% | crowncodex/arizona-sweepstakes-laws/ |
| /michigan-sweepstakes-laws/ | 747 | 522 | 17% | /florida-sweepstakes-laws/ | 12% | crowncodex/new-jersey-sweepstakes-laws/ |
| /ohio-sweepstakes-laws/ | 839 | 561 | 17% | /pennsylvania-sweepstakes-laws/ | 11% | crowncodex/missouri-sweepstakes-laws/ |
| /florida-sweepstakes-laws/ | 831 | 493 | 15% | /michigan-sweepstakes-laws/ | 11% | crowncodex/california-sweepstakes-laws/ |
| /pennsylvania-sweepstakes-laws/ | 958 | 582 | 15% | /ohio-sweepstakes-laws/ | 10% | crowncodex/missouri-sweepstakes-laws/ |
| /cash-frenzy-official-links/ | 664 | 125 | 26% | /cash-frenzy-apk-download/ | 7% | crowncodex/crown-codex-official-links/ |
| /cash-frenzy-login/ | 910 | 211 | 16% | /cash-frenzy-backend/ | 7% | crowncodex/crown-codex-login/ |
| /blog/tumble-slots/ | 800 | 510 | 17% | /blog/slot-rtp-volatility/ | 7% | crowncodex/blog/hold-and-spin-slots/ |
| /cash-frenzy-distributor/ | 1123 | 404 | 17% | /cash-frenzy-api-integration/ | 7% | gameroom/game-room-distributor/ |
| /cash-frenzy-admin-panel/ | 859 | 452 | 21% | /cash-frenzy-api-integration/ | 6% | crowncodex/crown-codex-admin-panel/ |
| /cash-frenzy-api-integration/ | 959 | 460 | 20% | /cash-frenzy-admin-panel/ | 6% | crowncodex/crown-codex-api-integration/ |
| /buy-cash-frenzy-credits/ | 809 | 410 | 23% | /cash-frenzy-distributor/ | 6% | crowncodex/buy-crown-codex-credits/ |
| /blog/slot-rtp-volatility/ | 921 | 704 | 15% | /blog/tumble-slots/ | 6% | crowncodex/blog/hold-and-spin-slots/ |
| /cash-frenzy-backend/ | 1041 | 489 | 18% | /cash-frenzy-admin-panel/ | 5% | crowncodex/crown-codex-backend/ |
| /blog/how-to-play-roulette/ | 809 | 631 | 8% | /blog/fish-game-distributor/ | 5% | gameroom/blog/blackjack-double-down-split/ |
| /cash-frenzy-games/ | 838 | 300 | 12% | /cash-frenzy-login/ | 5% | crowncodex/crown-codex-official-links/ |
| /cash-frenzy-apk-download/ | 1015 | 483 | 16% | /cash-frenzy-official-links/ | 4% | gameroom/gameroom-777-download/ |
| /blog/how-to-play-keno/ | 1185 | 795 | 9% | /blog/fish-game-distributor/ | 4% | crowncodex/blog/how-crash-games-work/ |
| /blog/fish-game-distributor/ | 884 | 281 | 13% | /blog/how-to-play-keno/ | 4% | crowncodex/blog/hold-and-spin-slots/ |
| /blog/slot-paylines-explained/ | 1188 | 982 | 11% | /blog/tumble-slots/ | 4% | crowncodex/blog/hold-and-spin-slots/ |
| / | 2470 | 1056 | 0% |  | 4% | crowncodex/ |

## Cannibalisation (queries with 2 or more pages, last 28 days)

None in the last 28 days.

## External links (domains linked from the site)

wa.me (32 pages), t.me (32 pages), facebook.com (32 pages), m.me (32 pages), gamebridgedistributor.com (30 pages), cashfrenzy777.com (10 pages), pokernews.com (5 pages), sbcamericas.com (5 pages), covers.com (5 pages), casino.org (2 pages), gambling.com (2 pages), casinos.com (2 pages), vegasslotsonline.com (2 pages), news4jax.com (2 pages), deadspin.com (2 pages), gamblinginsider.com (2 pages), casinobeats.com (2 pages), natlawreview.com (2 pages), en.wikipedia.org (1 pages), slotcatalog.com (1 pages), racingpost.com (1 pages), sarasotamagazine.com (1 pages), malwarebytes.com (1 pages), androidcentral.com (1 pages), apps.apple.com (1 pages), support.apple.com (1 pages), flsenate.gov (1 pages), wuft.org (1 pages), mysuncoast.com (1 pages), illinois.gov (1 pages), ilga.gov (1 pages), leagle.com (1 pages), gamingamerica.com (1 pages), legalsportsreport.com (1 pages), wbez.org (1 pages), capitolnewsillinois.com (1 pages), secure.in.gov (1 pages), michigan.gov (1 pages), playusa.com (1 pages), next.io (1 pages), lines.com (1 pages), morningjournalnews.com (1 pages), legislature.ohio.gov (1 pages), ohioattorneygeneral.gov (1 pages), codes.ohio.gov (1 pages), daytondailynews.com (1 pages), cleveland19.com (1 pages), orrick.com (1 pages), cdcgaming.com (1 pages), sweepsy.com (1 pages), inquirer.com (1 pages), penncapital-star.com (1 pages), yogonet.com (1 pages), attorneygeneral.gov (1 pages), northeasttimes.com (1 pages), spotlightpa.org (1 pages), axios.com (1 pages), pa.gov (1 pages), m.washingtontimes.com (1 pages)

## Google index status (URL Inspection, 2 January 2027)

| URL | Status |
|---|---|
| https://cashfrenzy777distributor.com/about/ | Discovered - currently not indexed |
| https://cashfrenzy777distributor.com/cash-frenzy-apk-download/ | URL is unknown to Google |
| https://cashfrenzy777distributor.com/cash-frenzy-games/ | Discovered - currently not indexed |
| https://cashfrenzy777distributor.com/cash-frenzy-official-links/ | Discovered - currently not indexed |
| https://cashfrenzy777distributor.com/contact/ | Discovered - currently not indexed |
| https://cashfrenzy777distributor.com/faq/ | Discovered - currently not indexed |
| https://cashfrenzy777distributor.com/florida-sweepstakes-laws/ | Discovered - currently not indexed |
| https://cashfrenzy777distributor.com/illinois-sweepstakes-laws/ | URL is unknown to Google |
| https://cashfrenzy777distributor.com/indiana-sweepstakes-laws/ | Discovered - currently not indexed |
| https://cashfrenzy777distributor.com/industries/ | URL is unknown to Google |
| https://cashfrenzy777distributor.com/michigan-sweepstakes-laws/ | Discovered - currently not indexed |
| https://cashfrenzy777distributor.com/ohio-sweepstakes-laws/ | Discovered - currently not indexed |
| https://cashfrenzy777distributor.com/pennsylvania-sweepstakes-laws/ | URL is unknown to Google |
| https://cashfrenzy777distributor.com/pricing/ | URL is unknown to Google |
| https://cashfrenzy777distributor.com/privacy/ | Discovered - currently not indexed |
| https://cashfrenzy777distributor.com/services/ | Discovered - currently not indexed |
| https://cashfrenzy777distributor.com/sitemap/ | Discovered - currently not indexed |
| https://cashfrenzy777distributor.com/sweepstakes-laws-by-state/ | URL is unknown to Google |
| https://cashfrenzy777distributor.com/blog/fish-game-distributor/ | URL is unknown to Google |
| https://cashfrenzy777distributor.com/blog/how-to-play-keno/ | Discovered - currently not indexed |
| https://cashfrenzy777distributor.com/blog/how-to-play-roulette/ | URL is unknown to Google |
| https://cashfrenzy777distributor.com/blog/slot-paylines-explained/ | Discovered - currently not indexed |
| https://cashfrenzy777distributor.com/blog/slot-rtp-volatility/ | Discovered - currently not indexed |
| https://cashfrenzy777distributor.com/blog/tumble-slots/ | Discovered - currently not indexed |

## Sitemap lastmod older than the page's last change

/, /buy-cash-frenzy-credits/, /cash-frenzy-admin-panel/, /cash-frenzy-backend/, /cash-frenzy-distributor/, /cash-frenzy-api-integration/, /faq/, /about/, /contact/, /cash-frenzy-official-links/, /pricing/, /blog/, /blog/how-to-play-keno/, /blog/fish-game-distributor/, /blog/slot-rtp-volatility/, /blog/tumble-slots/, /blog/slot-paylines-explained/, /cash-frenzy-apk-download/, /privacy/, /cash-frenzy-login/, /cash-frenzy-games/, /sweepstakes-laws-by-state/, /florida-sweepstakes-laws/, /indiana-sweepstakes-laws/, /pennsylvania-sweepstakes-laws/, /ohio-sweepstakes-laws/, /illinois-sweepstakes-laws/, /michigan-sweepstakes-laws/, /blog/how-to-play-roulette/, /services/, /industries/

## Pages with em or en dashes (rule 3.6)

/ (12), /blog/how-to-play-roulette/ (2), /blog/tumble-slots/ (2), /buy-cash-frenzy-credits/ (2), /cash-frenzy-admin-panel/ (1), /cash-frenzy-api-integration/ (1), /cash-frenzy-apk-download/ (5), /cash-frenzy-backend/ (2), /cash-frenzy-distributor/ (2), /cash-frenzy-login/ (3), /faq/ (2), /michigan-sweepstakes-laws/ (1)
