# How the board works

The board is a set of Claude Code subagents that behave like the departments of a small company: a creative director, a UX lead,
a conversion strategist, a security engineer, a head of legal with lawyers per country, native-speaker editors, a video crew and sales.
Each one reviews work against **your** checklists and returns a verdict.

## 1. The contract: checklists, not opinions

Every reviewer ends with one of two lines:

```
VERDICT: APPROVED
VERDICT: NOT APPROVED
```

APPROVED means: no Critical and no Important findings in that reviewer's area, and every relevant checklist item passes.
Checklists live in your project (created by `./install.sh --project --scaffold`):

| File | Prefix | Used by |
|---|---|---|
| `board/standards/site.md` | S-xx | creative, ux, cro, copy, seo, frontend, qa, security, legal, positioning, subscription |
| `board/standards/video.md` | V-xx | video-*, council-instagram, council-scene |
| `board/standards/sales.md` | D-xx | council-sales, sales-research |

Findings cite item IDs ("S-14: analytics loads before consent"). This turns taste arguments into a checklist pass/fail — and when you approve
a new rule, you add it as an item so every future review enforces it.

`board/brand.md` holds the context every agent reads first: what you sell, to whom, palette, voice, constraints ("no discounts", "no owner photo").

## 2. Report format (all reviewers)

1. **VERDICT**
2. **Findings** — Critical / Important / Improvement. Each: what, where (file:line, screen, timecode), how to fix, effort S/M/L.
3. **Conflict risks** — which other departments a fix may affect (a bigger button touches design; a new library touches performance;
   new copy touches legal).
4. **If you do only three things.**

## 3. A council review round

```
1. Snapshot          git tag / backup before any change
2. Fan out           ask the relevant departments IN PARALLEL, each with the same short brief
3. Merge             one combined plan; resolve conflicts between departments explicitly
4. One executor      a single agent (or you) applies all fixes — never several agents editing the same files
5. Next round        only the departments that said NOT APPROVED, with "what changed and why"
6. Final             everyone once more; summary: what was done, which disputes, how they were resolved
```

Typical line-ups:

- **Landing page before launch:** council-positioning, council-creative, council-ux, council-cro, council-copy, council-seo,
  council-frontend, council-qa, council-security, council-legal (+ `native-<code>` per language).
- **Short video series:** video-story, video-director, video-editor, video-sound, video-type, video-art, video-tech, council-instagram,
  council-legal (rights to images, music, real people).
- **First contact with a prospect:** sales-research (dossier) → council-sales (draft) → legal-<country> (anti-spam) → native-<code>.
- **Ad-funded content site:** council-niche-sites, council-ad-data, council-adsense, council-seo, legal-platforms.

The approval bar for video and design is *"not worse than the best reference in this discipline"*, not *"better than the previous version"*.

## 4. The legal department

- `council-legal` is the head: it routes the question to `legal-<code>` (20 countries/regions), `legal-eu` and `legal-platforms`,
  merges the answers and decides.
- **Critical vs not critical** is the core rule. Critical (fine, ban, lawsuit, harm to a customer) is fixed immediately.
  A formality with no real risk at your scale is skipped or parked under "Later". Lawyers do not stall the work for perfection.
- Every rule is cited from a **primary source** (official gazette, regulator, EUR-Lex) with a link and the date checked.
  Secondary sources are marked "(verify)".
- Each lawyer **maintains its own knowledge base** `board/knowledge/legal/<code>.md` (Norms / Practice / Project decisions / Later)
  and logs decisions in `board/knowledge/legal/decisions.md`. A repeated question is answered from the log, so the department gets
  faster and more consistent over time.
- Curriculum: modules 0–7 in `board/knowledge/legal/README.md` (data and cookies, e-commerce and imprint, advertising and anti-spam,
  copyright and demos, taxes for foreign sellers, industry rules, practice and disputes).
- The human is asked only about money, signatures and documents only they have.
- **Not legal advice.** Every answer ends with a reminder to verify with a licensed lawyer.

## 5. Native editors

`native-<code>` editors do not translate — they rewrite as a local would, with local terms, formats, currency, address forms and search
phrasing. Each ends with a **blind test**: *"Would a native reader suspect a translation or a machine? Yes/no — where exactly?"*
Until the answer is "no", the verdict is NEEDS WORK. New clichés they find go into `board/knowledge/language/<code>.md`.

## 6. Safety rules built into every agent

- Review only by default; files change only when the task says "apply it".
- Nothing is sent on the owner's behalf; outreach is a draft unless you explicitly set up otherwise.
- No reading or printing of secrets. Optional hook `hooks/secret_guard.py` enforces this mechanically and blocks prompt-injection
  attempts from web pages and e-mails.
- No invented numbers, reviews, laws or company details.

## 7. Cost control

Each agent is a separate context. A full round with ten reviewers costs roughly ten times one review. Start with the 3–4 departments that
matter for the change; widen the round only when needed. Legal and native agents default to the `sonnet` model; change the `model:` line
in a file if you prefer otherwise.
