#!/usr/bin/env python3
"""Render assets/demo.gif: a Claude Code terminal session running a three-agent board review.

The agent output is taken (trimmed) from the example in README.md, "What a review looks like".
Requires Pillow and fontTools. Usage: python assets/make_demo.py [out.gif]
"""
from __future__ import annotations

import sys
from pathlib import Path

from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont

OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("demo.gif")

# ---- fonts (JetBrains Mono preferred, DejaVu Sans Mono as fallback for missing glyphs) ----
CANDIDATES = [
    Path.home() / ".local/share/fonts/JetBrainsMono/JetBrainsMono-{w}.ttf",
    Path("/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-{w}.ttf"),
]
DEJAVU = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono{w}.ttf"
SIZE = 15


def pick(weight: str) -> str:
    for c in CANDIDATES:
        p = Path(str(c).format(w=weight))
        if p.exists():
            return str(p)
    return DEJAVU.format(w="-Bold" if weight == "Bold" else "")


REG, BOLD = pick("Regular"), pick("Bold")
F = {"r": ImageFont.truetype(REG, SIZE), "b": ImageFont.truetype(BOLD, SIZE)}
FB = {"r": ImageFont.truetype(DEJAVU.format(w=""), SIZE), "b": ImageFont.truetype(DEJAVU.format(w="-Bold"), SIZE)}
CMAP = set(TTFont(REG).getBestCmap())

# ---- geometry & colours ----
W, H = 880, 652
PAD_X, TOP = 22, 50
CW = round(F["r"].getlength("M"))  # monospace advance
LH = 20
COLS = (W - 2 * PAD_X) // CW

BG = (24, 24, 27)
BAR = (39, 39, 42)
FG = (228, 228, 231)
DIM = (140, 140, 150)
ACCENT = (217, 119, 87)   # Claude orange for the prompt / bullets
AGENT = (125, 160, 255)
RED = (248, 81, 73)
GREEN = (63, 185, 80)
YELLOW = (227, 179, 65)

# A line is a list of (text, colour, weight) segments.
Seg = tuple[str, tuple[int, int, int], str]

COMMAND = "Run a council review of landing.md with council-cro, council-copy and council-legal."
AGENTS = ["council-cro", "council-copy", "council-legal"]

# Reasons, trimmed from README.md. Each item: list of wrapped lines.
REVIEWS = {
    "council-cro": [
        ['1. Unverifiable claims ("#1 agency in Germany", "500+ happy clients") and fake',
         '   scarcity ("3 spots left today") — remove or replace with provable facts.'],
        ["2. No example site or dentist case before payment."],
    ],
    "council-copy": [
        ["1. Copy is in English, but the target market is Germany — needs native German",
         "   copy (route to native-de)."],
        ['2. "#1 agency", "500+ clients", "Only 3 spots left today!" — unverified claims',
         "   and fake urgency that break the calm premium tone."],
    ],
    "council-legal": [
        ['1. Critical: Google Analytics with no consent banner / no "Reject" —',
         "   § 25 TDDDG + GDPR Art. 6: must not load before opt-in."],
        ["2. Critical: no Impressum (§ 5 DDG), no privacy policy (GDPR Art. 13)."],
    ],
}

SPIN = "·✢✳✶✻✽✻✶✳✢"


def wrap(text: str, width: int) -> list[str]:
    words, lines, cur = text.split(" "), [], ""
    for w in words:
        if cur and len(cur) + 1 + len(w) > width:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}" if cur else w
    return lines + [cur]


def draw_line(d: ImageDraw.ImageDraw, x0: int, y: int, segs: list[Seg]) -> None:
    col = 0
    for text, colour, weight in segs:
        for ch in text:
            font = F[weight] if ord(ch) in CMAP else FB[weight]
            d.text((x0 + col * CW, y), ch, font=font, fill=colour)
            col += 1


def frame(lines: list[list[Seg]], cursor: tuple[int, int] | None = None) -> Image.Image:
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 34], fill=BAR)
    for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        d.ellipse([16 + i * 20, 11, 28 + i * 20, 23], fill=c)
    title = "claude — ~/my-site"
    d.text(((W - F["r"].getlength(title)) / 2, 9), title, font=F["r"], fill=DIM)
    for i, segs in enumerate(lines):
        draw_line(d, PAD_X, TOP + i * LH, segs)
    if cursor:
        r, c = cursor
        x, y = PAD_X + c * CW, TOP + r * LH
        d.rectangle([x, y + 2, x + CW - 1, y + LH - 2], fill=FG)
    return img


# ---- timeline ----
frames: list[tuple[Image.Image, int]] = []


def emit(lines, ms, cursor=None):
    frames.append((frame(lines, cursor), ms))


def prompt_box(typed: str) -> tuple[list[list[Seg]], tuple[int, int]]:
    inner = COLS - 4
    body = wrap(typed, inner - 2) if typed else [""]
    rows = [[("╭" + "─" * (COLS - 2) + "╮", DIM, "r")]]
    for i, t in enumerate(body):
        lead = "> " if i == 0 else "  "
        rows.append([("│ ", DIM, "r"), (lead, ACCENT, "b"), (t.ljust(inner - 2), FG, "r"), (" │", DIM, "r")])
    if len(body) < 2:
        rows.append([("│" + " " * (COLS - 2) + "│", DIM, "r")])
    rows.append([("╰" + "─" * (COLS - 2) + "╯", DIM, "r")])
    cur = (len(body), 4 + len(body[-1]))
    return rows, cur


# 1. empty prompt, cursor blinks
for on in (True, False, True):
    rows, cur = prompt_box("")
    emit(rows, 350, cur if on else None)

# 2. typing the command
for i in range(1, len(COMMAND) + 1, 2):
    rows, cur = prompt_box(COMMAND[:i])
    emit(rows, 40, cur)
rows, cur = prompt_box(COMMAND)
emit(rows, 600, cur)

# 3. submitted: the command becomes a history line
history = [[("> ", DIM, "b"), (t, DIM, "r")] if i == 0 else [("  " + t, DIM, "r")]
           for i, t in enumerate(wrap(COMMAND, COLS - 2))]
history.append([])


def tasks(state: dict[str, str], tick: int) -> list[list[Seg]]:
    out = [[("● ", ACCENT, "r"), ("Running 3 agents in parallel", FG, "b")]]
    for i, a in enumerate(AGENTS):
        s = state[a]
        if s == "run":
            mark = [(SPIN[(tick + i * 3) % len(SPIN)] + " ", ACCENT, "r"), ("reviewing landing.md…", DIM, "r")]
        else:
            mark = [("✓ ", GREEN, "r"), ("done", DIM, "r")]
        out.append([("  └ ", DIM, "r"), (a.ljust(15), AGENT, "b")] + mark)
    out.append([])
    return out


state = {a: "run" for a in AGENTS}
finish_at = {"council-cro": 10, "council-copy": 14, "council-legal": 18}
for tick in range(20):
    for a, t in finish_at.items():
        if tick >= t:
            state[a] = "done"
    emit(history + tasks(state, tick), 100)
emit(history + tasks(state, 0), 300)

# 4. stream each review
body: list[list[Seg]] = []
head = history + tasks(state, 0)
CHUNK = 6
for a in AGENTS:
    body.append([("● ", AGENT, "r"), (a, AGENT, "b")])
    emit(head + body, 120)
    body.append([("  VERDICT: ", FG, "b"), ("NOT APPROVED", RED, "b")])
    emit(head + body, 350)
    for item in REVIEWS[a]:
        for line in item:
            text = "  " + line
            for i in range(CHUNK, len(text) + CHUNK, CHUNK):
                emit(head + body + [[(text[:i], FG, "r")]], 40)
            body.append([(text, FG, "r")])
    body.append([])
    emit(head + body, 450)

# 5. summary
summary = [
    [("● ", ACCENT, "r"), ("Board result: ", FG, "b"), ("0 APPROVED", GREEN, "b"), (" · ", DIM, "r"),
     ("3 NOT APPROVED", RED, "b")],
    [("  Next: merge into one plan → one executor applies every fix →", DIM, "r")],
    [("  round 2 only with those who said NOT APPROVED.", DIM, "r")],
]
for n in range(1, len(summary) + 1):
    emit(head + body + summary[:n], 250)
final = head + body + summary
emit(final, 4000)

# sanity: everything fits
assert len(final) * LH + TOP < H - 8, f"too many lines: {len(final)}"
for ln in final:
    assert sum(len(t) for t, _, _ in ln) <= COLS, ln

# ---- write GIF with one shared palette ----
# palette from a strip of key frames (spinner + final), so the orange accent survives
keys = [frames[len(frames) // 4][0], frames[-1][0]]
strip = Image.new("RGB", (W, H * len(keys) + 40))
for i, k in enumerate(keys):
    strip.paste(k, (0, i * H))
sd = ImageDraw.Draw(strip)  # solid swatches keep every theme colour exact
for i, c in enumerate([BG, BAR, FG, DIM, ACCENT, AGENT, RED, GREEN]):
    sd.rectangle([i * 110, H * len(keys), i * 110 + 109, H * len(keys) + 39], fill=c)
pal = strip.quantize(colors=192, method=Image.Quantize.MEDIANCUT)
imgs = [im.quantize(palette=pal, dither=Image.Dither.NONE) for im, _ in frames]
imgs[0].save(OUT, save_all=True, append_images=imgs[1:], duration=[ms for _, ms in frames],
             loop=0, optimize=False, disposal=1)
total = sum(ms for _, ms in frames) / 1000
print(f"{OUT}: {len(frames)} frames, {total:.1f} s, {OUT.stat().st_size / 1e6:.2f} MB, {W}x{H}")
