"""Figuras do TB-450 e do aparelho de apoio para slide, com letra de 18 px.

TB-450 (NBR 7188:2024; E2 item 2.2, p. 22 a 26): veículo de 450 kN em 3,0 × 6,0 m, 3 eixos a 1,5 m, 6 rodas de 75 kN
com 2,0 m entre rodas do eixo, multidão de 5 kN/m² em volta; posição que mais carrega a L1: encostado na barreira do
lado da L1, primeira roda a 0,50 m da face (E2, p. 24). Seção E0 (E1, p. 3): barreira 0,40, acostamento externo 2,50,
3 faixas de 3,75, acostamento interno 0,60. Uso:  python -B -X utf8 figs_slide_tb.py
"""
import json

import matplotlib.patches as patches

from comum import CINZ, FILL, FS, RAIZ, VERM, br, estilo, nova, salva

estilo()
G = json.loads((RAIZ / "components" / "ponte3d" / "geometria.json").read_text(encoding="utf8"))


def _cota_h(ax, x0, x1, y, txt, cor=CINZ, acima=True):
    ax.annotate("", xy=(x1, y), xytext=(x0, y), arrowprops=dict(arrowstyle="<|-|>", color=cor, lw=0.9, mutation_scale=8,
                                                                 shrinkA=0, shrinkB=0))
    ax.text((x0 + x1) / 2, y + (0.12 if acima else -0.12), txt, ha="center", va="bottom" if acima else "top",
            fontsize=FS, color=cor)


def _cota_v(ax, x, y0, y1, txt, cor=CINZ, lado="dir"):
    ax.annotate("", xy=(x, y1), xytext=(x, y0), arrowprops=dict(arrowstyle="<|-|>", color=cor, lw=0.9, mutation_scale=8,
                                                                 shrinkA=0, shrinkB=0))
    ax.text(x + (0.15 if lado == "dir" else -0.15), (y0 + y1) / 2, txt, ha="left" if lado == "dir" else "right",
            va="center", fontsize=FS, color=cor)


def fig_tb450():
    """Planta de um tabuleiro (eixo da ponte na horizontal) com as faixas reais da seção E0 e o TB-450 junto da
    barreira do lado da L1, primeira roda a 0,50 m da face (E2, p. 24), com as cotas do veículo (E2, p. 22 e Figura 3)."""
    B, bar = G["larg"], G["barreira"]
    # bordos, de baixo (lado da L1) para cima: barreira, acostamento externo, 3 faixas, acostamento interno, barreira
    y = [0, bar, bar + 2.5]
    y += [y[-1] + 3.75 * k for k in (1, 2, 3)]
    y += [y[-1] + 0.6, B]
    x0, x1, xd = -1.7, 19.5, 19.2
    y0, y1 = -0.35, 16.3
    alt = 400
    larg = round(alt * (x1 - x0) / (y1 - y0))
    fig, ax = nova(larg, alt)
    ax.set_position([0, 0, 1, 1])
    ax.add_patch(patches.Rectangle((0, y[1]), xd, y[6] - y[1], facecolor="#fbe9e6", edgecolor="#efb8b0", hatch="//", lw=0))
    for ya, yb in ((0, y[1]), (y[6], B)):
        ax.add_patch(patches.Rectangle((0, ya), xd, yb - ya, facecolor="#9aa0a6", edgecolor="black", lw=0.8))
    for u in (y[2], y[5]):
        ax.plot([0, xd], [u, u], color="#555555", lw=1.2)                         # bordos contínuos das faixas
    for u in (y[3], y[4]):
        ax.plot([0, xd], [u, u], color="#555555", lw=1.2, ls=(0, (5, 4)))         # divisão das faixas
    # rótulos das faixas, à direita do veículo
    xr = 12.5
    rot = [((y[1] + y[2]) / 2, "acostamento\nexterno 2,50 m"), ((y[2] + y[3]) / 2, "faixa 1 · 3,75 m"),
           ((y[3] + y[4]) / 2, "faixa 2 · 3,75 m"), ((y[4] + y[5]) / 2, "faixa 3 · 3,75 m")]
    for yy, s in rot:
        ax.text(xr, yy, s, ha="left", va="center", fontsize=FS, color="#1f2a37", linespacing=1.0,
                bbox=dict(facecolor="white", edgecolor="none", pad=0.8, alpha=0.9))
    ax.text(0, B + 0.2, "acostamento interno 0,60 m; barreiras 0,40 m", ha="left", va="bottom", fontsize=FS, color="#1f2a37")
    ax.text(0.5, (y[3] + y[4]) / 2, "multidão\n5 kN/m²", ha="left", va="center", fontsize=FS, color=VERM, linespacing=1.0,
            bbox=dict(facecolor="white", edgecolor="none", pad=0.8))
    # veículo 6,0 (no sentido da ponte) × 3,0 m; rodas a 0,50 e 2,50 m da face da barreira; eixos a 1,5 m
    xv = 4.6
    yv = y[1]
    ax.add_patch(patches.Rectangle((xv, yv), 6.0, 3.0, facecolor="white", edgecolor=VERM, lw=1.8))
    rodas_y = (yv + 0.5, yv + 2.5)
    for k in range(3):
        for yr in rodas_y:
            ax.add_patch(patches.Rectangle((xv + 1.5 * (k + 1) - 0.3, yr - 0.15), 0.6, 0.3, facecolor="#222222"))
    ax.text(xv + 3.0, yv + 1.5, "TB-450", ha="center", va="center", fontsize=FS, color=VERM, fontweight="bold")
    # cotas do veículo
    yc = yv + 3.0 + 0.55
    for k in range(4):
        _cota_h(ax, xv + 1.5 * k, xv + 1.5 * (k + 1), yc, "1,5", cor=VERM)
    _cota_h(ax, xv, xv + 6.0, yc + 1.25, "6,0 m", cor=VERM)
    _cota_v(ax, xv + 6.35, yv, yv + 3.0, "3,0", cor=VERM)
    _cota_v(ax, xv - 0.35, rodas_y[0], rodas_y[1], "2,0", cor=VERM, lado="esq")
    # L1 sob a borda do tabuleiro
    ax.plot([0, xd], [G["xlLocal"][0]] * 2, color="black", lw=1.0, ls=(0, (2, 3)))
    ax.text(-0.25, G["xlLocal"][0], "L1", ha="right", va="center", fontsize=FS, fontweight="bold")
    ax.set_xlim(x0, x1)
    ax.set_ylim(y0, y1)
    ax.set_aspect("equal")
    ax.axis("off")
    return salva(fig, "s-tb450-planta", larg)


def fig_tb450_vista():
    """Vista lateral do TB-450: 3 eixos de 150 kN (2 rodas de 75 kN) a 1,5 m, 6,0 m de veículo, multidão de 5 kN/m²
    à frente e atrás (E2, p. 22)."""
    larg, alt = 380, 205
    fig, ax = nova(larg, alt)
    ax.set_position([0, 0, 1, 1])
    m = 3.0
    ax.plot([-m - 0.2, 6.0 + m + 0.2], [0, 0], color="black", lw=1.4)
    ax.add_patch(patches.Rectangle((0, 0.45), 6.0, 1.2, facecolor="white", edgecolor=VERM, lw=1.8))
    for k in range(3):
        xe = 1.5 * (k + 1)
        ax.add_patch(patches.Circle((xe, 0.32), 0.3, facecolor="#222222"))
        ax.annotate("", xy=(xe, 1.75), xytext=(xe, 3.0), arrowprops=dict(arrowstyle="-|>", color=VERM, lw=2.0, mutation_scale=12))
    ax.text(3.0, 3.1, "3 eixos de 150 kN\n(2 rodas de 75 kN)", ha="center", va="bottom", fontsize=FS, color=VERM, linespacing=1.0)
    for xa, xb in ((-m, -0.1), (6.1, 6.0 + m)):
        ax.add_patch(patches.Rectangle((xa, 0.02), xb - xa, 0.55, facecolor=FILL, edgecolor=VERM, lw=1.0, hatch="||"))
    ax.text(-m / 2 - 0.05, 0.75, "5 kN/m²", ha="center", va="bottom", fontsize=FS, color=VERM)
    for k in range(4):
        _cota_h(ax, 1.5 * k, 1.5 * (k + 1), -0.75, "1,5", cor=CINZ, acima=False)
    ax.text(6.0 + m / 2, 0.75, "5 kN/m²", ha="center", va="bottom", fontsize=FS, color=VERM)
    _cota_h(ax, 0, 6.0, -2.0, "6,0 m (veículo)", cor=CINZ, acima=False)
    ax.set_xlim(-m - 0.3, 6.0 + m + 0.3)
    ax.set_ylim(-3.3, 5.0)
    ax.axis("off")
    return salva(fig, "s-tb450-vista", larg)


def fig_neoprene():
    """Ponta da longarina sobre o aparelho de neoprene fretado 30 × 30 × 5 cm, sobre o calço (E1, p. 9; E4, p. 73)."""
    larg, alt = 300, 190
    fig, ax = nova(larg, alt)
    ax.set_position([0, 0, 1, 1])
    ax.add_patch(patches.Rectangle((-60, -40), 120, 25, facecolor="#cfcfcb", edgecolor="black", lw=1.0, hatch="//"))
    ax.add_patch(patches.Rectangle((-25, -15), 50, 15, facecolor="#b9b9b3", edgecolor="black", lw=1.0))
    ax.add_patch(patches.Rectangle((-15, 0), 30, 5, facecolor="#26282c", edgecolor="black", lw=1.0))
    for y in (1.25, 2.5, 3.75):
        ax.plot([-14, 14], [y, y], color="#c9c9c9", lw=0.8)
    ax.add_patch(patches.Rectangle((-40, 5), 80, 30, facecolor="#e4e4e4", edgecolor="black", lw=1.4))
    ax.annotate("neoprene fretado\n30 × 30 × 5 cm", xy=(15, 2.5), xytext=(44, 24), ha="left", va="center", fontsize=FS,
                arrowprops=dict(arrowstyle="-", color="black", lw=0.9))
    ax.annotate("calço", xy=(25, -8), xytext=(44, -10), ha="left", va="center", fontsize=FS,
                arrowprops=dict(arrowstyle="-", color="black", lw=0.9))
    ax.text(0, 20, "longarina", ha="center", va="center", fontsize=FS)
    ax.text(-52, -28, "travessa", ha="left", va="center", fontsize=FS, bbox=dict(facecolor="white", edgecolor="none", pad=1.0))
    ax.set_xlim(-64, 164)
    ax.set_ylim(-44, 46)
    ax.set_aspect("auto")
    ax.axis("off")
    return salva(fig, "s-neoprene", larg)


if __name__ == "__main__":
    fig_tb450()
    fig_tb450_vista()
    fig_neoprene()
