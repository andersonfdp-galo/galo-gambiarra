#!/usr/bin/env python3
"""Builds the README demo GIFs by RUNNING the quickstart commands and drawing their real output.

Nothing on the terminal part of the screen is typed by hand: each command runs in
prototype/knowledge-estate and its full output and exit code are drawn as printed
(long lines wrap). Only the caption bar and the two title cards are ours.

Needs Pillow (a drawing library; the prototypes themselves need only the standard library):
    pip install pillow && python3 docs/media/make_demo_gif.py
"""
import os, subprocess, sys, textwrap
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
CWD = HERE.parent.parent / "prototype" / "knowledge-estate"
W, H, PAD, BAR = 960, 600, 22, 64
BG, INK, DIM, OK, BAD, WARN, CAP = "#111317", "#e6e8ec", "#8b92a0", "#4ade80", "#f87171", "#fbbf24", "#c2410c"
G = "examples/gardener"
COMMANDS = [
    f"python3 estate.py render {G}/original.json",
    f"python3 estate.py compare {G}/original.json {G}/recovered/failures-erased.json",
    f"python3 estate.py compare {G}/original.json {G}/recovered/terms-loosened.json",
    f"python3 estate.py compare {G}/original.json {G}/recovered/reworded.json",
]
TEXT = {
    "en": {
        "open": ["What gets lost when knowledge is copied?", "A fictional gardener. One record. Three altered copies."],
        "caps": ["What he knows, how sure he is, what failed, what he does not know, his terms.",
                 "This copy kept the conclusion and lost two of his attempts. Caught.",
                 "This copy opened his knowledge to everyone and allowed model training. Caught.",
                 "Only the wording changed. The checker does not judge meaning: the person must."],
        "close": ["Python standard library. No account, no API key.", "github.com/andersonfdp-galo/galo-gambiarra"],
    },
    "pt-BR": {
        "open": ["O que se perde quando um conhecimento é copiado?", "Um jardineiro fictício. Um registro. Três cópias alteradas."],
        "caps": ["O que ele sabe, com que certeza, o que falhou, o que não sabe, os termos dele.",
                 "Esta cópia manteve a conclusão e perdeu duas tentativas dele. Detectado.",
                 "Esta cópia abriu o saber dele a todos e liberou o treino de modelos. Detectado.",
                 "Só o texto mudou. O verificador não julga o sentido: quem julga é a pessoa."],
        "close": ["Só Python padrão. Sem conta, sem chave de API.", "github.com/andersonfdp-galo/galo-gambiarra"],
    },
}


def font(size, bold=False):
    for path, index in (("/System/Library/Fonts/Menlo.ttc", 1 if bold else 0),
                        ("/usr/share/fonts/truetype/dejavu/DejaVuSansMono%s.ttf" % ("-Bold" if bold else ""), 0)):
        if os.path.exists(path):
            return ImageFont.truetype(path, size, index=index)
    sys.exit("no monospace font found")


MONO, SMALL, BIG = font(15), font(17, True), font(28, True)
COLS = int((W - 2 * PAD) / MONO.getlength("M"))


def run(cmd):
    """The command's real output (stdout then stderr) and exit code."""
    args = [sys.executable, "-B"] + cmd.split()[1:]
    p = subprocess.run(args, cwd=CWD, capture_output=True, text=True)
    return (p.stdout + p.stderr).rstrip("\n").split("\n"), p.returncode


def colour(line):
    return BAD if line.startswith("FAIL") else WARN if line.startswith("REVIEW") else INK


def screen(lines, caption):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    y = PAD
    for text, col in lines:
        for part in textwrap.wrap(text, COLS, subsequent_indent="  ", break_on_hyphens=False) or [""]:
            if y + 20 > H - BAR:
                sys.exit("output does not fit the screen; nothing is cut silently")
            d.text((PAD, y), part, font=MONO, fill=col)
            y += 20
    if caption:
        d.rectangle([0, H - BAR, W, H], fill=CAP)
        if SMALL.getlength(caption) > W - 2 * PAD:
            sys.exit(f"caption too long: {caption}")
        d.text((PAD, H - BAR / 2), caption, font=SMALL, fill="white", anchor="lm")
    return im


def card(title, sub):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    if BIG.getlength(title) > W - 2 * PAD:
        sys.exit(f"title too long: {title}")
    d.text((W / 2, H / 2 - 24), title, font=BIG, fill=INK, anchor="mm")
    d.text((W / 2, H / 2 + 26), sub, font=SMALL, fill=WARN, anchor="mm")
    return im


def build(lang, results):
    t, frames = TEXT[lang], []
    frames.append((card(*t["open"]), 2800))
    for i, (cmd, (out, code)) in enumerate(zip(COMMANDS, results)):
        for end in range(8, len(cmd), 14):
            frames.append((screen([("$ " + cmd[:end], OK)], None), 60))
        lines = [("$ " + cmd, OK)]
        frames.append((screen(lines, None), 350))
        lines += [(o, colour(o)) for o in out] + [("", INK), (f"[exit code {code}]", DIM)]
        frames.append((screen(lines, t["caps"][i]), 9500 if i == 0 else 6000))
    frames.append((card(*t["close"]), 3500))
    pal = Image.new("RGB", (W, H * 3))
    for k, n in enumerate((0, -2, len(frames) // 2)):
        pal.paste(frames[n][0], (0, H * k))
    for k, c in enumerate((BG, INK, DIM, OK, BAD, WARN, CAP, "#ffffff")):
        pal.paste(c, (k * 60, 0, k * 60 + 60, 60))
    pal = pal.quantize(48)
    ims = [f.quantize(palette=pal, dither=Image.Dither.NONE) for f, _ in frames]
    dest = HERE / f"try-it.{lang}.gif"
    ims[0].save(dest, save_all=True, append_images=ims[1:], duration=[ms for _, ms in frames], loop=0, optimize=False)
    print(dest.name, f"{dest.stat().st_size / 1024:.0f} KB", f"{sum(ms for _, ms in frames) / 1000:.1f} s", len(frames), "frames")


if __name__ == "__main__":
    results = [run(c) for c in COMMANDS]
    if [code for _, code in results] != [0, 1, 1, 3]:
        sys.exit("unexpected exit codes: the demo no longer shows what it says")
    for lang in TEXT:
        build(lang, results)
