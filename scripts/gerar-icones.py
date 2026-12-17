"""Gera os elementos visuais do README que usam os logos originais (sem pixel art).

Saídas em assets/:
  tecnologias-*.svg                 fileiras de tecnologias
  icones/*.svg                      logos das certificações
  status/*.svg                      selos de situação
  credencial-linux-essentials.svg   cartão da certificação obtida

Dependência (fora do repositório): ícones do projeto tandpfun/skill-icons (MIT), pasta icons/

Uso: python3 gerar-icones.py <skill-icons/icons> <pasta-assets>
"""
import os
import re
import sys

ICONS_DIR, OUT = sys.argv[1:3]
FONT = "'Segoe UI', Ubuntu, 'Helvetica Neue', Arial, sans-serif"


def write(rel, content):
    path = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as fh:
        fh.write(content)


def embed(name, x, y, size, prefix):
    """Insere um ícone SVG dentro de outro, com ids prefixados para não colidirem."""
    src = open(os.path.join(ICONS_DIR, f"{name}.svg")).read()
    inner = re.sub(r"^.*?<svg[^>]*>", "", src, count=1, flags=re.S)
    inner = re.sub(r"</svg>\s*$", "", inner.strip())
    inner = re.sub(r'id="([^"]+)"', lambda m: f'id="{prefix}{m.group(1)}"', inner)
    inner = re.sub(r"url\(#([^)]+)\)", lambda m: f"url(#{prefix}{m.group(1)})", inner)
    inner = re.sub(r'href="#([^"]+)"', lambda m: f'href="#{prefix}{m.group(1)}"', inner)
    return f'<svg x="{x}" y="{y}" width="{size}" height="{size}" viewBox="0 0 256 256" fill="none">{inner}</svg>'


def svg(w, h, body, label, style=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{label}">\n'
            f"<title>{label}</title>\n" + (f"<style>{style}</style>\n" if style else "")
            + "\n".join(body) + "\n</svg>\n")


# ------------------------------------------------------------ fileiras de tecnologias
ROWS = {
    "tecnologias-desenvolvimento": (["TypeScript", "NodeJS-Dark", "ExpressJS-Dark", "PostgreSQL-Dark", "Prisma",
                                     "MongoDB", "Redis-Dark", "RabbitMQ-Dark", "Jest"],
                                    "TypeScript, Node.js, Express, PostgreSQL, Prisma, MongoDB, Redis, RabbitMQ, Jest"),
    "tecnologias-sistemas": (["Linux-Dark", "Ubuntu-Dark", "Bash-Dark", "Docker", "GithubActions-Dark", "Git",
                              "Github-Dark"],
                             "Linux, Ubuntu, Bash, Docker, GitHub Actions, Git, GitHub"),
}
SIZE, GAP, TOP = 56, 12, 4
POP = (".i{opacity:0;animation:pop .45s ease forwards}"
       "@keyframes pop{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}"
       "@media (prefers-reduced-motion:reduce){.i{animation:none;opacity:1}}")
for fname, (names, label) in ROWS.items():
    body = []
    for k, n in enumerate(names):
        body.append(f'<g class="i" style="animation-delay:{k * 0.1:.1f}s">'
                    + embed(n, k * (SIZE + GAP), TOP, SIZE, f"t{k}_") + "</g>")
    w = len(names) * (SIZE + GAP) - GAP
    write(f"{fname}.svg", svg(w, SIZE + TOP, body, label, POP))

# ---------------------------------------------------------- logos das certificações
for fname, name in [("linux", "Linux-Dark"), ("github", "Github-Dark"), ("redhat", "RedHat-Dark"), ("aws", "AWS-Dark")]:
    write(f"icones/{fname}.svg", svg(28, 28, [embed(name, 0, 0, 28, "c_")], fname))

# --------------------------------------------------------------- selos de situação
for fname, label, bg in [("obtida", "Obtida", "#2DA44E"), ("planejada", "Planejada", "#6E7781")]:
    w = 14 + len(label) * 7
    body = [f'<rect width="{w}" height="22" rx="11" fill="{bg}"/>',
            f'<text x="{w / 2}" y="15" text-anchor="middle" fill="#FFFFFF" '
            f'style="font:600 12px {FONT}">{label}</text>']
    write(f"status/{fname}.svg", svg(w, 22, body, label))

# ------------------------------------------------------- cartão da certificação obtida
W, H = 520, 134
body = [
    f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="10" fill="#0D1117" stroke="#2DA44E" stroke-width="2"/>',
    embed("Linux-Dark", 22, 35, 64, "cr_"),
    f'<text x="104" y="44" style="font:600 20px {FONT}" fill="#E6EDF3">LPI Linux Essentials</text>',
    f'<text x="104" y="68" style="font:400 13px {FONT}" fill="#8B949E">Linux Professional Institute · Exame 010-160</text>',
    f'<text x="104" y="90" style="font:400 13px {FONT}" fill="#8B949E">Aprovado em 30/11/2026 · Nota 780 de 800</text>',
    f'<text x="104" y="112" style="font:400 13px {FONT}" fill="#8B949E">Validade vitalícia</text>',
    f'<text class="selo" x="{W - 77}" y="96" text-anchor="middle" style="font:600 12px {FONT}" '
    f'fill="#58A6FF">Ver certificado</text>',
    f'<rect class="selo" x="{W - 132}" y="46" width="110" height="28" rx="14" fill="#2DA44E"/>',
    f'<text class="selo" x="{W - 77}" y="65" text-anchor="middle" style="font:700 12px {FONT};letter-spacing:1px" '
    f'fill="#FFFFFF">CERTIFICADO</text>',
]
style = (".selo{opacity:0;animation:surge .6s ease .4s forwards}"
         "@keyframes surge{from{opacity:0}to{opacity:1}}"
         "@media (prefers-reduced-motion:reduce){.selo{animation:none;opacity:1}}")
write("credencial-linux-essentials.svg", svg(W, H, body, "Certificação LPI Linux Essentials obtida", style))
print("ok")
