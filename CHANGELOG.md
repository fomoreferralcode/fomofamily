# Changelog - fomoreferralcode/fomofamily

## 7 December 2026 - Wave-2: four new pages

- New page `/fomo-family-sign-up-bonus/`: no separate sign-up bonus is documented (Help Center 15171268 covers only the 10% invite discount and the 25% referrer share; HF dataset fomofamily/fomo-sign-up-bonus-code10 reaches the same verdict). The page is an honest debunk, not a bonus claim.
- New page `/fomo-family-for-beginners/`: community angle - first hour after sign-up, feed, clans, small first trade, fee-line check, six beginner mistakes.
- New page `/fomo-family-feed/`: follow, trade alerts, thesis posts, leaderboard (Help Center 15171239, 14436869, 14436887). Fomo has no copy trading; copyfomo.com is a third-party bot.
- New page `/fomo-referral-code-after-signup/`: a recorded referrer cannot be removed or changed; support can attach a code only before the first trade and only if no referrer is recorded (Help Center 15171268).
- Index links all four new pages; sitemap 7 to 11 URLs, feed 7 to 11 items, llms.txt and README updated.
- Verification: 0 em dashes, 0 emoji, 0 banned phrases in staging; JSON-LD 9-node graph parses on all 4 pages; `scripts/fomo_family_check.py --check-fees` 16 rows PASS; duplication sweep 0 new sentences over 80 characters.

## 6 December 2026 - Fase 5 (C-2 + E-1 + E-2 + E-3 + C-3)

- C-2 JSON-LD: all 6 spokes grow from the thin 3-node graph (WebPage, BreadcrumbList, FAQPage) to the full 9-node graph, with the Organization, WebSite, SoftwareApplication, WebApplication, Offer, and Dataset nodes copied verbatim from the family index. Dataset rule decided in this batch and applied identically in all three repos: the Dataset node stays on every content page, because it describes the open fee data each page cites, not only the index.
- E-1 mesh: how-to-join now links to the app download guide, the vs page now links to the app APK guide, the referral-program page now links to the hub which-code page, and the index now links to the app download guide. Every family spoke now links to at least one sibling-repo page in its body (vs 0 to 1, referral-program 1 to 2, how-to-join 3 to 4, index 5 to 6).
- E-2 de-duplication: 23 sentences rewritten from the family angle (community, the 25% referrer share, clans), all fee numbers unchanged and re-checked against the fee CSV ($0.90/$0.95/$1.00 on $200, $190 to $211 zone, $250 $1.13, 0.50% to 0.45%, perps about 0.095% per leg). The code-card subline on all 7 pages now reads "Your referrer earns 25% while you save 10%". Identical sentences over 80 characters between the hub and the family fall from 20 to 0 on all pages, and from 15 to 0 on the index pages.
- C-3 hygiene: the self-canonical is removed from 404.html in all three repos (a noindex page gains nothing from a self-canonical, and a canonical to home would send a wrong duplicate signal). The midnight dateModified stamps on all 7 touched pages are set to the real edit time 2026-12-06T17:13:04Z; untouched pages keep their stamps. Feed: the five old items said "Sat, 06 Dec 2026" although 6 December 2026 is a Sunday, corrected to "Sun", and lastBuildDate is updated.
- Verification: 0 em dashes, 0 emoji, 0 banned phrases in staging; JSON-LD parses on all 7 pages with the 9-node graph; `scripts/fomo_family_check.py --check-fees` 16 rows PASS.

## 6 December 2026 - B2-3: two new pages (affiliate program, copy trading)

- New page `/fomo-affiliate-program/`: the affiliate and creator program pays up to 50% of referred trading fees vs 25% standard (Help Center 14478825, updated 20 November 2026), no minimum followers, apply at fomo.family/affiliates, dashboard and dedicated manager, payout rails (Solana inside each trade, EVM collected at most once every 12 hours). Tiers behind the up to 50% rate are not published, so no tier number is stated.
- New page `/does-fomo-have-copy-trading/`: direct answer in the title, Fomo has no copy trading feature (Help Center 15171239). What it has instead: follow plus trade alerts, thesis posts, a live feed, and a leaderboard (Help Center 14436869). Index links both new pages; both are in sitemap.xml, llms.txt, feed.xml, and README.md.
- Fase A CHANGELOG heading corrected: it said "(staging, not yet pushed)" although Fase A is live as ba3de70c. The heading now states the live status.

## 6 December 2026 - D2 trust + consistency (copy error, footer touch, ghost promise, check-fees, nav, Play rating)

- Copy failure is no longer silent: when clipboard.writeText and the execCommand fallback both fail, the code card shows "Copy failed, long-press the code" (all 5 pages). The code card gains the visible .copy-status line the hub already had, plus its CSS.
- Footer links now have 0.625rem vertical padding (about 40px touch target). Nav blur keeps a one-line purpose comment in styles.css.
- Ghost promise removed: the index debunk paragraph no longer says "until the dedicated Wave-3 page is live". The /fomo-family-referral-code/ page stays a Wave-3 item, not this push.
- Nav item 5 (CODE10 hub) removed from the desktop and mobile nav on all 5 pages; the hub link stays in the footer "Elsewhere" list, so the nav now has 4 family items.
- Install step on the index now carries the sourced Google Play figure: 4.6 out of 5 from 9.49K reviews, version 1.108.4, updated 30 November 2026, 1M+ downloads.
- scripts/fomo_family_check.py gains --check-fees, ported from the app checker: it validates every fee-table row in index.html and README.md plus the referrer-share table on the referral-program page (16 rows, PASS; fails on a deliberately wrong $250 row).

## 6 December 2026 - Fase A audit fixes (live as ba3de70c)

- $190 shown as two honest outcomes everywhere it appears: the index fee table now reads "$0.95 or $0.86" (saved "$0.00 or $0.09"), and the fee-band prose on the index, the how-to-join page, and the README now says the Help Center gives two answers at exactly $190 (the $0.95 floor, or the 0.45% rate, $0.86). The "$5 to $47.50" band overlap in the index prose is fixed to "$5 to under $47.50".
- How-to-join Step 4 now follows Help Center article 15171268 verbatim: the mobile app asks for a code at login (paste CODE10 there), a code from the invite link applies on its own after login on the web app, a code can only be applied until the first trade, in-app support can attach a code before the first trade when no referrer is recorded, and a recorded referrer cannot be removed or changed.
- Meta descriptions on all 5 pages trimmed to 147-158 characters, each matching its page content and its JSON-LD description.
- LICENSE added: CC BY 4.0 full text for site content and open data, copied from the CODE10 hub. LICENSE-CODE added: MIT for code (Python CLI, stylesheets), copied from the CODE10 hub. The README license badge now links to LICENSE, and a License section links to both files.
- Fee schedule CSV: the $250 referrer share corrected from 0.2825 to 0.28125 USDC (25% of the unrounded $1.125 fee); two $190 fee-line-check rows added (CODE10 percentage rate $0.86, fixed floor $0.95).
- Fee checker CLI: fixed the duplicated "With CODE10" segment in the Standard Fee line; orders in the 190-211 USDC zone now print the note that the zone is unanswered by the Help Center.
- Help Center slug updated to the final form: supported-blockchains to supported-chains (index, family-vs-app page, llms.txt, README).
- og:locale (en_US) and og:updated_time (2026-12-06T00:00:00Z) added to the 4 spokes; og:locale added to the index (it already had og:updated_time).
- Label fix: "Hub + 4 spokes" corrected to "Index + 4 spokes" (this repo is not the hub).

## 6 December 2026 - UI/UX upgrade + dead-link fix (commit 4b7db010)

- UI/UX upgrade pass aligning the pages with the CODE10 hub template.
- Fixed the dead link on the index page: the referral-code section now links to the hub comparison page (which Fomo referral code gives the most) instead of the not-yet-built `/fomo-family-referral-code/` page.

## 6 December 2026 - Wave-1 (first push)

- Index `/` (What Is Fomo Family? Join With Referral Code CODE10) + 4 spokes: `/how-to-join-fomo-family/`, `/fomo-family-referral-program/`, `/fomo-family-clans/`, `/fomo-family-vs-fomo-app/`.
- Referral-code section inside the index page (not a slug of its own): direct answer CODE10 + Kingston debunk table + link to the hub comparison page. The `/fomo-family-referral-code/` page itself stays in the `fomoreferralcode` hub (Wave-3) per research decision §4.3: one phrase, one home per hostname.
- Open data: fee schedule CSV, family facts JSON (source + check date per fact), quick answers JSON, small family-phrase code registry CSV (CODE10 + false-claim codes), and the `scripts/fomo_family_check.py` checker (fee calculator, $200 check, facts validation, registry audit).
- QR invite bridge on the index code card (inline SVG, opens fomo.family/r/CODE10).
- Meta: robots.txt, sitemap.xml (5 URLs, lastmod 2026-12-06), llms.txt, feed.xml (5 items), 404.html.
- Clan dates verified 6 December 2026 from three independent pages (Kimi, solanalevelup Substack, Yieldo) plus the Help Center Features collection: clans added August 2026, more than 150 clans by early September 2026.
- All facts checked 6 December 2026 against Fomo Help Center articles 15171268, 14436214, 14436558, 15453645 and the Features collection.
- Clans page: added a link to the trade steps on the sibling `fomoapp` repo (`/how-to-trade-on-fomo/`), per the fomoapp research adjudication §4.3 (how-to-trade lives in the `fomoapp` repo, not the hub).
