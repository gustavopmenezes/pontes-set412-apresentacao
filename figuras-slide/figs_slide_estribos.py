"""Estribos da longarina desenhados soltos, lado a lado, com os trechos cotados e os ângulos marcados (revisão 3:
E4 9.4 e Figura 9, p. 74 e 75; folha 1/2, detalhe dos estribos e nota dos ganchos: N7 a 90°, N8 a 146°; N11 pela mísula superior, como na folha 1/2 final).
Medidas pelos eixos, em cm. O ramo vertical do N7 (209 cm) é desenhado interrompido.
Uso:  python -B -X utf8 figs_slide_estribos.py
"""
import json
import math

import matplotlib.patches as patches

from comum import AZUL, CINZ, FS, RAIZ, VERM, estilo, nova, salva

estilo()
S = json.loads((RAIZ / "components" / "viga" / "secao.json").read_text(encoding="utf8"))
LW = 3.2


def arco(ax, v, d1, d2, r, txt, cor, dx=0, dy=0, ha="left"):
    """Arco do ângulo interno entre as direções d1 e d2 (vetores) a partir do vértice v, com o rótulo."""
    a1 = math.degrees(math.atan2(d1[1], d1[0]))
    a2 = math.degrees(math.atan2(d2[1], d2[0]))
    if (a2 - a1) % 360 > 180:
        a1, a2 = a2, a1
    ax.add_patch(patches.Arc(v, 2 * r, 2 * r, theta1=a1, theta2=a2, color=cor, lw=1.4))
    am = math.radians(a1 + ((a2 - a1) % 360) / 2)
    ax.text(v[0] + (r + 2) * math.cos(am) + dx, v[1] + (r + 2) * math.sin(am) + dy, txt, ha=ha, va="center", fontsize=FS, color=cor, fontweight="bold")


def cota(ax, a, b, txt, lado=1, desl=4, cor=CINZ, ha="center"):
    """Texto de comprimento ao lado do trecho a-b (sem linhas de cota, como na Figura 9 do memorial)."""
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    dx, dy = b[0] - a[0], b[1] - a[1]
    n = math.hypot(dx, dy)
    nx, ny = -dy / n * lado, dx / n * lado
    ax.text(mx + nx * desl, my + ny * desl, txt, ha=ha, va="center", fontsize=FS, color=cor)


def fig_estribos():
    larg, alt = 920, 330
    fig, ax = nova(larg, alt)
    ax.set_position([0, 0, 1, 1])
    # ---------- N7: J, ramo vertical interrompido (209 cm desenhados com 70) ----------
    ox = 25
    h7 = 70
    pts = [(-10, h7), (0, h7), (0, 0), (33, 0), (33, 17)]
    pts = [(x + ox, y + 22) for x, y in pts]
    ax.plot(*zip(*pts), color=VERM, lw=LW, solid_joinstyle="miter")
    yq = 22 + h7 * 0.28
    ax.plot([ox - 3, ox + 3], [yq - 2, yq + 2], color="white", lw=6)
    ax.plot([ox - 3.5, ox + 2.5], [yq - 3.5, yq + 0.5], color=VERM, lw=1.2)
    ax.plot([ox - 2.5, ox + 3.5], [yq - 0.5, yq + 3.5], color=VERM, lw=1.2)
    cota(ax, pts[0], pts[1], "10", lado=1)
    ax.text(pts[1][0] - 3, 22 + h7 * 0.62, "209", ha="right", va="center", fontsize=FS, color=CINZ)
    cota(ax, pts[2], pts[3], "33", lado=-1)
    cota(ax, pts[3], pts[4], "17", lado=-1, ha="left")
    arco(ax, pts[1], (-1, 0), (0, -1), 5, "90°", VERM, dx=-22, dy=-4)
    ax.text(ox + 12, 4, "N7 · Ø 10 · 269 cm\n2 por posição, em J", ha="center", va="top", fontsize=FS, color=VERM, linespacing=1.05)
    ax.text(ox + 8, 22 + h7 + 9, "ponta de 17,5 cm na laje", ha="center", va="bottom", fontsize=FS, color=CINZ)
    # ---------- N8: pela mísula, ramos cruzados, pontas de 10 cm, gancho de 146° ----------
    ox, oy = 120, 18
    n8 = [(x + ox, y + oy) for x, y in S["n8"]]
    ax.plot(*zip(*n8), color=AZUL, lw=LW, solid_joinstyle="miter")
    cota(ax, n8[3], n8[4], "53", lado=1, desl=-4)
    ax.text(n8[2][0] + 3, (n8[2][1] + n8[3][1]) / 2, "20,4", ha="left", va="center", fontsize=FS, color=CINZ)
    ax.text((n8[1][0] + n8[2][0]) / 2 + 5, (n8[1][1] + n8[2][1]) / 2 + 2, "59,5", ha="left", va="center", fontsize=FS, color=CINZ)
    cota(ax, n8[6], n8[7], "10", lado=1, desl=-4, ha="left")
    v = n8[1]
    arco(ax, v, (0, 1), (n8[2][0] - v[0], n8[2][1] - v[1]), 7, "146°", AZUL, dx=-40, dy=-6, ha="left")
    ax.text(ox, 4, "N8 · Ø 10 · 233 cm", ha="center", va="top", fontsize=FS, color=AZUL)
    # detalhe da ponta: círculo pontilhado e ampliação
    cx, cy = n8[0][0] + 0.5, n8[0][1] - 4
    ax.add_patch(patches.Circle((cx, cy), 8, fill=False, ls=(0, (2, 2)), lw=1.4, color=CINZ))
    ix, iy, r = 224, 64, 22
    ax.annotate("", xy=(ix - r - 1, iy), xytext=(cx - 8, cy + 2), arrowprops=dict(arrowstyle="-|>", color=CINZ, lw=1.2, mutation_scale=10,
                                                                            connectionstyle="arc3,rad=-0.25"))
    ax.add_patch(patches.Circle((ix, iy), r, fill=True, facecolor="#f6f6f4", ls=(0, (2, 2)), lw=1.4, edgecolor=CINZ))
    k = 2.6                      # ampliação
    ax.plot([ix - 3 * k, ix - 3 * k], [iy - 8 * k, iy + 8 * k], color=VERM, lw=2.4)                 # ramo do N7
    ax.plot([ix - 1.0 * k, ix - 1.0 * k, ix + 6 * k], [iy + 4 * k, iy - 1 * k, iy - 8.5 * k], color=AZUL, lw=2.4)   # ponta e ramo do N8
    ax.add_patch(patches.Circle((ix + 1.6 * k, iy + 1.2 * k), 1.0 * k, color="#555555"))            # barra de pele Ø 10
    ax.text(ix, iy - r - 2, "a ponta fica no núcleo, junto\ndo ramo do N7, e abraça a barra", ha="center", va="top", fontsize=FS, color=CINZ, linespacing=1.05)
    # ---------- N11: estribo da mesa, desce pela mísula superior, ramos cruzados na alma ----------
    ox, oy = 312, 22
    k11 = 0.62                                   # escala do desenho (cm por unidade)
    y11 = min(y for _x, y in S["n11"])
    n11 = [(x * k11 + ox, (y - y11) * k11 + oy) for x, y in S["n11"]]
    ax.plot(*zip(*n11), color=VERM, lw=LW, solid_joinstyle="miter")
    cota(ax, n11[3], n11[4], "93,2", lado=1, desl=-4)
    ax.text(n11[3][0] + 2, (n11[2][1] + n11[3][1]) / 2, "10,5", ha="left", va="center", fontsize=FS, color=CINZ)
    ax.text((n11[1][0] + n11[2][0]) / 2 + 3, (n11[1][1] + n11[2][1]) / 2 - 4, "60,0", ha="left", va="center", fontsize=FS, color=CINZ)
    ax.text(n11[7][0] + 2, (n11[6][1] + n11[7][1]) / 2, "10", ha="left", va="center", fontsize=FS, color=CINZ)
    ax.text(n11[1][0] - 2, n11[1][1] - 9, "118°", ha="right", va="center", fontsize=FS, color=VERM)
    ax.text(ox, 4, "N11 · Ø 8 · 254 cm\npela mísula superior", ha="center", va="top", fontsize=FS, color=VERM, linespacing=1.05)
    ax.set_xlim(-2, 354)
    ax.set_ylim(-14, 124)
    ax.set_aspect("equal")
    ax.axis("off")
    return salva(fig, "s-e4-estribos-soltos", larg)


if __name__ == "__main__":
    fig_estribos()
