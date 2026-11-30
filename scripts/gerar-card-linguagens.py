"""Gera o card "Linguagens mais usadas" do README, no mesmo estilo do card de sequência.

Executado pelo workflow .github/workflows/streak-stats.yml. Consulta a API GraphQL do
GitHub, soma o tamanho em bytes de cada linguagem nos repositórios públicos do usuário
(sem forks) e grava um SVG com barra proporcional e legenda.

Variáveis de ambiente:
  GITHUB_TOKEN   token do workflow
  USUARIO        login do GitHub
  EXCLUIR        repositórios ignorados, separados por vírgula
  MAX_LINGUAGENS quantidade de linguagens exibidas (padrão 6)

Uso: python3 gerar-card-linguagens.py <saida.svg>
     python3 gerar-card-linguagens.py <saida.svg> --dados dados.json   (pré-visualização local)
"""
import json
import os
import sys
import urllib.request
from html import escape

QUERY = """
query($login: String!) {
  user(login: $login) {
    repositories(first: 100, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC) {
      nodes {
        name
        languages(first: 20, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name color } }
        }
      }
    }
  }
}
"""

W, H = 300, 200
BG, BORDER = "#0D1117", "#30363D"
TITLE, TEXT, MUTED = "#58A6FF", "#C9D1D9", "#8B949E"
FONT = "'Segoe UI', Ubuntu, 'Helvetica Neue', sans-serif"


def buscar(login, token, excluir):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json",
                 "User-Agent": "gerar-card-linguagens"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.load(resp)
    if "errors" in data:
        raise SystemExit(f"Erro na API: {data['errors']}")
    totais = {}
    for repo in data["data"]["user"]["repositories"]["nodes"]:
        if repo["name"].lower() in excluir:
            continue
        for e in repo["languages"]["edges"]:
            nome = e["node"]["name"]
            cor = e["node"]["color"] or "#6E7681"
            tamanho, _ = totais.get(nome, (0, cor))
            totais[nome] = (tamanho + e["size"], cor)
    return totais


def agrupar(totais, maximo):
    soma = sum(t for t, _ in totais.values()) or 1
    ordem = sorted(totais.items(), key=lambda kv: kv[1][0], reverse=True)
    if len(ordem) <= maximo:
        return [(nome, t / soma * 100, visivel(cor)) for nome, (t, cor) in ordem]
    # acima do limite: as principais e um item "Outras" somando o restante
    itens = [(nome, t / soma * 100, visivel(cor)) for nome, (t, cor) in ordem[: maximo - 1]]
    resto = sum(t for _, (t, _) in ordem[maximo - 1:])
    return itens + [("Outras", resto / soma * 100, "#6E7681")]


def visivel(cor):
    """Clareia cores muito escuras (ex.: Prisma) para não sumirem no fundo escuro."""
    r, g, b = (int(cor.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4))
    if 0.2126 * r + 0.7152 * g + 0.0722 * b >= 70:
        return cor
    return "#%02X%02X%02X" % tuple(round(v + (255 - v) * 0.45) for v in (r, g, b))


def pct(v):
    return f"{v:.1f}".replace(".", ",") + "%"


def render(itens):
    x0, bar_w, bar_y, bar_h = 24, W - 48, 62, 8
    partes = [
        f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="4.5" fill="{BG}" stroke="{BORDER}"/>',
        f'<text x="{x0}" y="38" class="titulo">Linguagens mais usadas</text>',
        f'<clipPath id="barra"><rect x="{x0}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="4"/></clipPath>',
        f'<rect x="{x0}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="4" fill="#21262D"/>',
        '<g clip-path="url(#barra)" class="cresce">',
    ]
    x = x0
    for nome, p, cor in itens:
        w = bar_w * p / 100
        partes.append(f'<rect x="{x:.2f}" y="{bar_y}" width="{w + 0.6:.2f}" height="{bar_h}" fill="{cor}"/>')
        x += w
    partes.append("</g>")
    col_w = (W - 2 * x0) / 2
    for i, (nome, p, cor) in enumerate(itens):
        cx = x0 + (i % 2) * col_w
        cy = 106 + (i // 2) * 30
        atraso = 0.3 + i * 0.12
        partes.append(
            f'<g class="item" style="animation-delay:{atraso:.2f}s">'
            f'<circle cx="{cx + 5}" cy="{cy - 4}" r="5" fill="{cor}"/>'
            f'<text x="{cx + 16}" y="{cy}"><tspan class="nome">{escape(nome)}</tspan> '
            f'<tspan class="pct">{pct(p)}</tspan></text></g>'
        )
    estilo = (
        f".titulo{{font:600 16px {FONT};fill:{TITLE}}}"
        f".nome{{font:400 12px {FONT};fill:{TEXT}}}"
        f".pct{{font:400 12px {FONT};fill:{MUTED}}}"
        ".item{opacity:0;animation:surge .5s ease forwards}"
        f".cresce{{transform-origin:{x0}px 0;animation:cresce .9s ease}}"
        "@keyframes surge{to{opacity:1}}"
        "@keyframes cresce{from{transform:scaleX(0)}to{transform:scaleX(1)}}"
        "@media (prefers-reduced-motion:reduce){.item{animation:none;opacity:1}.cresce{animation:none}}"
    )
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
            f'role="img" aria-label="Linguagens mais usadas">\n<title>Linguagens mais usadas</title>\n'
            f"<style>{estilo}</style>\n" + "\n".join(partes) + "\n</svg>\n")


def main():
    saida = sys.argv[1]
    maximo = int(os.environ.get("MAX_LINGUAGENS", "6"))
    if "--dados" in sys.argv:
        with open(sys.argv[sys.argv.index("--dados") + 1]) as fh:
            totais = {k: tuple(v) for k, v in json.load(fh).items()}
    else:
        excluir = {r.strip().lower() for r in os.environ.get("EXCLUIR", "").split(",") if r.strip()}
        totais = buscar(os.environ["USUARIO"], os.environ["GITHUB_TOKEN"], excluir)
    if not totais:
        raise SystemExit("Nenhuma linguagem encontrada.")
    os.makedirs(os.path.dirname(saida) or ".", exist_ok=True)
    with open(saida, "w") as fh:
        fh.write(render(agrupar(totais, maximo)))
    print(f"Card gravado em {saida}")


if __name__ == "__main__":
    main()
