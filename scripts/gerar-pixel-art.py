"""Gera os elementos em pixel art do README do perfil (título e botões de contato).

Saídas em assets/:
  assinatura-dark.svg / assinatura-light.svg   cabeçalho animado
  botoes/*.svg                                 botões de contato (LinkedIn, GitHub, e-mail, currículo)

Os logos de tecnologias e certificações, no estilo original, ficam em gerar-icones.py.

Dependências (fora do repositório):
  - Fonte Press Start 2P em TTF (OFL), ex.: @fontsource/press-start-2p convertida com fontTools
  - Ícones do projeto tandpfun/skill-icons (MIT), pasta icons/
  - rsvg-convert e Pillow

Uso: python3 gerar-pixel-art.py <press-start-2p.ttf> <skill-icons/icons> <pasta-assets>
"""
import io
import os
import subprocess
import sys
from collections import Counter

from PIL import Image, ImageDraw, ImageFont

FONT_PATH, ICONS_DIR, OUT = sys.argv[1:4]
FONT = ImageFont.truetype(FONT_PATH, 8)

NAME = "Davi Morais"
SUBTITLE = "DESENVOLVIMENTO · INFRAESTRUTURA · SYSADMIN"


# ---------------------------------------------------------------- utilitários
ACUTE = {"Á": "A", "É": "E", "Í": "I", "Ó": "O", "Ú": "U"}


def text_bitmap(text):
    """Rasteriza o texto na grade nativa de 8 px da fonte, sem suavização.

    Letras maiúsculas com acento agudo são desenhadas como a letra base mais um
    acento de 2 pixels acima, porque o glifo acentuado da fonte comprime a letra.
    Nesse caso o bitmap ganha 2 linhas no topo (ver accent_rows).
    """
    base = "".join(ACUTE.get(ch, ch) for ch in text)
    rows = _raster(base)
    marks = [i for i, ch in enumerate(text) if ch in ACUTE]
    if not marks:
        return rows
    width = len(rows[0])
    top = [[False] * width for _ in range(2)]
    for i in marks:
        cols = [x for x in range(i * 8, min(i * 8 + 8, width)) if any(r[x] for r in rows)]
        c = (cols[0] + cols[-1]) // 2
        top[0][c + 1] = True
        top[1][c] = True
    return top + rows


def accent_rows(text):
    return 2 if any(ch in ACUTE for ch in text) else 0


def _raster(text):
    w = len(text) * 8 + 2
    im = Image.new("1", (w, 10), 0)
    d = ImageDraw.Draw(im)
    d.fontmode = "1"
    d.text((0, 0), text, font=FONT, fill=1)
    bbox = im.getbbox()
    rows = []
    for y in range(bbox[1], bbox[3]):
        rows.append([bool(im.getpixel((x, y))) for x in range(0, bbox[2])])
    return rows  # lista de linhas; colunas começam em x = 0


def _q(c):
    return tuple(v // 12 * 12 for v in c[:3])


def pixelate(svg_path, grid=28, cell=10, share=0.22):
    """Converte um ícone SVG em grade de cores (None = transparente)."""
    png = subprocess.run(["rsvg-convert", "-w", str(grid * cell), "-h", str(grid * cell), svg_path],
                         capture_output=True, check=True).stdout
    im = Image.open(io.BytesIO(png)).convert("RGBA")
    raw = im.tobytes()
    total = Counter(_q(raw[i:i + 4]) for i in range(0, len(raw), 4) if raw[i + 3] >= 128)
    bg = total.most_common(1)[0][0]
    grid_px = []
    for gy in range(grid):
        row = []
        for gx in range(grid):
            cnt, alpha = Counter(), 0
            for y in range(gy * cell, (gy + 1) * cell):
                for x in range(gx * cell, (gx + 1) * cell):
                    p = im.getpixel((x, y))
                    if p[3] >= 128:
                        alpha += 1
                        cnt[_q(p)] += 1
            n = cell * cell
            if alpha < n * 0.5:
                row.append(None)
                continue
            feat = [(k, v) for k, v in cnt.most_common() if k != bg]
            c = feat[0][0] if feat and feat[0][1] >= n * share else bg
            row.append("#%02x%02x%02x" % tuple(min(255, v + 6) for v in c))
        grid_px.append(row)
    return grid_px


def runs(grid, ox, oy, p, color=None):
    """Agrupa pixels vizinhos da mesma cor em retângulos horizontais."""
    out = []
    for y, row in enumerate(grid):
        x = 0
        while x < len(row):
            c = row[x]
            if not c:
                x += 1
                continue
            x0 = x
            while x < len(row) and row[x] == c:
                x += 1
            fill = color or c
            out.append(f'<rect x="{ox + x0 * p:g}" y="{oy + y * p:g}" width="{(x - x0) * p:g}" height="{p:g}" fill="{fill}"/>')
    return out


def text_rects(text, ox, oy, p, color):
    bm = text_bitmap(text)
    return runs([[color if v else None for v in row] for row in bm], ox, oy, p), len(bm[0]) * p, len(bm) * p


def mix(a, b, t):
    a = [int(a[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02x%02x%02x" % tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))


def gradient(stops, t):
    seg = min(int(t * (len(stops) - 1)), len(stops) - 2)
    local = t * (len(stops) - 1) - seg
    return mix(stops[seg], stops[seg + 1], local)


def stepped_box(x, y, w, h, s, fill, stroke):
    """Caixa com cantos em degrau (estilo pixel), borda de espessura s."""
    parts = [
        f'<rect x="{x + s}" y="{y}" width="{w - 2 * s}" height="{h}" fill="{stroke}"/>',
        f'<rect x="{x}" y="{y + s}" width="{w}" height="{h - 2 * s}" fill="{stroke}"/>',
        f'<rect x="{x + 2 * s}" y="{y + s}" width="{w - 4 * s}" height="{h - 2 * s}" fill="{fill}"/>',
        f'<rect x="{x + s}" y="{y + 2 * s}" width="{w - 2 * s}" height="{h - 4 * s}" fill="{fill}"/>',
    ]
    return parts


def svg(w, h, body, label, style=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:g}" height="{h:g}" viewBox="0 0 {w:g} {h:g}" '
            f'shape-rendering="crispEdges" role="img" aria-label="{label}">\n<title>{label}</title>\n'
            + (f"<style>{style}</style>\n" if style else "") + "\n".join(body) + "\n</svg>\n")


def write(rel, content):
    path = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as fh:
        fh.write(content)


def icon(name, grid=28):
    return pixelate(os.path.join(ICONS_DIR, f"{name}.svg"), grid=grid)


# ---------------------------------------------------------- assinatura animada
THEMES = {
    "dark": dict(stops=["#79c0ff", "#39c5cf", "#56d364"], shadow="#1f6feb", shadow_op=".45", sub="#8b949e", cursor="#56d364"),
    "light": dict(stops=["#0969da", "#1b7c83", "#1a7f37"], shadow="#54aeff", shadow_op=".35", sub="#57606a", cursor="#1a7f37"),
}

P = 7          # tamanho do pixel do nome
SP = 2         # tamanho do pixel do subtítulo
COL_T = 0.03   # segundos por coluna na varredura do nome
CHAR_T = 0.06  # segundos por caractere no subtítulo

name_bm = text_bitmap(NAME)
sub_bm = text_bitmap(SUBTITLE)
name_w, name_h = len(name_bm[0]) * P, len(name_bm) * P
sub_w, sub_h = len(sub_bm[0]) * SP, len(sub_bm) * SP

W = 760
top = 22
name_x = (W - name_w) / 2
sub_y = top + name_h + P + 30
sub_x = (W - sub_w) / 2
H = sub_y + sub_h + 22

ncols = len(name_bm[0])
sub_start = ncols * COL_T + 0.35
nchars = len(SUBTITLE)
cursor_x0 = sub_x
type_dur = nchars * CHAR_T

for theme, c in THEMES.items():
    body = []
    # nome: uma coluna por grupo, cada coluna surge em sequência (varredura)
    for x in range(ncols):
        col_color = gradient(c["stops"], x / (ncols - 1))
        rects = []
        for y, row in enumerate(name_bm):
            if row[x]:
                rects.append(f'<rect x="{name_x + (x + 1) * P:g}" y="{top + (y + 1) * P:g}" width="{P}" height="{P}" '
                             f'fill="{c["shadow"]}" fill-opacity="{c["shadow_op"]}"/>')
        for y, row in enumerate(name_bm):
            if row[x]:
                rects.append(f'<rect x="{name_x + x * P:g}" y="{top + y * P:g}" width="{P}" height="{P}" fill="{col_color}"/>')
        if rects:
            body.append(f'<g class="c" style="animation-delay:{x * COL_T:.2f}s">' + "".join(rects) + "</g>")
    # subtítulo: um caractere por grupo, digitado
    for i in range(nchars):
        cols = [[row[x] for x in range(i * 8, min((i + 1) * 8, len(row)))] for row in sub_bm]
        grid = [[c["sub"] if v else None for v in r] for r in cols]
        rects = runs(grid, sub_x + i * 8 * SP, sub_y, SP)
        if rects:
            body.append(f'<g class="t" style="animation-delay:{sub_start + i * CHAR_T:.2f}s">' + "".join(rects) + "</g>")
    # cursor em bloco que acompanha a digitação e depois pisca
    cur_w = 8 * SP
    body.append(f'<rect class="cur" x="{cursor_x0:g}" y="{sub_y - SP:g}" width="{cur_w - SP}" height="{sub_h + 2 * SP:g}" fill="{c["cursor"]}"/>')
    style = f"""
.c,.t{{opacity:0;animation:on .12s linear both}}
.cur{{opacity:0;animation:type {type_dur:.2f}s steps({nchars}) {sub_start:.2f}s forwards,blink 1s steps(1) {sub_start + type_dur:.2f}s infinite}}
@keyframes on{{to{{opacity:1}}}}
@keyframes type{{0%{{opacity:1;transform:translateX(0)}}100%{{opacity:1;transform:translateX({nchars * 8 * SP}px)}}}}
@keyframes blink{{0%{{opacity:1;transform:translateX({nchars * 8 * SP}px)}}50%{{opacity:0;transform:translateX({nchars * 8 * SP}px)}}}}
@media (prefers-reduced-motion:reduce){{.c,.t{{animation:none;opacity:1}}.cur{{animation:none;opacity:1;transform:translateX({nchars * 8 * SP}px)}}}}
"""
    write(f"assinatura-{theme}.svg", svg(W, H, body, f"{NAME} — Desenvolvimento, Infraestrutura e SysAdmin", style))

# ------------------------------------------------------------ ícone de currículo
def cv_icon():
    """Ícone original de currículo em pixel art (28 x 28): folha com dobra, foto e linhas."""
    BG, W, F, A, L, G = "#242938", "#e6edf3", "#9aa4b1", "#58a6ff", "#6e7781", "#3fb950"
    n = 28
    g = [[None] * n for _ in range(n)]
    r = 4.5
    for y in range(n):  # fundo com cantos arredondados, como os demais ícones
        for x in range(n):
            cx = min(max(x + .5, r), n - r)
            cy = min(max(y + .5, r), n - r)
            if (x + .5 - cx) ** 2 + (y + .5 - cy) ** 2 <= r * r:
                g[y][x] = BG
    for y in range(4, 24):  # folha
        for x in range(7, 21):
            g[y][x] = W
    for y in range(4, 9):  # dobra no canto superior direito
        for x in range(16, 21):
            g[y][x] = BG if (x - 16) > (y - 4) else F
    for y in range(6, 11):  # cabeça
        for x in range(10, 15):
            if not ((y in (6, 10)) and (x in (10, 14))):
                g[y][x] = A
    for y in range(12, 15):  # ombros
        for x in range(9, 16):
            if not (y == 12 and x in (9, 15)):
                g[y][x] = A
    for x in range(17, 20):  # dados ao lado da foto
        g[10][x] = L
        g[13][x] = L
    for x in range(9, 19):  # título de seção e linhas de texto
        g[17][x] = G
        g[19][x] = L
    for x in range(9, 16):
        g[21][x] = L
    return g


# -------------------------------------------------------------------- botões
BTN_H = 44
BTN_BG, BTN_BORDER, BTN_TEXT = "#0d1117", "#30363d", "#e6edf3"


def button(fname, icon_name, label, border=BTN_BORDER, accent=None):
    ip = 1  # ícone 28 x 28
    ig = icon_name if isinstance(icon_name, list) else icon(icon_name)
    tp = 2
    _, tw, th = text_rects(label, 0, 0, tp, BTN_TEXT)
    pad = 12
    w = pad + 28 * ip + 10 + tw + pad + (0 if not accent else 0)
    body = stepped_box(0, 0, w, BTN_H, 2, BTN_BG, border)
    body += runs(ig, pad, (BTN_H - 28) / 2, ip)
    extra = accent_rows(label) * tp  # acento fica acima da linha das maiúsculas
    rects, _, _ = text_rects(label, pad + 28 + 10, (BTN_H - (th - extra)) / 2 - extra, tp, accent or BTN_TEXT)
    body += rects
    write(f"botoes/{fname}.svg", svg(w, BTN_H, body, label))


button("linkedin", "LinkedIn", "LINKEDIN")
button("repositorios", "Github-Dark", "GITHUB")
button("email", "Gmail-Dark", "E-MAIL")
button("curriculo", cv_icon(), "CURRÍCULO")

print("ok", W, H)
