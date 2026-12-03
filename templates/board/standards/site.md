# Website standard (checklist S-xx)

This is the checklist your board reviews websites, landing pages and demos against.
Board agents cite these IDs in their verdicts; `VERDICT: APPROVED` means every item in the reviewer's area passes.
Edit freely — this is YOUR standard. `(auto)` = can be checked by a script or headless browser, `(manual)` = needs eyes.

## 1. Phone first
- [S-01] (manual) Built and checked at 390×844 and 360×740 first, then landscape phone (844×390, 780×360), 768, 1024, 1440, 1920.
- [S-02] (auto) No horizontal overflow at 320–1920 px; nothing hides under a sticky header in landscape.
- [S-03] (auto) Tap targets ≥ 44 px (≥ 24 px for small icons); the on-screen keyboard does not break forms.
- [S-04] (manual) Checked with real taps in a browser, not only screenshots.

## 2. Languages
- [S-05] (auto) Each language is a separate URL with `hreflang` and a correct `lang` attribute; switching language keeps the page.
- [S-06] (auto) No untranslated keys, empty strings or another language mixed into a page.
- [S-07] (manual) Every language version passes the native editor's blind test (`native-<code>`: "would a native suspect a translation?" — no).

## 3. Design and brand
- [S-08] (manual) One primary button per screen; everything else is outline or link.
- [S-09] (manual) Palette, fonts and tone follow `board/brand.md`; no screaming colours, fake urgency, needless icons, visual noise.
- [S-10] (manual) The site is unique: references were collected before design; it does not look like a template.
- [S-11] (manual) The first screen answers in 5 seconds: what it is, for whom, what to do next.

## 4. Honesty and law
- [S-12] (manual) No invented results, numbers, reviews or client logos. Reviews are real (name + initial).
- [S-13] (auto) Privacy policy exists in every site language and matches what the site actually does.
- [S-14] (auto) Analytics and marketing cookies load only after consent; "Reject" is as visible as "Accept" and removes those cookies.
- [S-15] (auto) Every form has a consent line linking to the policy, a honeypot and a rate limit.
- [S-16] (auto) Demos / concepts of someone else's business: `noindex, nofollow` + `X-Robots-Tag`, `Disallow: /`, a visible
  "Demo concept — not the company's official site" note, no third-party logos or photos in public.
- [S-17] (manual) Prices and terms are honest: what is included, what is not, currency, taxes, renewal and cancellation.

## 5. Security
- [S-18] (auto) Headers: HSTS (includeSubDomains), CSP, X-Content-Type-Options, Referrer-Policy, frame-ancestors.
- [S-19] (auto) Forms and functions: Origin check, body-size limit, rate limit; secrets only in environment variables, never in code.
- [S-20] (auto) Staging / preview domains are `noindex`; `www` redirects to the main host (or the reverse), one canonical host.

## 6. SEO and AI search
- [S-21] (auto) Title 30–60 characters, description 120–160, one H1, logical H2s, canonical on every page.
- [S-22] (auto) Main text is in HTML (visible without JavaScript), not in images.
- [S-23] (auto) Valid schema.org without invented data; sitemap.xml and robots.txt correct.
- [S-24] (manual) No batches of near-identical pages (scaled content abuse risk); each page has its own value.

## 7. Speed and reliability
- [S-25] (auto) LCP < 2.5 s on a throttled 4G phone, CLS < 0.1, INP < 200 ms.
- [S-26] (auto) Zero console errors; works with storage blocked and on a poor connection.
- [S-27] (auto) Images in modern formats, sized to their slots, lazy below the fold.

## 8. Accessibility
- [S-28] (auto) Text contrast ≥ 4.5:1 (3:1 for large text and UI); visible focus; full keyboard access.
- [S-29] (auto) Form fields labelled; errors announced; `prefers-reduced-motion` respected.
- [S-30] (auto) All links alive (internal and external).

## 9. Release
- [S-31] (manual) A backup / tag exists before the change; one person applies all fixes from the board round.
- [S-32] (manual) After deploy, the live site is re-checked on a phone viewport (not just the build).
