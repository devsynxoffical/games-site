# SEO and technical fixes (Dec 13, 2026)

These changes are in the repository but are **not live** until each site is deployed.
Page text, design, images, `sitemap.xml`, `robots.txt`, `redirects.json` and the Dockerfiles are unchanged.

## vegassweep-site

- `contact/`: meta description shortened from 190 to 149 characters (including the Open Graph and Twitter copies).
- `server.py`: `/index.html` and `/page/index.html` now 301 to the clean folder URL, and `README-DEPLOY.txt` is no longer served.

## cashfrenzy-site

- 10 internal links that pointed at old, redirected blog URLs now point straight at the final URL.
- Home title 65 → 59 characters.
- `cash-frenzy-distributor/`: title 72 → 60, description 196 → 145.
- `cash-frenzy-backend/`: description 164 → 126.
- `cash-frenzy-api-integration/`: description 167 → 147.
- `blog/`: post-card headings changed from `h3` to `h2` so heading levels no longer skip; the look is the same.
- `server.py` replaced (see below).

## gameroom-site

- 901 relative links rewritten to clean root-absolute URLs. 439 of them were wrong: on `/blog/` and on every blog post
  the logo, icons and menu links were broken ("Home" went to `/blog/`, guide links returned 404).
- No link uses `.../index.html` any more, so the duplicate `/page/index.html` URLs stop being created.
- 2 internal links that pointed at a redirected blog URL now point at the final URL.
- `game-room-distributor/`: title 68 → 58, description 192 → 143.
- `blog/`: post-card headings changed from `h3` to `h2`; the look is the same.
- `server.py` replaced (see below).

## crowncodex-site

- 971 relative links rewritten to clean root-absolute URLs. 482 of them were wrong: on `/blog/` and on every blog post
  the logo, icons and menu links were broken, and on `/blog/` the scripts (including live chat) did not load.
- No link uses `.../index.html` any more.
- `blog/`: post-card headings changed from `h3` to `h2`; the look is the same.
- `server.py` replaced (see below).

## New `server.py` (cashfrenzy, gameroom, crowncodex)

Same start command, same `PORT` variable, no new dependencies.

- Kept: `www` → bare-domain 301, `redirects.json` (301 and 410), IndexNow key files, folder URLs.
- New: `/index.html` and `/page/index.html` 301 to the clean URL.
- New: folders without a page return 404 instead of a file listing.
- New: `server.py`, `Dockerfile`, `Procfile`, `runtime.txt`, `README-DEPLOY.txt` and `redirects.json` are no longer downloadable.
- New: gzip for HTML, JS and XML; cache headers (HTML `no-cache`, images and JS one day); a 404 page marked `noindex`.

## Checked locally

- Every sitemap URL returns 200 with the correct canonical.
- No broken internal links or files, and no script errors when every page is loaded in a browser.

## Filler blog removed (cashfrenzy, gameroom, crowncodex)

Each of these sites had 14 blog posts that were 65–76% one repeated sentence. They were removed:

- `blog/` deleted on all three sites: 14 posts each, the blog index and `rss.xml`.
- Every removed URL (and the old slugs that redirected to them) is listed in `redirects.json` as `410`,
  so search engines get "gone" rather than "not found" and drop them quickly.
- The "Latest posts" block, the "Blog" menu link and the RSS `<link>` were removed from the remaining pages.
- `sitemap.xml` now lists the 6 real pages of each site, with `lastmod` set to 2026-12-13.

To bring a blog back later, add real articles under `blog/`, remove the matching `410` lines from
`redirects.json`, and add the pages to `sitemap.xml`.

## Still open

- Keyword targets and new content: see the SEO plan.

## 2026-12-13 — keyword alignment

Target pattern per site: `[Game] distributor`, `[Game] backend`,
`[Game] agent(s) and distributor`, `[Game] credits`, `[Game] API`.
One page owns each phrase (title, H1 and meta description):

| Keyword | Vegas Sweeps | Cash Frenzy | Game Room | Crown Codex |
|---|---|---|---|---|
| distributor | `/become-vegas-sweeps-distributor/` | `/` | `/` | `/` |
| agent and distributor | `/` | `/cash-frenzy-distributor/` | `/game-room-distributor/` | `/crown-codex-distributor/` |
| backend | `/vegas-sweeps-backend-panel/` | `/cash-frenzy-backend/` | `/game-room-backend/` | `/crown-codex-backend/` |
| credits | `/vegas-sweeps-credits-and-points/` (+ `/buy-vegas-sweeps-credits/` for "buy") | `/buy-cash-frenzy-credits/` | `/buy-game-room-credits/` | `/buy-crown-codex-credits/` |
| API | `/vegas-sweeps-api/` | `/cash-frenzy-api-integration/` | `/game-room-api-integration/` | `/crown-codex-api-integration/` |

Changes made for this:

- Crown Codex home: title, H1 and description now lead with "Crown Codex Distributor"
  (was "Crown Codex Agent Login").
- Crown Codex distributor page: title, H1, description and intro now say
  "Crown Codex Agent and Distributor Levels" (no page carried that phrase before).
- Cash Frenzy and Game Room home descriptions now contain the distributor phrase.
- Cash Frenzy API page: description and one heading now say "Cash Frenzy API".
- Game Room API and Vegas Sweeps buy-credits intros name the keyword once.
- Vegas Sweeps home description now says "agent and distributor".
- Vegas Sweeps footer on all pages now links to the credits-and-points page and the
  API page (they had one or two internal links each).
- Removed placeholder `"#"` URLs from the Organization structured data on the
  Cash Frenzy, Game Room and Crown Codex home pages.

No URLs changed.

## 2026-12-14 — keyword page content

- Vegas Sweeps: the three thinnest keyword pages were expanded using facts already
  published elsewhere on the site (9% example rate, 5,000 points = $450, empty demo
  first, prepaid, username only):
  - `/buy-vegas-sweeps-credits/` 195 → 457 words, +3 FAQ
  - `/vegas-sweeps-backend-panel/` 257 → 489 words, +3 FAQ
  - `/become-vegas-sweeps-distributor/` 405 → 538 words, +2 FAQ
  New FAQ entries are also in the FAQPage structured data.
- Vegas Sweeps footer links now name the game ("Vegas Sweeps backend",
  "Buy Vegas Sweeps credits", ...) instead of generic labels.
- Vegas Sweeps `server.py` now gzips HTML, CSS, JS, XML and text (pages were sent
  uncompressed: 73 KB → 15 KB for the buy-credits page).
- Cash Frenzy, Game Room, Crown Codex: generic section headings on the keyword pages
  now name the keyword ("How to start" → "How to become a Crown Codex distributor",
  "Backend questions" → "Game Room backend questions", ...). 12 pages.
- Sitemap `lastmod` updated for the changed pages.

## 2026-12-14 — FAQ hub pages (Cash Frenzy, Game Room, Crown Codex)

- New `/faq/` page on each of the three sites. It collects every question already answered across the site
  (39 / 34 / 39 questions), grouped by keyword: distributor, backend, admin panel, credits, API.
  Each group links to its full guide with a keyword anchor. No new claims: every answer is copied from an existing page.
- Menu link "FAQ" now goes to `/faq/` instead of the home-page anchor.
- `/faq/` added to each `sitemap.xml` (7 URLs per site).
- Home pages: fixed one broken sentence on Crown Codex ("We also run sites for , and .") and one garbled
  sentence with two dead `href="#"` links on Cash Frenzy.

## 2026-12-14 — removed blog URLs now redirect

Search Console showed Google still listing the removed blog posts (positions 2–10 on Game Room), and a searcher
who clicked one landed on a "gone" page. Each removed blog URL in `redirects.json` now sends a permanent redirect
to the real page on the same topic instead of `410`:

- agent / distributor posts → the distributor page
- backend, admin panel and credits posts → the backend, admin panel and buy-credits pages
- `/blog/` → `/faq/`

## 2026-12-15 — full audit follow-up (all four sites)

Audit result: no crawl errors, every page indexable, pages fast on mobile. The gaps were thin or missing
trust pages, text written for search engines, and duplicated sentences. Fixed:

**Vegas Sweeps**
- `/faq/` rebuilt as a hub: 48 questions in 8 groups (was 6 questions), each group linking to its guide.
- `/about/` 50 → 400 words, `/contact/` 50 → 243 words, `/pricing/` 140 → 375 words (more examples at the
  published 9% rate, 5 questions with FAQ structured data). Every fact comes from other pages of the site.
- `/buy-vegas-sweeps-credits/`: 13 sentences that were word-for-word the same as `/vegas-sweeps-credits-and-points/` reworded.
- Footer on all pages links to the official-links page (it had one inbound link) and the FAQ.

**Cash Frenzy, Game Room, Crown Codex**
- New `/about/` and `/contact/` pages on each site (who runs the site, how orders work, what to send first).
  Menu "Contact" and footer "About us / Contact" now open these pages; leftover footer labels without links removed.
- Distributor pages (Cash Frenzy, Game Room) and the Cash Frenzy backend page: removed text addressed to
  search engines ("Searches for … all belong on this URL", "Google and buyers both look for…") and replaced it
  with plain answers. The two distributor pages no longer share that block word for word.
- Home pages: site-name structured data (`WebSite`) added. Cash Frenzy home: stray "aying." fragment removed.

**All four servers**: `X-Content-Type-Options`, `Referrer-Policy` and `Strict-Transport-Security` headers added.

## 2026-12-16 — pages for what people search, and snippets with the rate

Search Console shows people reach the Crown Codex site with "crown codex mobi", "crowncodex.mobi" and
"crown codex 777", and the Vegas clicks come from its official-links and play pages. So:

- **Crown Codex**: new `/crown-codex-official-links/` (player page, agent panel, no download, how to get a login).
- **Cash Frenzy**: new `/cash-frenzy-official-links/` and `/pricing/` (6% promo, 5,000-point minimum).
- **Game Room**: new `/pricing/` (6% rate, 5,000-point minimum).
- Every sentence on the new pages restates something already published on the same site. No dollar examples
  were added on Cash Frenzy or Game Room because those sites do not publish one.
- New pages linked from the footer on every page, the home page, the FAQ and the buy-credits page; added to sitemaps.
- Search snippets now show the published rate: Game Room home and buy-credits, Cash Frenzy home and buy-credits
  (titles on the two buy-credits pages changed too). Crown Codex home description mentions the player and agent links.
- **Vegas**: menu no longer cuts off "Contact" between 1101 and 1319 px wide (Signal and email icons are hidden
  in the header at that width only; both stay in the footer and on the contact page).

## 2026-12-17 — price examples on the rate pages

- Cash Frenzy and Game Room `/pricing/`: price examples at 6% added after the owner confirmed the math
  (5,000 points = $300, 10,000 = $600, 20,000 = $1,200, 50,000 = $3,000), plus one price question.
  Search descriptions now mention the $300 example.

## 2026-12-17 — pages for what people actually type into Google

Google's own search suggestions show people type "vegas sweeps login", "login on web", "agent login",
"admin login", "backend login", "apk download", "sign up", "promo code" and "customer service phone number",
and "gameroom777 login" / "gameroom online sign up". Nothing is suggested for "distributor", "credits" or "api".
So the sites now answer the searches that exist, using only facts already published on each site:

- **Vegas**: new `/vegas-sweeps-login/` (player, web, agent and admin login, sign-up, login not working, 6 questions).
- **Vegas** titles and descriptions rewritten around those searches: backend page ("Backend Login | Admin and
  Agent Panel Guide"), play page ("APK Download for Android & iOS"), promo page ("Promo Code? Our 9% Agent
  Promo, No Code", plus two questions), contact page ("Customer Service Phone & WhatsApp").
- **Game Room**: new `/gameroom-777-login/` (agent login, how players get a login, password safety, 5 questions).
- Both new pages are linked from the footer of every page on their site, from the FAQ / official-links pages,
  and are in the sitemaps.

## 2026-12-17 — sign-up, games and AceBook pages

More pages for searches Google suggests ("vegas sweeps sign up", "crown codex casino", "acebook game"),
again using only facts already published on each site:

- **Vegas**: new `/vegas-sweeps-sign-up/` (player, agent and distributor sign-up steps, account types,
  first message, safety, 6 questions). Linked from the footer on every page, the login page and the play page.
- **Crown Codex**: new `/crown-codex-games/` (65 games: 39 slots, 21 fish rooms, 5 extras, jackpots, daily
  rewards, with screenshots) and `/acebook-to-crown-codex/` (what replaced AceBook, steps for players and for
  agents moving a team). Linked from the footer on every page, the home page, the distributor guide and the
  official-links page.
- Sitemaps updated (Vegas 15 URLs, Crown Codex 12).

## 2026-12-18 — Vegas blog and AI-search (AEO/GEO) setup

- **Vegas blog** at `/blog/` with three posts aimed at searches Google suggests:
  - `/blog/sweepstakes-casino-ban-states/` — trending: the nine states with sweepstakes casino laws (bill, signed, in force), with 13 cited sources.
  - `/blog/how-sweepstakes-games-work/` — the two-coin model, and how agent-run Vegas Sweeps uses credits, agents and distributors.
  - `/blog/what-are-fish-games/` — how fish table games work, skill versus luck, fish games in the Vegas Sweeps lobby.
  Each post opens with a short answer, shows a last-updated date, lists its sources and carries `BlogPosting` and `FAQPage` data.
  Facts about the client come only from the site; outside facts are cited. The ban post says it is not legal advice.
- **All four sites**: new `/llms.txt` (plain summary of each site's published facts and every page, for AI assistants);
  `robots.txt` now names the main AI search crawlers (GPTBot, OAI-SearchBot, ChatGPT-User, ClaudeBot, Claude-SearchBot,
  PerplexityBot, Google-Extended, Applebot-Extended, Bingbot) as allowed.
- Vegas footer links the blog on every page; FAQ links it; sitemap 19 URLs.

## 2026-12-18 — Blogs for Cash Frenzy, Game Room and Crown Codex

- New `/blog/` hub on each of the three sites (Blog JSON-LD), replacing the old `/blog/` → `/faq/` redirect. Old redirected post URLs are unchanged.
- Cash Frenzy: `/blog/how-to-play-keno/` (exact keno odds for 1–10 spots, computed from 20-of-80 combinatorics) and `/blog/fish-game-distributor/` (distributor ladder, from facts already on the site).
- Crown Codex: `/blog/how-crash-games-work/` and `/blog/hold-and-spin-slots/`.
- Game Room: `/blog/skill-games-2026/` (Pennsylvania ruling and enforcement, Virginia veto; 11 sources) and `/blog/sweepstakes-winnings-taxes/` (2026 1099-MISC $2,000 threshold and 90% loss rule; IRS and legal sources).
- Each post: short-answer box, dated byline, FAQ, Sources list, BlogPosting + FAQPage + BreadcrumbList (Home › Blog › Post) JSON-LD, og:type article.
- Footer "Blog" link and guides-list entry on every page; contextual links from the admin panel, distributor and games pages; sitemaps and llms.txt updated.
- Fixed missing files: `icon-512.png` (Organization logo) on all three sites, and the Game Room and Crown Codex share images (`game-room-og.jpg`, `crown-codex-og.jpg`), which were referenced but did not exist.

## 2026-12-18 (round 2) — Six more blog posts

- Game Room: `/blog/how-to-play-bingo/` (75-ball and 90-ball rules; exact chance a line is complete after N calls) and `/blog/how-to-play-blackjack/` (rules, basic strategy table, 3:2 vs 6:5 and soft-17 rule effects, single-deck blackjack chance 4.8%).
- Cash Frenzy: `/blog/slot-rtp-volatility/` and `/blog/tumble-slots/`.
- Crown Codex: `/blog/progressive-jackpots/` and `/blog/slot-bonus-features/`.
- All posts rebuilt so "More from the blog" lists every post; hub titles and descriptions now cover all topics; sitemaps and llms.txt updated; contextual links from the Cash Frenzy home page and the Crown Codex games page.

## 2026-12-18 (round 3) — Four more posts, including two on Vegas

- Vegas: `/blog/install-apk-android-safely/` (per-app install permission, Play Protect, fixes; Vegas APK facts) and `/blog/how-to-become-sweepstakes-distributor/` (site facts: accounts, steps, 9% cost examples). Vegas hub now lists 5 posts; links added from the play-online and become-a-distributor pages.
- Game Room: `/blog/keno-vs-bingo/`. Crown Codex: `/blog/add-website-to-home-screen/` (linked from the official links page).
- Sitemaps, llms.txt and hub JSON-LD updated.

## 2026-12-21 — Daily run 1: two posts and a Cash Frenzy image fix

- Cash Frenzy: new post `/blog/slot-paylines-explained/` (fixed vs adjustable lines, line bet × lines, ways to win with 243 = 3^5 and 1,024 = 4^5). Its two examples are real lobby screenshots: a 9-line slot at 0.05 a line (0.45 a spin) and an "All Ways" slot. Hub, "More from the blog" on every post, sitemap and llms.txt updated; link added from the RTP post.
- Cash Frenzy image fix: the files in `assets/img/fk/cf-*` had been replaced, but alt text, captions, sizes and srcset widths still described the old pictures. For example, "keno board" showed a bonus wheel and "Triple Diamond" showed roulette. All 44 images on 10 pages now have true alt text and real sizes. Captioned pictures were swapped for screenshots that match their text, and the hourly-wheel home slide now shows the wheel.
- Cash Frenzy admin panel: meta description 95 → 157 characters (it was below 110).
- Vegas: new post `/blog/sweepstakes-redemption-explained/` (1x playthrough, common 100 SC cash minimum, one-time ID check, reported payout times, how redeems work through agents on Vegas Sweeps, IRS note marked as not tax advice). Hub now lists 6 posts with their own dates; link added from the "how sweepstakes games work" post.
- Vegas promo page: answers "Vegas Sweeps promo code no deposit" (a live Google suggestion) in the FAQ, the FAQPage markup and the body text. The promo is a price rate for agents, not a no-deposit code.
- Sitemap `lastmod` updated for every changed page.

## 2026-12-22 — Daily run 2 (Game Room)

- New post `/blog/blackjack-insurance/` on gameroom777distributor.com: "Blackjack Insurance Explained: Should You Take It?" (about 1,190 words). It covers when insurance is offered, a worked 10-bet example, house-edge maths computed per deck count (1 deck 5.9%, 6 decks 7.4%, 8 decks 7.5%), even money vs declining (1.04 vs 1.00 units in a six-deck game), card counting, and myths. Its figure is the Game Room blackjack felt (gr-11), which reads "Blackjack pays 3 to 2 / Dealer must draw to 16 and stand on all 17s / Insurance pays 2 to 1". It has a FAQ, Sources and BlogPosting + FAQPage + BreadcrumbList JSON-LD.
- Blog hub, sibling "More from the blog" lists, sitemap and llms.txt updated. The how-to-play-blackjack myth line now links to the new post.
- Admin panel page: the title and H1 no longer promise "float notes", which the page never covered. Now "Game Room Admin Panel | Sub-Agents, Permissions and Logs". Description 108 → 155 characters. Added the FAQ "Where do I log in to the Game Room admin panel?" (HTML + JSON-LD), linking to the login help page.

## 2026-12-22 — Plan Tier A: backend login pages (all four sites)

Based on real US search volumes (OpenSEO): vegas sweeps backend 720/mo, cash frenzy backend 480, gameroom backend 260, plus "backend login" and "agent login" variants. The five original target words (distributor, API, credits, agents and distributor) each get under 10 searches a month.

- Each backend page gets a "Short answer" box (with its CSS) under the intro. It only restates the login facts the page already gives.
- Cash Frenzy backend: title "Cash Frenzy Backend Login | Agent Panel, Loads & Redeems", H1 now "Cash Frenzy Backend Login", new 152-character description.
- Game Room backend: title "Gameroom Backend Login | Game Room 777 Agent Panel" (both spellings), new 155-character description.
- Crown Codex backend: title "Crown Codex Backend Login | Agent Panel & Credits", H1 "Crown Codex Backend Login: agent guide", new description.
- Vegas backend: H1 "Vegas Sweeps backend login and agent panel". The answer box also names the "Vegas Sweep backend" spelling.
- Crown Codex home: description now names backend login and admin panel (the home page has 338 impressions at position 10.1).
- llms.txt and sitemap lastmod updated.

## 2026-12-23 — Daily run 3 (Cash Frenzy): APK and download page

- NEW `/cash-frenzy-apk-download/` — "Cash Frenzy APK Download | Android, iPhone & Browser" for the biggest Cash Frenzy searches outside the brand name (cash frenzy apk 1,900/mo, cash frenzy 777 apk 480, download 590, 777 download 320, app 390).
  - Short answer box; a device table (Android / iPhone / computer / agents); safe Android install steps; the iPhone Home Screen tip; how to tell the free SpinX app-store game apart; spotting fake APKs; the agent "no download" note.
  - 6-question FAQ with FAQPage JSON-LD; BreadcrumbList; cited Sources (Malwarebytes, Android Central, App Store listing, Apple iPhone User Guide).
  - Says plainly that we are a distributor, not the studio, and that we host no APK files. The only game link is the player page the site already publishes (www.cashfrenzy777.com/m).
  - Image: cf-7 (Ultimate Fire Link on a phone), checked against its alt text.
- Links in: the home download box, the backend FAQ ("Is the Cash Frenzy backend an app I download?"), the official-link page FAQ, and the footer of every Cash Frenzy page (guides count 9 → 10).
- `/cash-frenzy-official-links/`: short-answer box for "cash frenzy login" (720/mo) and "cash frenzy online" (1,000/mo); a new FAQ "Is there a Cash Frenzy APK?" (HTML and JSON-LD).
- Sitemap lastmod and llms.txt updated.

## 2026-12-23 — Full fix pass on all four sites (SEO, AEO, GEO, trust, accessibility)

- **AEO, short answers:** a "Short answer" box plus a visible "Updated 23 December 2026" line on 32 money pages that lacked one. Every answer only restates facts already published on that page.
  - Vegas (11): home, become distributor, buy credits, play online, pricing, API, credits and points, login, official links, 9% promo, sign up.
  - Cash Frenzy (6): home, buy credits, admin panel, API, distributor, pricing.
  - Game Room (7): home, buy credits, admin panel, API, distributor, 777 login, pricing.
  - Crown Codex (8): home, buy credits, admin panel, API, distributor, games, official links, AceBook.
- **Vegas home FAQ:** 6 questions as a visible FAQ and FAQPage JSON-LD (the home page had none).
- **Freshness (GEO):** dateModified on a WebPage, AboutPage or ContactPage node on every non-blog page (today for pages changed today, otherwise the last git commit date).
- **Trust:** new `/privacy/` page on all four sites, describing only what the code really does.
  - Cash Frenzy, Game Room, Crown Codex: no cookies, no analytics, the live chat (fields sent to the Gamebridge API chat service, "gbchat" local-storage ID), messaging apps, server logs.
  - Vegas: Google Fonts instead of the chat.
  - The plain-text footer line "PrivacyTermsRefundsCookies" on Cash Frenzy, Game Room and Crown Codex is now real Privacy and Cookies links; Vegas has a footer link. Terms and refund pages need the client's own policy, so they are not invented.
- **Crown Codex CTR rewrites** of titles and descriptions: distributor, buy credits, admin panel, API integration (the pages with impressions and no clicks).
- Capital letter after "Short answer:" in the existing boxes.
- **Accessibility (Lighthouse 92–96 → 100):**
  - Dark text on the WhatsApp-green header button and on Game Room's coloured contact cards.
  - 24 px tap targets for the hero slider dots.
  - Correct width and height on the Cash Frenzy promo image (1600×716).
  - Underlined Vegas footer privacy link.
- **Lighthouse (local, mobile):** performance 92–100, SEO 100, best practices 100.

## 2026-12-24 — Daily run 4 (Crown Codex): login page, credits and API pages strengthened

- New page `/crown-codex-login/` ("Crown Codex Login | Agent Backend & Player Sign-In Links"). It targets "crown codex backend login" (Search Console average position 14.1; the home page ranks 9.4 for it) and "crowncodex backend login". It covers the two login links the site already publishes (agent panel zadkp.crowncodex.mobi, player page www.crowncodex.mobi), first sign-in steps, player logins, password resets by level and login safety. Short answer, visible updated date, 6 FAQs with FAQPage, BreadcrumbList, WebPage with dateModified.
- Linked from the home download box, the backend page FAQ, the official links page, the FAQ page and the footer guide list on every page (guides 10 → 11). Sitemap and llms.txt updated.
- Rank fix: on 23 Dec the FAQ page outranked the dedicated pages for "crown codex credits" and "crown codex api". The FAQ answers now link to `/buy-crown-codex-credits/` and `/crown-codex-api-integration/` with keyword anchors. Each page gets two new questions people search (where and who buys credits; what the API does and how setup works), in both the visible FAQ and FAQPage data.
- Updated date and dateModified refreshed on the edited pages.
- Thursday CTR check: no page has 100+ impressions with CTR under 1% at a position under 15, so no titles changed.

## 2026-12-24 — Game Room push (user request: site not performing)

Diagnosis: Google has indexed the main pages, but its copies of backend, admin panel and credits are from 20–26 Nov, before the later fixes. The home page never said "Gameroom 777" or "Gameroom Online", although the logo says Gameroom Online. No page targeted "game room online". /faq/, /pricing/, /about/ and 5 blog posts are not indexed yet.

- Home: title "Gameroom 777 Distributor | Game Room Agent Backend & Credits"; H1 "Become a Game Room 777 Distributor"; short answer names the spellings; guide grid grows from 5 to 9 cards (Gameroom Online, login, rate, FAQ).
- NEW /gameroom-777-online/: how players get in, lobby table and 5 screenshots checked against captions, download safety note (no app or APK hosted), agent section, 6 FAQs with FAQPage LD.
- /gameroom-777-login/: agent login step by step, sign up through an agent, who-resets-which-password table, sub-agent logins, 3 more FAQs (8 total, LD in sync).
- Footer guide list on all 20 pages adds the online page (count 9 → 10); backend FAQ links it; sitemap and llms.txt updated.

## 2026-12-24 — Cash Frenzy push (user request: same treatment as Game Room)

Diagnosis: 7 pages indexed; official links, APK, FAQ, pricing and contact not indexed; no Search Console positions yet; home title and H1 lacked "777"; 41 keyword-stuffed sentence lead-ins ("Inside Cash Frenzy, …", "Cash Frenzy works like this: …", "For Cash Frenzy agents, …") on 8 pages.

- Removed all 41 stuffed lead-ins (visible text and FAQ JSON-LD changed identically).
- Home: title "Cash Frenzy 777 Distributor | Agent Backend & Credits"; H1 "Cash Frenzy 777 Distributor for agents and distributors"; new "player and agent guides" section (login, games, official link, APK, rate, FAQ).
- NEW /cash-frenzy-login/: two-logins table, agent login steps, player login, not the SpinX Slots Casino app, password reset table, staff safety, 6 FAQs. The agent address is not repeated (open client question).
- NEW /cash-frenzy-games/: lobby table, slots, fish and keno, roulette and table-style games, hourly wheel and jackpots, 9 screenshots checked against captions, 6 FAQs. No game totals (the site's counts disagree; waiting on client).
- Footer guide list on all 21 pages (10 → 12); official links page links both new pages; sitemap and llms.txt updated.

## 2026-12-25 — Daily run (Friday, Vegas Sweeps)

- NEW /vegas-sweeps-download/: official download (m.lasvegassweeps.com), Android APK steps (about 60 MB), iPhone steps (Safari, trust the profile), app vs browser table, install fixes, fake-APK safety, agents need no app, 6 FAQs with FAQPage LD. No APK hosted. "777" wording left out until the client confirms "Vegas Sweeps 777" is the same game. The apk-2/apk-3 store-style images were not used.
- /play-vegas-sweeps-online/: refocused on browser play (title "Play Vegas Sweeps Online | Browser Play, Login & Points", description, lead, short answer). The install steps moved to the download page, so the two pages no longer compete for "download/APK".
- Friday refresh: /blog/sweepstakes-redemption-explained/ (Search Console: "how to redeem sweeps coins", position 33.5): H2 now "How to redeem Sweeps Coins, step by step", new FAQ (visible + LD), updated date, dateModified.
- Links to the download page: footer guide list on all 24 pages, home player box, backend FAQ (visible + LD), official links page, APK safety post. Sitemap and llms.txt updated.

## 2026-12-25 — Keyword pages that dropped, plus other keyword pages (user request)

Search Console (25 Nov – 22 Dec, query × page) showed Google switching between the Crown Codex home page and the dedicated pages for the same keywords (backend: home 11.6 vs backend page 13.8; agent and distributor: home 8.6 vs distributor page 10.8). Each keyword now has one clear page:
- /crown-codex-backend/: title "Crown Codex Backend | Agent Backend Login & Panel Guide", H1 "Crown Codex Backend: agent login and panel guide", new description, new FAQ "How do I log in to the Crown Codex backend?" (visible + LD), updated date.
- /crown-codex-distributor/: title "Crown Codex Agent and Distributor | Levels & How to Start", H1 to match, new description, new FAQ on agent vs distributor (visible + LD), breadcrumb "Agent and Distributor", top menu "Agent & Distributor" on every page, footer and home link text "Crown Codex agent and distributor".
- Admin panel, credits and API pages: H1s now start with the exact keyword ("Crown Codex Admin Panel", "Crown Codex Credits", "Crown Codex API"); the API H1 no longer repeats "agent and distributor". Updated dates.
- Home: guide list link "Crown Codex backend login". Home title unchanged (it holds "crown codex distributor" at 8.7).
- Vegas: "Buy Vegas Sweeps Credits | Prepaid Recharge Steps for Agents" (was "Buying …"); "Vegas Sweeps Distributor | Become an Agent or Distributor"; H1s to match.
- Cash Frenzy: admin panel and API titles/H1s now lead with the keyword ("Cash Frenzy Admin Panel | Helper Logins, Points & Access", "Cash Frenzy API Integration | Auto Sign-Ups & Point Loads").

## 2026-12-25 — Image sections on blog posts and content pages (user request)

- Added a `div.pics` image section: 2 or 3 captioned figures in a responsive grid, or a "tall" pair for phone screenshots, placed mid-article before a content heading. It went on every blog post that had fewer than 2 images and on the login, official-links, APK, FAQ, pricing and about pages that had none or one. 37 pages across the 4 sites.
- Images are each site's own game screenshots, checked against their alt text and captions on contact sheets. No image repeats one already on the same page. Captions describe only what is shown.
- Blog index pages on all 4 sites: every post card now has a thumbnail (the post's own lead image) in a card layout on desktop, stacked on mobile.
- Vegas: the washed-out Octagon Keno screenshot was swapped for brighter shots in the new sections; the FAQ image row sits in the content, not the hero.
- dateModified updated on the changed pages.
- Rule for all future pages and posts: lead image + `.pics` section + blog index thumbnail. It is in plan-progress.md and the daily scheduled task.

## 2026-12-26 — Game Room daily run
- NEW `/gameroom-777-download/` (Gameroom 777 download, Game Room APK, Game Room app). The site publishes no app or download link, so the page says so, hosts and names no file, and explains how players get the game through their agent: home screen steps for iPhone and Android, APK safety checks, fake download warnings, and a note that agents need no download. Lead image plus a phone-screenshot pair, FAQ + FAQPage JSON-LD, BreadcrumbList, WebPage dateModified, cited sources.
- `/game-room-admin-panel/`: new FAQ for the Search Console query "admin room" (visible + JSON-LD), updated date.
- Links to the new page: home guide card, footer guide list (all pages), backend FAQ, Gameroom Online page, login page, admin panel FAQ. Sitemap and llms.txt updated.

## 2026-12-26 (batch 1): state law guides
- Crown Codex: new /california-sweepstakes-laws/ (AB 831 ban), /new-york-sweepstakes-laws/ (Chapter 605 ban), hub /sweepstakes-laws-by-state/. Hub linked from the footer of all pages and from the home download note.
- Game Room: new /texas-sweepstakes-laws/ (grey area online, eight-liner rules), /oklahoma-sweepstakes-laws/ (SB 1589 ban), hub /sweepstakes-laws-by-state/. Hub linked from the footer of all pages and a home card.
- Every legal fact has a cited, dated source; "not legal advice" note, FAQ schema, breadcrumbs, lead image + pics block on each page. Sitemaps and llms.txt updated.

## 2026-12-26 (batch 2): state law guides
- Vegas Sweeps: new /tennessee-sweepstakes-laws/ (SB 2136 ban), /north-carolina-sweepstakes-laws/ (G.S. 14-306.4 machine ban, online grey area), hub /sweepstakes-laws-by-state/. Hub in the footer of all pages and in the home download note.
- Cash Frenzy: new /florida-sweepstakes-laws/ (AG lawsuits, 2013 internet café ban), /indiana-sweepstakes-laws/ (HEA 1052 ban), hub /sweepstakes-laws-by-state/. Hub in the footer of all pages and the home link row.
- Cited, dated sources; not-legal-advice note; FAQ schema; lead image + pics block. Sitemaps and llms.txt updated.

## 2026-12-26 (Game Room audit fixes)
- OpenSEO audit (new account): site ranked for 1 keyword; pages targeted zero-volume terms; 15 of 24 pages "Discovered - currently not indexed".
- Retitled to searched terms: home (Gameroom 777 Online Distributor), /gameroom-777-login/ (Gameroom Login), /gameroom-777-online/ (Play Game Room 777 Online), /gameroom-777-download/ (Gameroom APK).
- New /game-room-games/ (game room games / gameroom games): every lobby game type with real screens, FAQ schema. Linked from home, the online page and every footer.

## 2026-12-26 (searched keywords + trending posts, 3 sites)
- OpenSEO volumes (new account): vegas sweeps 4,400; vegas sweeps backend 720; cash frenzy 777 8,100; cash frenzy login 720; sweepstakes casino no deposit bonus 2,400 (KD 6); what is a sweepstakes casino 390.
- Retitled: Vegas home (Vegas Sweeps Distributor | Login, Download & Agent Credits), Vegas fish post (Fish Table Games), Cash Frenzy home (Cash Frenzy 777 Distributor | Login, APK & Agent Credits).
- "Popular guides" section on the Vegas, Cash Frenzy and Crown Codex home pages, linking the pages Google has not indexed yet.
- New posts: Crown Codex /blog/what-is-a-sweepstakes-casino/, Vegas /blog/sweepstakes-casino-no-deposit-bonus/ (cited, no operator bonus amounts), with blog index cards and links from related pages.

## 2026-12-27 (daily: five state guides chosen by search volume)
- OpenSEO volumes (new1): skill games pennsylvania 390, skill games virginia 210, georgia coam 110, sweepstakes casinos kentucky 70; most "<state> sweepstakes laws" terms ~10/mo.
- New: Game Room /georgia-sweepstakes-laws/ (COAM rules), Vegas /virginia-sweepstakes-laws/ and /kentucky-sweepstakes-laws/, Cash Frenzy /pennsylvania-sweepstakes-laws/, Crown Codex /new-jersey-sweepstakes-laws/. Cited, FAQ schema, lead image + pics block.
- Hubs, home "Popular guides" sections, sitemaps and llms.txt updated. Cash Frenzy sign-up page skipped ("cash frenzy sign up" 10/mo).

## 2026-12-28 (daily: five more state guides)
- OpenSEO volumes (new1): illinois video gaming 170, skill games ohio 70, south carolina sweepstakes 50, louisiana sweepstakes 20; Missouri no data.
- New: Cash Frenzy /ohio-sweepstakes-laws/ and /illinois-sweepstakes-laws/, Vegas /south-carolina-sweepstakes-laws/, Game Room /louisiana-sweepstakes-laws/, Crown Codex /missouri-sweepstakes-laws/. Cited, FAQ schema, lead image + pics block.
- Hubs, sitemaps and llms.txt updated.

## 2026-12-28 (2)
- Game Room Texas page retitled to match real searches: "are game rooms legal in texas" (170/mo) and "eight liners" (140/mo).

## 2026-12-29 (daily run)
- Vegas Sweep: /vegas-sweeps-login/ retitled for "vegas sweeps login" (720/mo) and "lasvegassweeps login"; tall phone-screenshot pair added; new /alabama-sweepstakes-laws/ (14 cited sources), added to the state hub.
- Cash Frenzy: new /michigan-sweepstakes-laws/ (12 cited sources, mostly MGCB releases), added to the state hub.
- Crown Codex: new /arizona-sweepstakes-laws/ (8 cited sources, ADG releases), added to the state hub.
- Game Room: home page "Popular guides" section linking the online, download, games, Texas, Louisiana and Georgia pages and two bingo posts.
- Sitemaps and llms.txt updated. All state pages say they are not legal advice.

## 2026-12-29 (2): Game Room keyword push
- New /fish-table-games-online/ for "online fish table" (390/mo), "fish table game online" (320) and "fish table games" (880): how a round works, the on-screen Auto, Lock and Speed buttons, skill vs luck, 4 cited sources, real Game Room screens. Linked from the home page "Popular guides" and from /game-room-games/.
- Home retitled to lead with "Gameroom777" (18,100/mo) and "Game Room 777" (12,100/mo).

## 2026-12-30 (daily run)
- Crown Codex: new /crown-codex-agent/ for "crown codex agent" / "crowncodex agent" (about 250 impressions a week in GSC spread over 14 pages, best position 21). Restates only site facts; linked from the home page and the agent-and-distributor page. Includes a "Crown Codex APK" answer (browser only, no download).
- Game Room: /blog/skill-games-2026/ retitled "Skill Games Explained: Pennsylvania and Virginia (2026)" for "skill games" (6,600/mo); H1 and blog links updated.
- Vegas: /blog/sweepstakes-redemption-explained/ retitled "How to Redeem Sweeps Coins: Minimums and Wait Times" to match the queries it already shows for ("how to redeem sweeps coins" at 31.8); H1, blog index and links updated.
- Cash Frenzy: /cash-frenzy-official-links/ retitled "Cash Frenzy 777 Online | Official Play Link & Agent Login" for "cash frenzy online" (1,000/mo) and "cash frenzy 777 online" (210/mo).

## 2026-12-31 (Thursday CTR rule)
- Crown Codex home: new title "Crown Codex Backend Login, Admin Panel & Agent Credits" and description naming zadkp.crowncodex.mobi. Reason: 1,652 impressions in 28 days, CTR 0.42%, position 13.2; it ranks 5.2 for "crown codex backend login", 7.9 for "crown codex backend" and 9.9 for "crown codex admin panel". Compare on 14 Jan.
- Cash Frenzy home: "Cash Frenzy 777 Online" card in the popular guides block, linking /cash-frenzy-official-links/.

## 2026-12-31 (2): three state law guides
- Game Room: /arkansas-sweepstakes-laws/ and /new-mexico-sweepstakes-laws/ (cited, dated, from out/states/A.md; UNCONFIRMED items left out). Hub updated; home popular block links Arkansas and New Mexico.
- Crown Codex: /colorado-sweepstakes-laws/ (from out/states/D.md). Hub updated; the "on the way" line removed. All planned state guides are now built.

## 2026-12-31 (3): three blog posts
- Game Room /blog/blackjack-double-down-split/ (cited; linked from how-to-play-blackjack).
- Cash Frenzy /blog/how-to-play-roulette/ (cited).
- Vegas /blog/sweepstakes-casino-id-verification/ (cited; linked from the redemption post).

## 2026-12-31 (4): Services and Industries pages, new menu buttons
- New /services/ (every service with its guide) and /industries/ ("Who we work with") on all four sites, site facts only.
- Menu: Services, Industries and Blog buttons added on every page of all four sites. Cash Frenzy menu label "Become a Distributor" shortened to "Distributor" so the menu fits on one line.

## 2027-01-01: monthly Lighthouse + query refresh
- Lighthouse (mobile, 8 pages): performance 92-100; accessibility, best practices and SEO 100 on every page. No fixes needed.
- Vegas South Carolina page retitled for "south carolina gambling laws"; redemption post H2/FAQ now match "how long do sweepstakes casino redemptions take".
- Crown Codex credits page: FAQ "Is there a Crown Codex promo?" (we publish no promo codes; rate sent privately), for "crown codex promo" searches.

## 2027-01-01 (2): site maps
- New HTML site map page /sitemap/ on all four sites (every page grouped: start here, game guides, state law guides, blog), linked from every page's footer.
- sitemap.xml on all four sites now includes image entries (image sitemap namespace) for each page's own images, and the /sitemap/ page. Same lastmod values as before.

## 2027-01-01 (3): internal linking
- 33 priority-1 body links on all four sites (indexed pages now link to unindexed money pages). Crown Codex home: "Learn more" anchors made descriptive; title and description now target "Crown Codex distributor" so the backend, admin panel and credits pages stop losing to the home page.
- 24 priority-2 links: game guides to their games pages, money pages to the state-law hubs, new Oklahoma (Game Room), Michigan (Cash Frenzy) and Colorado (Crown Codex) cards on the home pages.

## 2027-01-02: Vegas Virginia refresh
- /virginia-sweepstakes-laws/ retitled "Virginia Gambling Laws: Skill Games, Slots and Sweepstakes" (it ranks 3-7 for "virginia gambling laws"). New cited section and FAQ "Are slot machines legal in Virginia?" (only in licensed casinos regulated by the Virginia Lottery Board), 3 new sources, updated date, site map page and sitemap lastmod.

## 2027-01-02 (2): priority-3 internal links
- 11 links: neighbouring state guides linked to each other (Oklahoma to New Mexico, Louisiana to Georgia, Indiana to Illinois, Ohio to Michigan, North Carolina to South Carolina, California to Arizona, Arizona to Colorado), the Game Room law hub to the winnings-taxes post, keno to roulette, the Vegas sign-up page to the ID-check post, and the Vegas backend page to the login page.

## 2027-01-02 (3): owner brief Day 0 and approved decisions
- Owner brief saved as seo-ops/PROMPT.md; Day 0 audit, plans, keyword maps and change logs per site in seo-ops/<site>/. Approved owner decisions recorded in each plan.md.
- All 4 sites: /privacy/ set to noindex, follow and removed from sitemap.xml; sitemap lastmod now matches each page's last real edit.
- Vegas Sweeps: heading font no longer blocks rendering (all 36 pages); /become-vegas-sweeps-distributor/ new title and meta; promo, pricing and the distributor post link to /buy-vegas-sweeps-credits/ with the anchor "buy Vegas Sweeps credits".
- Cash Frenzy: main menu shows "Game guides" and "State laws" on all 32 pages; dashes removed on the apk download page and the FAQ.
- Crown Codex: /crown-codex-api-integration/ gets the keyword up front, a manual vs API table and Service schema; /services/, /industries/ and /crown-codex-official-links/ link to it.
- Game Room: dash removed on /buy-game-room-credits/.
- Footer toggle icon on every page uses a minus sign instead of an en dash.
- Deployed at ef69124 on all 4 services (SUCCESS). IndexNow sent for the changed URLs (200 on all 4 hosts); sitemaps resubmitted in Search Console (204). No Indexing API (owner rule).
