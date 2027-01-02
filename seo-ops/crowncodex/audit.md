# Day 0 technical audit: crowncodexofficialdistributor.com

Run 2 January 2027 from the repository files (the live site is not reachable from this workspace; the files are what Railway serves). Google index status from the URL Inspection API on 2 January 2027. Search Console data: 5 Dec 2026 to 1 Jan 2027 (28 days) and 3 Oct 2026 to 1 Jan 2027 (90 days), in data/ (not committed).

## Summary

| Check | Result |
|---|---|
| Pages (index.html files) | 32 |
| In sitemap.xml | 32 |
| Indexed by Google | 32 of 32 |
| robots.txt: sitemap referenced | yes |
| robots.txt: AI crawlers allowed | GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended (all) |
| Indexable pages missing from sitemap | 0  |
| Sitemap URLs that are missing or noindex | 0  |
| Sitemap lastmod older than the last commit of the page | 30 |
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
| Em or en dashes in visible text, title or description | 7 on 6 pages |
| Em or en dashes in JSON-LD | 0 |
| Images without width and height | 1 of 187 |
| Images without alt text | 15 |
| Images not WebP, AVIF or SVG | 1 |
| Images below the first in main content without loading="lazy" | 4 |
| Pages under 600 unique words | 27 of 32 |
| Pages sharing over 40% of text with a sibling of the same type | 0 |
| Pages sharing over 30% of text with a page on another of the 4 sites | 2 |
| Pages with a visible "Updated" date | 28 of 32 |
| Pages with a "Short answer" block | 26 of 32 |
| llms.txt | present; money pages not listed: none |
| Phone numbers shown (pages) | {'+1 (956) 375-1210': 32} |
| Emails shown (pages) | {'info@gamebridgedistributor.com': 32} |

## Rendering

Every page is a static HTML file. Main content, navigation and footer links are in the server HTML; nothing depends on JavaScript to render. This rules out "URL is unknown to Google" being caused by client-side rendering.

## Titles, descriptions and H1 against the main keyword

| URL | Main keyword | Title (chars) | Keyword in title | Desc chars | Keyword in H1 |
|---|---|---|---|---|---|
| / | crown codex distributor | Crown Codex Distributor | Agents, Backend & Prepaid Credits (59) | yes | 153 | yes |
| /about/ | about crown codex distributors | About Crown Codex Distributors | Gamebridge API Partner (55) | yes | 150 | yes |
| /acebook-to-crown-codex/ | acebook crown codex | AceBook to Crown Codex | What Replaced the AceBook Game (55) | yes | 152 | yes |
| /arizona-sweepstakes-laws/ | arizona sweepstakes laws | Arizona Sweepstakes Laws: Cease-and-Desist Orders (2026) (56) | yes | 153 | yes |
| /blog/ | crown codex blog | Crown Codex Blog | Crash Games, Jackpots and Slot Bonuses (57) | yes | 143 | yes |
| /blog/add-website-to-home-screen/ | add a website to your home screen | Add a Website to Your Home Screen: iPhone and Android (53) | yes | 149 | yes |
| /blog/hold-and-spin-slots/ | hold and spin slots explained | Hold and Spin Slots Explained: How the Bonus Works (50) | yes | 146 | yes |
| /blog/how-crash-games-work/ | how do crash games work? multiplier, cash out and odds | How Do Crash Games Work? Multiplier, Cash Out and Odds (54) | yes | 157 | yes |
| /blog/progressive-jackpots/ | how do progressive jackpots work? meters, seeds and odds | How Do Progressive Jackpots Work? Meters, Seeds and Odds (56) | yes | 151 | yes |
| /blog/slot-bonus-features/ | slot bonus features explained | Slot Bonus Features Explained: Free Spins, Picks and More (57) | yes | 160 | yes |
| /blog/what-is-a-sweepstakes-casino/ | what is a sweepstakes casino? how sweeps casinos work | What Is a Sweepstakes Casino? How Sweeps Casinos Work (53) | yes | 157 | yes |
| /buy-crown-codex-credits/ | buy crown codex credits | Crown Codex Credits | Buy Prepaid Credits for Agents (52) | yes | 144 | yes |
| /california-sweepstakes-laws/ | california sweepstakes casino ban | California Sweepstakes Casino Ban: AB 831 Explained (51) | yes | 154 | no |
| /colorado-sweepstakes-laws/ | colorado sweepstakes laws | Colorado Sweepstakes Laws: Skill Games and SB26-163 (51) | yes | 151 | yes |
| /contact/ | contact crown codex distributors | Contact Crown Codex Distributors | WhatsApp & Telegram (54) | yes | 147 | yes |
| /crown-codex-admin-panel/ | crown codex admin panel | Crown Codex Admin Panel | Helper Logins & Credit Control (56) | yes | 143 | yes |
| /crown-codex-agent/ | crown codex agent | Crown Codex Agent | How to Become an Agent and Start (52) | yes | 154 | yes |
| /crown-codex-api-integration/ | crown codex api | Crown Codex API Integration | Auto Loads for Agents (51) | yes | 148 | yes |
| /crown-codex-backend/ | crown codex backend | Crown Codex Backend | Agent Backend Login & Panel Guide (55) | yes | 149 | yes |
| /crown-codex-distributor/ | crown codex agent and distributor | Crown Codex Agent and Distributor | Levels & How to Start (57) | yes | 136 | yes |
| /crown-codex-games/ | crown codex games | Crown Codex Casino Games | 65 Slots, Fish Rooms & More (54) | yes | 151 | yes |
| /crown-codex-login/ | crown codex login | Crown Codex Login | Agent Backend & Player Sign-In Links (56) | yes | 151 | yes |
| /crown-codex-official-links/ | crown codex official link | Crown Codex Official Links | crowncodex.mobi Play & Login (57) | yes | 149 | yes |
| /faq/ | crown codex faq | Crown Codex FAQ | Distributor, Backend, Credits & API (53) | yes | 144 | yes |
| /industries/ | who we work with | Who We Work With | Crown Codex Agents, Stores & Distributors (60) | yes | 158 | yes |
| /missouri-sweepstakes-laws/ | missouri skill games and sweepstakes laws | Missouri Skill Games and Sweepstakes Laws (2026) (48) | yes | 154 | yes |
| /new-jersey-sweepstakes-laws/ | new jersey sweepstakes casino ban | New Jersey Sweepstakes Casino Ban: A5447 Explained (50) | yes | 153 | no |
| /new-york-sweepstakes-laws/ | new york sweepstakes casino ban | New York Sweepstakes Casino Ban: What the 2025 Law Says (55) | yes | 150 | no |
| /privacy/ | privacy and cookies | Privacy and Cookies | Crown Codex Distributors (46) | yes | 154 | yes |
| /services/ | crown codex services | Crown Codex Services: Agent, Distributor, Credits & API (55) | yes | 152 | yes |
| /sitemap/ | site map | Site Map | Crown Codex Distributors (35) | yes | 135 | yes |
| /sweepstakes-laws-by-state/ | sweepstakes casino laws by state | Sweepstakes Casino Laws by State: California, NY & More (55) | yes | 144 | no |

## Structured data by page

| URL | Types |
|---|---|
| / | Answer, ContactPoint, FAQPage, Organization, Question, WebPage, WebSite |
| /about/ | AboutPage, BreadcrumbList, ContactPoint, ListItem, Organization |
| /acebook-to-crown-codex/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage |
| /arizona-sweepstakes-laws/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage |
| /blog/ | Blog, BlogPosting, BreadcrumbList, ContactPoint, ListItem, Organization |
| /blog/add-website-to-home-screen/ | Answer, BlogPosting, BreadcrumbList, ContactPoint, FAQPage, ImageObject, ListItem, Organization, Question, Thing |
| /blog/hold-and-spin-slots/ | Answer, BlogPosting, BreadcrumbList, ContactPoint, FAQPage, ImageObject, ListItem, Organization, Question, Thing |
| /blog/how-crash-games-work/ | Answer, BlogPosting, BreadcrumbList, ContactPoint, FAQPage, ImageObject, ListItem, Organization, Question, Thing |
| /blog/progressive-jackpots/ | Answer, BlogPosting, BreadcrumbList, ContactPoint, FAQPage, ImageObject, ListItem, Organization, Question, Thing |
| /blog/slot-bonus-features/ | Answer, BlogPosting, BreadcrumbList, ContactPoint, FAQPage, ImageObject, ListItem, Organization, Question, Thing |
| /blog/what-is-a-sweepstakes-casino/ | Answer, BlogPosting, BreadcrumbList, ContactPoint, FAQPage, ImageObject, ListItem, Organization, Question, Thing |
| /buy-crown-codex-credits/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage, WebSite |
| /california-sweepstakes-laws/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage |
| /colorado-sweepstakes-laws/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage |
| /contact/ | BreadcrumbList, ContactPage, ContactPoint, ListItem, Organization |
| /crown-codex-admin-panel/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage, WebSite |
| /crown-codex-agent/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage, WebSite |
| /crown-codex-api-integration/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage, WebSite |
| /crown-codex-backend/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage, WebSite |
| /crown-codex-distributor/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage, WebSite |
| /crown-codex-games/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage |
| /crown-codex-login/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage |
| /crown-codex-official-links/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage |
| /faq/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage, WebSite |
| /industries/ | AboutPage, BreadcrumbList, ContactPoint, ListItem, Organization |
| /missouri-sweepstakes-laws/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage |
| /new-jersey-sweepstakes-laws/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage |
| /new-york-sweepstakes-laws/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage |
| /privacy/ | BreadcrumbList, ContactPoint, ListItem, Organization, WebPage |
| /services/ | AboutPage, BreadcrumbList, ContactPoint, ListItem, Organization |
| /sitemap/ | BreadcrumbList, ContactPoint, ListItem, Organization, WebPage |
| /sweepstakes-laws-by-state/ | Answer, BreadcrumbList, ContactPoint, FAQPage, ListItem, Organization, Question, WebPage |

## Internal links

| URL | Links in (any) | Links in (main content) | Links out | Generic anchors |
|---|---|---|---|---|
| /sitemap/ | 31 | 0 | 31 |  |
| /privacy/ | 31 | 1 | 18 |  |
| /about/ | 31 | 2 | 18 |  |
| /industries/ | 31 | 2 | 19 |  |
| /services/ | 31 | 2 | 19 |  |
| /arizona-sweepstakes-laws/ | 4 | 4 | 23 |  |
| /colorado-sweepstakes-laws/ | 4 | 4 | 23 |  |
| /faq/ | 31 | 4 | 19 |  |
| /missouri-sweepstakes-laws/ | 4 | 4 | 22 |  |
| /new-jersey-sweepstakes-laws/ | 4 | 4 | 22 |  |
| /new-york-sweepstakes-laws/ | 4 | 4 | 20 |  |
| /acebook-to-crown-codex/ | 31 | 7 | 18 |  |
| /blog/what-is-a-sweepstakes-casino/ | 7 | 7 | 24 |  |
| /crown-codex-login/ | 31 | 7 | 19 |  |
| /blog/hold-and-spin-slots/ | 8 | 8 | 23 |  |
| /blog/ | 31 | 8 | 24 |  |
| /blog/slot-bonus-features/ | 8 | 8 | 23 |  |
| /blog/add-website-to-home-screen/ | 9 | 9 | 23 |  |
| /blog/how-crash-games-work/ | 9 | 9 | 23 |  |
| /blog/progressive-jackpots/ | 9 | 9 | 23 |  |
| /california-sweepstakes-laws/ | 9 | 9 | 20 |  |
| /crown-codex-api-integration/ (money) | 31 | 9 | 18 |  |
| /contact/ | 31 | 10 | 18 |  |
| /crown-codex-agent/ (money) | 10 | 10 | 20 |  |
| /crown-codex-official-links/ | 31 | 10 | 19 |  |
| /crown-codex-admin-panel/ (money) | 31 | 11 | 19 |  |
| /crown-codex-games/ | 31 | 11 | 21 |  |
| /sweepstakes-laws-by-state/ | 31 | 12 | 25 |  |
| /buy-crown-codex-credits/ (money) | 31 | 15 | 19 |  |
| /crown-codex-backend/ (money) | 31 | 15 | 19 |  |
| /crown-codex-distributor/ (money) | 31 | 18 | 19 |  |
| / (money) | 31 | 31 | 38 |  |

## Duplicate and thin content

Body text = the <main> element. Shared text = share of 5-word phrases (brand names normalised, so a copied page with the game name swapped still counts) also found on another page. Unique words = words not inside any phrase shared with another page of the 4 sites.

| URL | Words | Unique words | Shared with sibling | Sibling | Shared with other sites | Closest other-site page |
|---|---|---|---|---|---|---|
| /privacy/ | 355 | 0 | 0% |  | 91% | cashfrenzy/privacy/ |
| /sweepstakes-laws-by-state/ | 633 | 68 | 0% |  | 62% | cashfrenzy/sweepstakes-laws-by-state/ |
| /contact/ | 260 | 39 | 27% | /about/ | 30% | cashfrenzy/contact/ |
| /about/ | 482 | 81 | 13% | /contact/ | 27% | cashfrenzy/about/ |
| /services/ | 500 | 70 | 0% |  | 24% | cashfrenzy/services/ |
| /industries/ | 507 | 41 | 0% |  | 22% | cashfrenzy/industries/ |
| /sitemap/ | 219 | 55 | 2% | /faq/ | 21% | cashfrenzy/sitemap/ |
| /new-jersey-sweepstakes-laws/ | 718 | 427 | 21% | /new-york-sweepstakes-laws/ | 14% | cashfrenzy/indiana-sweepstakes-laws/ |
| /arizona-sweepstakes-laws/ | 713 | 496 | 20% | /colorado-sweepstakes-laws/ | 13% | cashfrenzy/illinois-sweepstakes-laws/ |
| /missouri-sweepstakes-laws/ | 824 | 573 | 16% | /colorado-sweepstakes-laws/ | 12% | cashfrenzy/pennsylvania-sweepstakes-laws/ |
| /new-york-sweepstakes-laws/ | 846 | 511 | 18% | /new-jersey-sweepstakes-laws/ | 11% | cashfrenzy/indiana-sweepstakes-laws/ |
| /blog/ | 350 | 132 | 0% |  | 11% | cashfrenzy/blog/ |
| /colorado-sweepstakes-laws/ | 816 | 562 | 17% | /arizona-sweepstakes-laws/ | 11% | cashfrenzy/illinois-sweepstakes-laws/ |
| /california-sweepstakes-laws/ | 918 | 561 | 14% | /new-jersey-sweepstakes-laws/ | 11% | cashfrenzy/indiana-sweepstakes-laws/ |
| /faq/ | 1253 | 17 | 5% | /about/ | 10% | cashfrenzy/faq/ |
| /blog/add-website-to-home-screen/ | 840 | 438 | 13% | /blog/how-crash-games-work/ | 10% | gameroom/gameroom-777-download/ |
| /crown-codex-official-links/ | 668 | 117 | 24% | /crown-codex-games/ | 7% | cashfrenzy/cash-frenzy-official-links/ |
| /blog/progressive-jackpots/ | 808 | 544 | 20% | /blog/hold-and-spin-slots/ | 6% | cashfrenzy/blog/tumble-slots/ |
| /blog/hold-and-spin-slots/ | 859 | 555 | 19% | /blog/progressive-jackpots/ | 6% | cashfrenzy/blog/tumble-slots/ |
| /crown-codex-login/ | 921 | 268 | 14% | /crown-codex-backend/ | 6% | cashfrenzy/cash-frenzy-login/ |
| /blog/slot-bonus-features/ | 876 | 595 | 18% | /blog/hold-and-spin-slots/ | 6% | cashfrenzy/blog/tumble-slots/ |
| /acebook-to-crown-codex/ | 681 | 126 | 28% | /crown-codex-games/ | 5% | cashfrenzy/cash-frenzy-login/ |
| /crown-codex-admin-panel/ | 1073 | 557 | 18% | /buy-crown-codex-credits/ | 5% | cashfrenzy/cash-frenzy-admin-panel/ |
| /blog/how-crash-games-work/ | 987 | 701 | 12% | /blog/hold-and-spin-slots/ | 5% | cashfrenzy/blog/how-to-play-keno/ |
| /crown-codex-api-integration/ | 1155 | 625 | 17% | /crown-codex-backend/ | 5% | cashfrenzy/cash-frenzy-api-integration/ |
| /crown-codex-agent/ | 804 | 335 | 11% | /crown-codex-official-links/ | 5% | cashfrenzy/cash-frenzy-login/ |
| /crown-codex-distributor/ | 1163 | 542 | 17% | /crown-codex-backend/ | 5% | cashfrenzy/cash-frenzy-distributor/ |
| /buy-crown-codex-credits/ | 1026 | 563 | 19% | /crown-codex-admin-panel/ | 5% | cashfrenzy/buy-cash-frenzy-credits/ |
| /crown-codex-games/ | 753 | 122 | 24% | /acebook-to-crown-codex/ | 4% | cashfrenzy/cash-frenzy-games/ |
| /crown-codex-backend/ | 1340 | 759 | 15% | /crown-codex-distributor/ | 4% | cashfrenzy/cash-frenzy-backend/ |
| / | 2610 | 1163 | 0% |  | 3% | cashfrenzy/ |
| /blog/what-is-a-sweepstakes-casino/ | 1286 | 911 | 6% | /blog/hold-and-spin-slots/ | 3% | cashfrenzy/sweepstakes-laws-by-state/ |

## Cannibalisation (queries with 2 or more pages, last 28 days)

| Query | Pages (position, impressions) | Intended page |
|---|---|---|
| crown codex agent and distributor | /crown-codex-distributor/ (13.1, 94); / (14.5, 84); /blog/crown-codex-agent-and-distributor-no-off-chat-loads/ (19, 1); /blog/crown-codex-distributor-agent-first-load-test/ (36.6, 47); /faq/ (39.3, 3); /blog/ (39.7, 60); /crown-codex-backend/ (40.7, 54); /crown-codex-admin-panel/ (42.7, 51); /buy-crown-codex-credits/ (44.7, 53); /blog/crown-codex-distributor-empty-seat-before-agents/ (46.9, 33); /crown-codex-api-integration/ (47.9, 39); /blog/crown-codex-distributor-agent-shift-notes/ (57.3, 7); /privacy/ (83.4, 5); /blog/crown-codex-agent-and-distributor-redeem-queue/ (85, 1); /crown-codex-login/ (86.5, 2) | /crown-codex-distributor/ |
| crown codex agent | /blog/crown-codex-agent-and-distributor-written-rates/ (3, 6); /blog/crown-codex-agent-and-distributor-receipt-folder/ (5, 4); / (23.3, 103); /crown-codex-distributor/ (42.9, 84); /buy-crown-codex-credits/ (47, 1); /faq/ (52.5, 2); /crown-codex-backend/ (60.6, 64); /crown-codex-admin-panel/ (64.6, 51); /blog/ (64.7, 28); /blog/crown-codex-distributor-agent-first-load-test/ (68.0, 53); /crown-codex-agent/ (70.5, 2); /crown-codex-login/ (73.7, 18); /crown-codex-api-integration/ (79.2, 42); /blog/crown-codex-distributor-empty-seat-before-agents/ (79.6, 20); /blog/crown-codex-distributor-agent-shift-notes/ (89.5, 11) | /crown-codex-agent/ |
| crowncodex agent and distributor | / (10.1, 95); /crown-codex-distributor/ (14.0, 78); /crown-codex-backend/ (30.5, 56); /blog/crown-codex-distributor-agent-first-load-test/ (35.7, 47); /crown-codex-admin-panel/ (36.2, 48); /crown-codex-api-integration/ (38.7, 36); /blog/crown-codex-distributor-empty-seat-before-agents/ (39.6, 27); /buy-crown-codex-credits/ (46.2, 40); /blog/ (47.8, 34); /blog/crown-codex-distributor-agent-shift-notes/ (69.7, 3); /privacy/ (77.9, 7); /crown-codex-agent/ (80, 2) | not yet assigned |
| crown codex admin panel | / (10.4, 115); /crown-codex-admin-panel/ (21.3, 74); /crown-codex-backend/ (45.4, 58); /crown-codex-login/ (58, 13); /faq/ (60.3, 11); /crown-codex-distributor/ (67.0, 44); /crown-codex-api-integration/ (71.6, 43); /blog/ (77.6, 34); /blog/crown-codex-distributor-empty-seat-before-agents/ (78.5, 15); /buy-crown-codex-credits/ (85.9, 8); /blog/crown-codex-distributor-agent-shift-notes/ (98, 2); /crown-codex-agent/ (98, 1) | /crown-codex-admin-panel/ |
| crown codex credits | / (25.1, 108); /buy-crown-codex-credits/ (26.4, 94); /blog/crown-codex-agent-and-distributor-morning-float/ (36, 6); /faq/ (39.7, 11); /crown-codex-backend/ (46.5, 64); /crown-codex-distributor/ (54.6, 42); /blog/ (59.4, 51); /blog/buy-crown-codex-credits-confirm-twice/ (64, 1); /crown-codex-admin-panel/ (64.5, 8); /crown-codex-api-integration/ (66.6, 28) | not yet assigned |
| crowncodex distributor | /faq/ (5, 2); / (9.7, 81); /crown-codex-distributor/ (16.3, 68); /crown-codex-admin-panel/ (24.2, 56); /crown-codex-backend/ (24.9, 50); /crown-codex-api-integration/ (25.2, 40); /buy-crown-codex-credits/ (26.4, 50); /blog/ (28.6, 42); /blog/crown-codex-distributor-empty-seat-before-agents/ (42.1, 10); /blog/crown-codex-distributor-agent-first-load-test/ (43, 12) | not yet assigned |
| crowncodex backend | /blog/crown-codex-agent-and-distributor-written-rates/ (8, 1); /crown-codex-backend/ (8.9, 84); /blog/crown-codex-agent-and-distributor-morning-float/ (9, 1); / (11.7, 86); /crown-codex-admin-panel/ (23.1, 53); /crown-codex-api-integration/ (23.3, 39); /crown-codex-games/ (25.5, 2); /crown-codex-distributor/ (31.6, 46); /buy-crown-codex-credits/ (32.6, 46); /blog/ (33.7, 33); /blog/crown-codex-distributor-agent-first-load-test/ (37.7, 10); /blog/crown-codex-distributor-empty-seat-before-agents/ (38.6, 9) | not yet assigned |
| crown codex backend | / (9.8, 98); /crown-codex-backend/ (11.5, 87); /crown-codex-api-integration/ (32, 39); /buy-crown-codex-credits/ (33.5, 30); /crown-codex-admin-panel/ (34.1, 47); /crown-codex-distributor/ (34.1, 43); /blog/ (35.6, 47); /faq/ (38.3, 7); /crown-codex-login/ (52.7, 3); /privacy/ (78.5, 2) | /crown-codex-backend/ |
| crown codex distributor | /blog/crown-codex-agent-and-distributor-written-rates/ (7, 1); / (10.1, 73); /crown-codex-distributor/ (20.9, 61); /faq/ (22.8, 4); /buy-crown-codex-credits/ (31.8, 53); /crown-codex-api-integration/ (32, 39); /crown-codex-admin-panel/ (34.3, 53); /crown-codex-backend/ (36.2, 33); /blog/ (36.7, 43); /blog/crown-codex-distributor-agent-first-load-test/ (39.6, 16); /blog/crown-codex-distributor-empty-seat-before-agents/ (40, 22) | / |
| crown codex api | /crown-codex-login/ (6, 1); /crown-codex-api-integration/ (21.5, 60); / (22.7, 68); /crown-codex-backend/ (37.4, 54); /blog/ (42.0, 52); /crown-codex-distributor/ (42.8, 49); /buy-crown-codex-credits/ (44.4, 37); /crown-codex-admin-panel/ (44.9, 52); /blog/crown-codex-agent-and-distributor-written-rates/ (45.5, 2); /faq/ (50.2, 4); /privacy/ (53, 1) | /crown-codex-api-integration/ |
| crowncodex agent | / (9.6, 54); /crown-codex-backend/ (19.5, 38); /crown-codex-distributor/ (21.8, 37); /crown-codex-admin-panel/ (25.3, 38); /crown-codex-api-integration/ (26.6, 30); /blog/crown-codex-distributor-agent-first-load-test/ (30.1, 41); /buy-crown-codex-credits/ (32.6, 37); /blog/crown-codex-distributor-empty-seat-before-agents/ (33.9, 32); /blog/ (35.7, 38) | not yet assigned |
| crowncodex api | / (18.9, 65); /crown-codex-api-integration/ (19.1, 50); /services/ (25, 1); /industries/ (26, 1); /crown-codex-backend/ (30.8, 47); /crown-codex-distributor/ (33.4, 47); /crown-codex-admin-panel/ (34.7, 45); /blog/ (35.0, 46); /buy-crown-codex-credits/ (40.5, 33); /crown-codex-login/ (42, 2); /privacy/ (53.5, 2); /faq/ (91, 2) | not yet assigned |
| crowncodex admin panel | / (11.7, 74); /crown-codex-admin-panel/ (17.7, 53); /crown-codex-backend/ (26.2, 50); /crown-codex-api-integration/ (32.8, 34); /crown-codex-distributor/ (36.7, 37); /buy-crown-codex-credits/ (38.7, 32); /blog/ (40.9, 33); /blog/crown-codex-distributor-empty-seat-before-agents/ (50.1, 8); /blog/crown-codex-distributor-agent-first-load-test/ (71, 2) | not yet assigned |
| crown codex backend login | /crown-codex-login/ (5.6, 18); / (6.7, 136); /crown-codex-backend/ (10.5, 98); /crown-codex-admin-panel/ (39.2, 30); /buy-crown-codex-credits/ (43, 3); /blog/ (44.7, 3); /crown-codex-api-integration/ (58.3, 14); /crown-codex-distributor/ (66, 12) | not yet assigned |
| crown codex buy credits | / (22.9, 81); /buy-crown-codex-credits/ (23.7, 78); /blog/ (38, 9); /faq/ (42.7, 3); /crown-codex-backend/ (44.4, 55); /crown-codex-distributor/ (47, 44); /crown-codex-admin-panel/ (49.7, 6); /crown-codex-api-integration/ (51.6, 16); /blog/buy-crown-codex-credits-confirm-twice/ (53, 2) | not yet assigned |
| crowncodex backend login | / (3.3, 44); /crown-codex-backend/ (11.0, 42); /crown-codex-admin-panel/ (19.8, 33); /crown-codex-distributor/ (31.5, 25); /blog/crown-codex-agent-and-distributor-morning-float/ (33, 1); /crown-codex-api-integration/ (39.7, 18); /buy-crown-codex-credits/ (40.4, 22); /blog/crown-codex-agent-and-distributor-written-rates/ (42, 1); /blog/ (42.2, 23); /blog/crown-codex-distributor-agent-first-load-test/ (45.3, 21); /blog/crown-codex-distributor-empty-seat-before-agents/ (45.7, 15); /faq/ (71, 3); /blog/crown-codex-distributor-agent-shift-notes/ (87.5, 2) | not yet assigned |
| crowncodex buy credits | / (6.1, 38); /buy-crown-codex-credits/ (8.0, 40); /crown-codex-backend/ (15.5, 25); /crown-codex-admin-panel/ (17.1, 9); /crown-codex-distributor/ (21.2, 35); /crown-codex-api-integration/ (21.3, 19); /blog/ (25.8, 33); /blog/crown-codex-distributor-empty-seat-before-agents/ (29, 1) | not yet assigned |
| crowncodex credits | / (7.8, 38); /buy-crown-codex-credits/ (11.9, 38); /crown-codex-backend/ (13.9, 16); /crown-codex-admin-panel/ (18.4, 16); /crown-codex-distributor/ (22.4, 28); /crown-codex-api-integration/ (22.6, 17); /blog/ (27.4, 25) | not yet assigned |
| crown codex mobi | /crown-codex-admin-panel/ (5, 1); / (7.4, 139) | not yet assigned |
| crowncodex promo | / (42.6, 27); /buy-crown-codex-credits/ (53.9, 35); /crown-codex-backend/ (54.6, 7); /blog/ (56, 22) | not yet assigned |
| crown codex promo | /buy-crown-codex-credits/ (45.0, 35); / (45.6, 9); /blog/ (55.1, 18); /crown-codex-backend/ (78.2, 4) | not yet assigned |
| crown codex casino | / (10.5, 4); /blog/ (45, 1); /crown-codex-backend/ (67, 1) | not yet assigned |
| codex crown | / (7, 1); /crown-codex-backend/ (11, 1) | not yet assigned |

## External links (domains linked from the site)

wa.me (32 pages), t.me (32 pages), facebook.com (32 pages), m.me (32 pages), gamebridgedistributor.com (30 pages), crowncodex.mobi (11 pages), zadkp.crowncodex.mobi (8 pages), sbcamericas.com (6 pages), covers.com (5 pages), casino.org (3 pages), pokernews.com (3 pages), casinobeats.com (3 pages), vegasslotsonline.com (2 pages), gambling.com (2 pages), legalsportsreport.com (2 pages), calmatters.digitaldemocracy.org (2 pages), california.public.law (2 pages), nysenate.gov (2 pages), ag.ny.gov (2 pages), gaming.az.gov (1 pages), gamblingatlas.org (1 pages), deadspin.com (1 pages), support.apple.com (1 pages), macrumors.com (1 pages), ios.gadgethacks.com (1 pages), developer.chrome.com (1 pages), androidauthority.com (1 pages), philippdubach.com (1 pages), effortlessmath.com (1 pages), crustlab.com (1 pages), en.wikipedia.org (1 pages), cdcgaming.com (1 pages), casinos.com (1 pages), kpmg.com (1 pages), thompsoncoburn.com (1 pages), venable.com (1 pages), mgaleg.maryland.gov (1 pages), nj.gov (1 pages), sweepsy.com (1 pages), law.justia.com (1 pages), oag.ca.gov (1 pages), sandiego.gov (1 pages), leg.colorado.gov (1 pages), colorado.public.law (1 pages), rg.org (1 pages), krdo.com (1 pages), completecolorado.com (1 pages), molawyersmedia.com (1 pages), missouriindependent.com (1 pages), ago.mo.gov (1 pages), ky3.com (1 pages), pub.njleg.gov (1 pages), sccgmanagement.com (1 pages), longisland.news12.com (1 pages)

## Google index status (URL Inspection, 2 January 2027)

| URL | Status |
|---|---|

## Sitemap lastmod older than the page's last change

/, /crown-codex-admin-panel/, /crown-codex-backend/, /crown-codex-distributor/, /crown-codex-api-integration/, /faq/, /about/, /contact/, /crown-codex-official-links/, /crown-codex-games/, /acebook-to-crown-codex/, /blog/, /blog/how-crash-games-work/, /blog/hold-and-spin-slots/, /blog/progressive-jackpots/, /blog/slot-bonus-features/, /blog/add-website-to-home-screen/, /privacy/, /crown-codex-login/, /sweepstakes-laws-by-state/, /california-sweepstakes-laws/, /new-york-sweepstakes-laws/, /blog/what-is-a-sweepstakes-casino/, /new-jersey-sweepstakes-laws/, /missouri-sweepstakes-laws/, /arizona-sweepstakes-laws/, /crown-codex-agent/, /colorado-sweepstakes-laws/, /services/, /industries/

## Pages with em or en dashes (rule 3.6)

/ (2), /buy-crown-codex-credits/ (1), /crown-codex-admin-panel/ (1), /crown-codex-api-integration/ (1), /crown-codex-backend/ (1), /crown-codex-distributor/ (1)
