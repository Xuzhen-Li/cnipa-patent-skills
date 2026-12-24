#!/usr/bin/env python3
"""Small Pillow helpers for bilingual teaching schematics (schematic only, no data).

Fonts: Noto Sans CJK SC and DejaVu Sans Mono, as installed on most Linux systems.
"""
import os
from PIL import Image, ImageDraw, ImageFont

REG = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
MONO_B = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

INK = "#1F2933"
MUTED = "#52606D"
LINE = "#7B8794"
PAL = {
    "blue":   ("#E3F0FB", "#2B6CB0"),
    "teal":   ("#DDF3EF", "#1F7A6B"),
    "orange": ("#FDEBD9", "#C05621"),
    "purple": ("#ECE6F8", "#6B46C1"),
    "green":  ("#E2F3E4", "#2F855A"),
    "red":    ("#FBE3E3", "#C53030"),
    "yellow": ("#FFF6D6", "#B7791F"),
    "gray":   ("#EEF1F4", "#52606D"),
    "white":  ("#FFFFFF", "#7B8794"),
}

_fonts = {}


def font(size, bold=False, mono=False):
    key = (size, bold, mono)
    if key not in _fonts:
        if mono:
            _fonts[key] = ImageFont.truetype(MONO_B if bold else MONO, size)
        else:
            _fonts[key] = ImageFont.truetype(BOLD if bold else REG, size, index=2)  # SC face
    return _fonts[key]


def _is_cjk(ch):
    o = ord(ch)
    return (0x2E80 <= o <= 0x9FFF) or (0xF900 <= o <= 0xFAFF) or (0xFF00 <= o <= 0xFFEF) or (0x3000 <= o <= 0x303F)


def _tokens(s):
    """Split into wrappable tokens: each CJK char alone, each Latin word together."""
    toks, cur = [], ""
    for ch in s:
        if _is_cjk(ch):
            if cur:
                toks.append(cur)
                cur = ""
            toks.append(ch)
        elif ch == " ":
            if cur:
                toks.append(cur)
                cur = ""
            toks.append(" ")
        else:
            cur += ch
    if cur:
        toks.append(cur)
    return toks


class Canvas:
    def __init__(self, w, h, title, subtitle=None, footer=None):
        self.w, self.h = w, h
        self.img = Image.new("RGB", (w, h), "#FFFFFF")
        self.d = ImageDraw.Draw(self.img)
        self.d.text((60, 38), title, font=font(46, True), fill=INK)
        if subtitle:
            self.d.text((60, 104), subtitle, font=font(27), fill=MUTED)
        if footer:
            f = font(22)
            tw = self.d.textlength(footer, font=f)
            self.d.text((w - 60 - tw, h - 46), footer, font=f, fill=MUTED)
        self.d.line((60, h - 60, w - 60, h - 60), fill="#D9E2EC", width=2)

    # ---- text ----
    def wrap(self, text, f, maxw):
        out = []
        for para in text.split("\n"):
            line = ""
            for tok in _tokens(para):
                if tok == " " and not line:
                    continue
                trial = line + tok
                if self.d.textlength(trial.rstrip(), font=f) <= maxw or not line:
                    line = trial
                else:
                    out.append(line.rstrip())
                    line = "" if tok == " " else tok
            out.append(line.rstrip())
        return out

    def text(self, x, y, s, size=26, bold=False, fill=INK, mono=False, anchor="la"):
        self.d.text((x, y), s, font=font(size, bold, mono), fill=fill, anchor=anchor)

    def block(self, x, y, s, maxw, size=26, bold=False, fill=INK, align="left", lh=1.36, mono=False):
        f = font(size, bold, mono)
        lines = self.wrap(s, f, maxw)
        step = int(size * lh)
        for i, ln in enumerate(lines):
            if align == "center":
                self.d.text((x + maxw / 2, y + i * step), ln, font=f, fill=fill, anchor="ma")
            else:
                self.d.text((x, y + i * step), ln, font=f, fill=fill)
        return y + len(lines) * step

    # ---- shapes ----
    def box(self, x, y, w, h, color="blue", radius=18, width=3, fill=None, outline=None):
        f, o = PAL[color]
        self.d.rounded_rectangle((x, y, x + w, y + h), radius=radius, fill=fill or f,
                                 outline=outline or o, width=width)

    def card(self, x, y, w, h, head_en, head_zh=None, lines=None, color="blue",
             hsize=28, lsize=22, mono=False, pad=20, center=False):
        """Card with an English heading, an optional Chinese heading, and body lines.
        Each body line is a tuple (text,) or a string; lines are drawn as given,
        wrapped to the card width."""
        self.box(x, y, w, h, color)
        _, o = PAL[color]
        yy = y + pad - 4
        if center:
            for hl in head_en.split("\n"):
                self.text(x + w / 2, yy, hl, hsize, True, o, anchor="ma")
                yy += int(hsize * 1.3)
            if head_zh:
                self.text(x + w / 2, yy, head_zh, hsize - 3, False, o, anchor="ma")
                yy += int((hsize - 3) * 1.35)
        else:
            for hl in head_en.split("\n"):
                self.text(x + pad, yy, hl, hsize, True, o)
                yy += int(hsize * 1.3)
            if head_zh:
                self.text(x + pad, yy, head_zh, hsize - 3, False, o)
                yy += int((hsize - 3) * 1.35)
        yy += 6
        for ln in lines or []:
            txt, bold, col = ln, False, INK
            if isinstance(ln, tuple):
                txt = ln[0]
                bold = ln[1] if len(ln) > 1 else False
                col = ln[2] if len(ln) > 2 else INK
            if center:
                yy = self.block(x + pad, yy, txt, w - 2 * pad, lsize, bold, col, "center", mono=mono)
            else:
                yy = self.block(x + pad, yy, txt, w - 2 * pad, lsize, bold, col, mono=mono)
        return yy

    def arrow(self, p1, p2, color=LINE, width=4, head=16, dashed=False):
        import math
        x1, y1 = p1
        x2, y2 = p2
        if dashed:
            n = 18
            for i in range(n):
                if i % 2 == 0:
                    a = (x1 + (x2 - x1) * i / n, y1 + (y2 - y1) * i / n)
                    b = (x1 + (x2 - x1) * (i + 1) / n, y1 + (y2 - y1) * (i + 1) / n)
                    self.d.line((a, b), fill=color, width=width)
        else:
            self.d.line((x1, y1, x2, y2), fill=color, width=width)
        ang = math.atan2(y2 - y1, x2 - x1)
        a1 = ang + math.radians(150)
        a2 = ang - math.radians(150)
        self.d.polygon([(x2, y2), (x2 + head * math.cos(a1), y2 + head * math.sin(a1)),
                        (x2 + head * math.cos(a2), y2 + head * math.sin(a2))], fill=color)

    def elbow(self, pts, color=LINE, width=4, head=16, dashed=False):
        for a, b in zip(pts[:-2], pts[1:-1]):
            self.d.line((a, b), fill=color, width=width)
        self.arrow(pts[-2], pts[-1], color, width, head, dashed)

    def diamond(self, cx, cy, w, h, lines, color="yellow", size=23):
        f, o = PAL[color]
        pts = [(cx, cy - h / 2), (cx + w / 2, cy), (cx, cy + h / 2), (cx - w / 2, cy)]
        self.d.polygon(pts, fill=f, outline=o)
        self.d.line(pts + [pts[0]], fill=o, width=3)
        step = int(size * 1.3)
        y0 = cy - len(lines) * step / 2
        for i, ln in enumerate(lines):
            self.d.text((cx, y0 + i * step), ln, font=font(size, True), fill=o, anchor="ma")

    def pill(self, x, y, text, color="gray", size=22, padx=14, pady=7):
        f = font(size, True)
        tw = self.d.textlength(text, font=f)
        h = size + 2 * pady
        w = tw + 2 * padx
        fill, o = PAL[color]
        self.d.rounded_rectangle((x, y, x + w, y + h), radius=h / 2, fill=fill, outline=o, width=2)
        self.d.text((x + padx, y + pady - 2), text, font=f, fill=o)
        return w, h

    def save(self, path):
        if os.path.exists(path):
            raise SystemExit("refusing to overwrite existing file: " + os.path.basename(path))
        self.img.save(path, "PNG", dpi=(300, 300))
        print("wrote", os.path.basename(path), self.img.size)
