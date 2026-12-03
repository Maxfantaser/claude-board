# Demo GIF

`assets/demo.gif` is rendered by [`make_demo.py`](make_demo.py) (Python + Pillow + fontTools):
a Claude Code terminal running `council-cro`, `council-copy` and `council-legal` on a test `landing.md`.
The agent text is the trimmed example from the main README ("What a review looks like").

Regenerate: `python assets/make_demo.py` (uses JetBrains Mono if installed, otherwise DejaVu Sans Mono).

Ideas for a longer recording (optional, not done yet):
- Ask the legal department: *"Can I send cold e-mails to dentists in Germany?"* — `council-legal` routes to `legal-de`,
  the answer cites § 7 UWG with a link and "not legal advice".
- After fixes, a second round showing `VERDICT: APPROVED`.
