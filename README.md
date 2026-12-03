# claude-board

**An AI board of directors for your small business — 67 Claude Code subagents that review your work like real departments do and vote `APPROVED` / `NOT APPROVED` against your own checklists.**

Most subagent collections are programmers. This one is the rest of the company: a creative director, UX and conversion leads,
a head of legal with **lawyers for 20 countries** who cite primary sources, **native-speaker editors for 16 languages** who run a blind
"does this sound translated?" test, a video crew for short-form series, and a sales team that researches before it writes.

<!-- DEMO GIF: see assets/README.md for what to record -->
![demo](assets/demo.gif)

---

## What a review looks like

You: *"Run a council review of `landing.md` with council-cro, council-copy and council-legal."*

```text
council-cro
VERDICT: NOT APPROVED
1. Unverifiable claims ("#1 agency in Germany", "500+ happy clients") and fake scarcity ("3 spots left today") —
   remove or replace with provable facts; also a UWG risk.
2. No example site or dentist case before payment; the plan lacks what 49 €/month covers, term, ownership, exclusions.

council-copy
VERDICT: NOT APPROVED
1. Copy is in English, but the target market is Germany — needs native German copy (route to native-de).
2. "#1 agency", "500+ clients", "Only 3 spots left today!" — unverified claims and fake urgency that break the calm premium tone.

council-legal
VERDICT: NOT APPROVED
1. Critical: Google Analytics with no consent banner / no "Reject" — § 25 TDDDG + GDPR Art. 6: must not load before opt-in.
2. Critical: no Impressum (§ 5 DDG), no privacy policy (GDPR Art. 13), no consent line under the contact form.
```

*(Real output from the agents in this repo, trimmed for length.)*

## Install (one command)

```bash
git clone https://github.com/<you>/claude-board && cd claude-board
./install.sh                      # all agents for your user: ~/.claude/agents
# or, inside your project:
/path/to/claude-board/install.sh --project --scaffold --hooks
```

- `--project` installs into `./.claude/agents` instead of `~/.claude/agents`
- `--only board,legal` installs only some departments (`board`, `legal`, `language`, `video`, `sales`)
- `--scaffold` creates `./board/` with `brand.md`, checklists and empty knowledge bases (never overwrites)
- `--hooks` copies the optional guard hooks (see [hooks/](hooks/README.md))

Restart Claude Code or run `/agents` — the roles appear and Claude picks them by their descriptions.

## Convene the board

```text
> Run a council review of the landing page in site/ with council-positioning, council-ux, council-cro,
  council-copy, council-seo, council-qa and council-legal. In parallel. Then merge into one plan.
```

The workflow (details in [docs/how-the-board-works.md](docs/how-the-board-works.md)):

1. **Snapshot** before changes.
2. **Fan out** — the relevant departments review in parallel, each returns VERDICT + Critical / Important / Improvement + conflict risks + "if you do only three things".
3. **Merge** into one plan; resolve conflicts between departments explicitly.
4. **One executor** applies every fix (no two agents editing the same files).
5. **Next round** only with those who said NOT APPROVED.
6. **Final** — everyone once more, plus a summary of disputes and how they were settled.

Fill in `board/brand.md` first: every agent reads it (what you sell, to whom, palette, voice, constraints).
Your checklists in `board/standards/` (S-xx for sites, V-xx for video, D-xx for sales) are the contract — verdicts cite item IDs,
and every rule you approve becomes an item that is checked next time.

## The roles

**Board (17)** — `agents/board/`
| Agent | Reviews |
|---|---|
| council-creative | premium feel, palette, typography, composition, one primary button |
| council-scene | photorealism, light, perspective, AI artefacts in images and frames |
| council-ux | 5-second clarity, phone-first scenarios, tap targets, dead ends |
| council-cro | offer, visible pricing, trust without fake reviews, path to lead/payment |
| council-positioning | Dunford / StoryBrand / JTBD positioning, first-screen noise count |
| council-subscription | subscription & productized-service pages vs. 8–12 market leaders |
| council-copy | clarity, tone, consistency across language versions |
| council-seo | technical & local SEO, hreflang, schema, AI-search visibility |
| council-frontend | Core Web Vitals (LCP < 2.5 s, CLS < 0.1, INP < 200 ms), weight, caching |
| council-qa | WCAG 2.2 AA, keyboard, screen readers, regressions, broken links |
| council-security | headers, forms, SSRF/XSS, secrets, edge functions |
| council-dashboard | Few/Tufte/SRE dashboards: status, freshness, live updates |
| council-instagram | short-form video: hooks, series, covers, safe zones |
| council-photo | honest real-estate retouching, virtual-staging labels |
| council-niche-sites | content-site models that survive Google updates |
| council-adsense | display-ad RPMs, network thresholds, ban risks |
| council-ad-data | search demand, CPC, SERP weakness, market comparison |

**Legal department (23)** — `agents/legal/` — *not legal advice*
`council-legal` (head: routes, merges, decides) · country lawyers `legal-rs` `legal-hr` `legal-ba` `legal-me` `legal-si` `legal-de`
`legal-at` `legal-ch` `legal-pl` `legal-cz` `legal-sk` `legal-it` `legal-es` `legal-fr` `legal-nl` `legal-uk` `legal-us` `legal-ca`
`legal-au` `legal-cis` · cross-cutting `legal-eu` (GDPR, ePrivacy, DSA, AI Act, OSS) and `legal-platforms` (Google, Meta, WhatsApp,
Telegram, Cloudflare, Airbnb/Booking).
They answer from primary sources with links and dates, separate **critical** (fines, bans, lawsuits) from **formalities**, and each
maintains its own knowledge base in `board/knowledge/legal/<code>.md`, so repeated questions get consistent answers.

**Language (17)** — `agents/language/`
`native-en` `native-de` `native-fr` `native-es` `native-es-mx` `native-it` `native-nl` `native-pl` `native-cs` `native-sk` `native-sl`
`native-hr` `native-bs` `native-sr` `native-cnr` `native-ru` — rewrite, don't translate: local terms, formats, address forms, calques,
AI-cliché lists per language, and a blind native test. Plus `seo-editor`: strips AI-isms and filler to zero while keeping SEO keys.

**Video (8)** — `agents/video/`
`video-story` `video-director` `video-editor` `video-sound` `video-type` `video-art` `video-tech` (Remotion) `video-comedy` —
a crew for short vertical documentary/explainer series made with code. Approval bar: *not worse than the best reference*,
and every final cut is watched in full, with and without sound.

**Sales (2)** — `agents/sales/`
`sales-research` builds a dossier before any first contact; `council-sales` drafts messages under one rule:
*don't think "how to sell", think "how does this client earn more with less effort"*. Drafts by default — a human sends.

## Bonus: guard hooks

[`hooks/secret_guard.py`](hooks/secret_guard.py) blocks reading env files, SSH keys, cloud credentials and browser profiles — the
target of prompt injection from web pages and e-mails your agents read. [`hooks/language_guard.py`](hooks/language_guard.py) keeps
subagent briefs in the owner's language. See [hooks/README.md](hooks/README.md).

## Cost

Every agent is a separate context: a ten-reviewer round costs about ten reviews. Start with the 3–4 departments that matter for the change.
Legal and native agents default to `model: sonnet`.

## Disclaimer

The legal agents are AI research assistants, **not lawyers**. Their output is **not legal advice**. Verify anything that matters with a
licensed lawyer in the relevant jurisdiction. Laws change; each answer carries the date its sources were checked.

## Contributing

New countries, languages and roles are welcome — see [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE)
