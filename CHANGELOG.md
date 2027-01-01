# Changelog

All notable changes to this project are listed here. Versions follow [Semantic Versioning](https://semver.org/).

## [0.2.0] - 2027-01-08

### Added
- `scripts/checklist.py`: `lint` checks checklist files (item format, duplicate IDs, mixed prefixes, numbering gaps), `list` prints items (`--auto` / `--manual`), `report` prints a blank PASS/FAIL table for a review round. No dependencies.
- `docs/writing-checklist-items.md`: how to write items a reviewer can pass or fail, and how a mistake becomes an item.

### Changed
- README: link to the checklist script and the new doc.

## [0.1.0] - 2026-12-27

First tagged release. Same content as the initial public version from December 3, 2026, plus README fixes.

### Added
- 67 Claude Code subagents in five departments: board (17), legal (23), language (17), video (8), sales (2).
- Review contract for every reviewer: `VERDICT: APPROVED` or `VERDICT: NOT APPROVED`, numbered findings with location, fix and effort (S/M/L), conflict risks, and an "if you do only three things" summary.
- Project templates (`--scaffold`): `board/brand.md`, `board/decisions.md`, checklists `board/standards/site.md` (S-xx), `video.md` (V-xx), `sales.md` (D-xx), and knowledge-base folders for the legal and language agents.
- `install.sh` with `--project`, `--scaffold`, `--hooks`, `--only <departments>`, `--force` and `--dry-run`.
- Two optional `PreToolUse` hooks: `secret_guard.py` (blocks reads of env files, keys, cloud credentials and browser profiles) and `language_guard.py` (keeps subagent briefs in the owner's language).
- `docs/how-the-board-works.md`: the six-step review round.
- Demo GIF and the script that generates it (`assets/make_demo.py`).

### Changed
- README: clearer header, copy edits, and a notice that this is an unofficial project, not affiliated with Anthropic.

[0.2.0]: https://github.com/Maxfantaser/claude-board/releases/tag/v0.2.0
[0.1.0]: https://github.com/Maxfantaser/claude-board/releases/tag/v0.1.0
