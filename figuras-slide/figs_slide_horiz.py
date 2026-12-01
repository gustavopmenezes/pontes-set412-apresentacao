"""Forças horizontais longitudinais no trecho contínuo E1-P1-P2 (46 m), pelo método das Aulas 12 e 13 e da
Atividade 3: frenagem distribuída pelas rigidezes (aparelho de neoprene em série com o pilar) e temperatura e
retração a partir do centro elástico, perto de P1. Mesmas rigidezes do confere_numeros.py (_neoprene).
Uso:  python -B -X utf8 figs_slide_horiz.py
"""
import math

import matplotlib.patches as patches

from comum import CINZ, FS, VERM, AZUL, br, estilo, nova, salva

estilo()

KN = 0.1 * 900 / 3.6                                    # kN/cm por aparelho (G = 0,1 kN/cm², 30 × 30, h = 3,6 cm)
I = math.pi * 100 ** 4 / 64
KP1 = 3 * 3 * 3060 * I / 573 ** 3
KP2 = 3 * 3 * 3060 * I / 589 ** 3
K = {"E1": 6 * KN, "P1": 1 / (1 / (12 * KN) + 1 / KP1), "P2": 1 / (1 / (6 * KN) + 1 / (KP2 / 2))}
FREN = 165.0
D = FREN / sum(K.values())
FREN_AP = {a: K[a] * D for a in K}
TEMP = {"E1": K["E1"] * 0.69 + 1e-9, "P1": 0.0, "P2": K["P2"] * 0.69}
TOTAL = {a: FREN_AP[a] + TEMP[a] for a in K}


def fig_horiz():
    larg, alt = 920, 250
    fig, ax = nova(larg, alt)
    ax.set_position([0, 0, 1, 1])
    xs = {"E1": 0, "P1": 23, "P2": 46}
    yt = 0.0
    ax.add_patch(patches.Rectangle((-1, yt), 48, 1.2, facecolor="#e4e4e4", edgecolor="black", lw=1.2))   # tabuleiro
    for a, x in xs.items():
        if a == "E1":
            ax.add_patch(patches.Polygon([[-3.5, -6.5], [0.6, -6.5], [0.6, -0.15], [-3.5, -0.15]], closed=True, facecolor="#cfcfcb", edgecolor="black", lw=1.0))
        else:
            ax.add_patch(patches.Rectangle((x - 0.5, -6.5), 1.0, 5.6, facecolor="#cfcfcb", edgecolor="black", lw=1.0))
            ax.add_patch(patches.Rectangle((x - 1.6, -0.95), 3.2, 0.8, facecolor="#cfcfcb", edgecolor="black", lw=1.0))
        ax.add_patch(patches.Rectangle((x - 0.35, -0.15), 0.7, 0.15, facecolor="#26282c"))
        ax.text(x, -7.2, a, ha="center", va="top", fontsize=FS, fontweight="bold")
        # força no apoio (seta horizontal abaixo do aparelho) e o valor
        f = TOTAL[a]
        comp = 1.2 + f / 22
        ax.annotate("", xy=(x + 0.8, -2.2), xytext=(x + 0.8 + comp, -2.2),
                    arrowprops=dict(arrowstyle="-|>", color=VERM, lw=2.2, mutation_scale=14))
        ax.text(x + 1.0 + comp, -2.2, f"{br(f, 0)} kN", ha="left", va="center", fontsize=FS, color=VERM, fontweight="bold")
        ax.text(x + 1.0, -3.4, f"frenagem {br(FREN_AP[a], 0)}" + (f"\ntemperatura {br(TEMP[a], 0)}" if TEMP[a] else ""),
                ha="left", va="top", fontsize=FS, color=CINZ, linespacing=1.1)
    # frenagem sobre o tabuleiro e temperatura
    ax.text(0, 3.4, f"frenagem do TB-450: {br(FREN, 0)} kN no trecho de 46 m", ha="left", va="center", fontsize=FS, color=VERM)
    ax.annotate("", xy=(42, 3.4), xytext=(32, 3.4), arrowprops=dict(arrowstyle="-|>", color=VERM, lw=2.4, mutation_scale=15))
    for x0, x1 in ((15.5, 3), (30.5, 43)):
        ax.annotate("", xy=(x1, 1.7), xytext=(x0, 1.7), arrowprops=dict(arrowstyle="-|>", color=AZUL, lw=1.4, mutation_scale=11, ls="--"))
    ax.text(23, 1.7, "temperatura e retração", ha="center", va="center", fontsize=FS, color=AZUL)
    ax.text(47.5, 0.6, "junta", ha="left", va="center", fontsize=FS, color=CINZ)
    ax.set_xlim(-4, 58)
    ax.set_ylim(-8.6, 4.2)
    ax.axis("off")
    return salva(fig, "s-horiz", larg)


if __name__ == "__main__":
    print({a: (round(FREN_AP[a], 1), round(TEMP[a], 1), round(TOTAL[a], 1)) for a in K})
    fig_horiz()
