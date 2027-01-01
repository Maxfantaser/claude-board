# Writing checklist items

The agents enforce your checklists; the checklists are what you own. This page is about writing items that a reviewer
can actually pass or fail.

## The line format

```
- [S-14] (auto) Analytics and marketing cookies load only after consent; "Reject" is as visible as "Accept".
```

- **ID** — a prefix per file (`S` site, `V` video, `D` sales, or your own) and a number. Verdicts cite it: "S-14: GA loads before consent".
- **(auto)** — a script or headless browser can check it. **(manual)** — it needs eyes or judgement.
- **Text** — one observable condition, with a number where a number exists.

Check the format with `python3 /path/to/claude-board/scripts/checklist.py lint board/standards/*.md` (run it in your project). It catches typos in IDs and tags,
duplicate IDs and mixed prefixes.

## What makes a good item

| Weak | Better |
|---|---|
| The site is fast | LCP < 2.5 s on a throttled 4G phone, CLS < 0.1 |
| Good accessibility | Text contrast ≥ 4.5:1; visible focus; full keyboard access |
| Honest reviews | Reviews are real (name + initial); no invented numbers or client logos |
| Check it on mobile | Checked at 390×844 and 360×740 with real taps, not only screenshots |

A reviewer can argue with "fast". It can't argue with "2.5 s".

## Where items come from

Most good items come from a mistake that already happened once:

1. Something ships broken, or a reviewer finds a problem you had not thought of.
2. Write down the cause in one line in `board/decisions.md` (date, topic, decision, who decided).
3. Turn it into an item in the right `standards/*.md` file, with the next free number.
4. From now on every review checks it. The mistake becomes a check.

Rules for numbering:

- Never reuse the number of a deleted item. Old reports cite it, and a reused number would mean something else.
  `lint` shows gaps as warnings so you can see them.
- Don't renumber to close gaps.
- If a rule changes, edit the item text and add a line to `decisions.md`.

## Keep it short

An item that nobody checks is worse than no item: it makes the verdict look stricter than it is. If a list grows past what
a reviewer can go through in one pass, split it by area (a section per reviewer) rather than adding more sentences to each item.

## Report template

`python3 /path/to/claude-board/scripts/checklist.py report board/standards/site.md > report.md` prints a table with every item, an empty
Result column (PASS / FAIL / N/A) and an Evidence column. Attach it to a review round so "APPROVED" shows what was checked.
