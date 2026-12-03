# Demo GIF — what to record

File: `assets/demo.gif` (≤ 8 MB, ~20–30 s, 1280×720 or similar, readable terminal font ≥ 16 px).

Script:
1. Terminal in a small project with a `landing.md` that has obvious problems (fake "#1 agency", "only 3 spots left",
   analytics without consent, English copy for a German audience).
2. Type: *"Can I send cold e-mails to dentists in Germany? Ask the legal department."*
   Show `council-legal` routing to `legal-de` and the answer citing § 7 UWG with a link and "not legal advice".
3. Type: *"Run a council review of landing.md with council-cro, council-copy and council-legal."*
   Show three agents starting in parallel, then the three `VERDICT: NOT APPROVED` blocks.
4. Optional ending: after fixes, a second round showing `VERDICT: APPROVED`.

After recording, add `![demo](assets/demo.gif)` to the README under the intro paragraph.

Tools: asciinema + agg, or vhs (charmbracelet/vhs). Speed up waiting parts; do not fake output.
