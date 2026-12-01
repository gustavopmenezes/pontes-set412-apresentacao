"""Forças horizontais longitudinais no trecho contínuo E1-P1-P2 (46 m), pelo método da Atividade 3 e das Aulas 12 e 13:
rigidez de cada apoio (neoprene G·A/h em série com os pilares 3EI/L³; E1 só aparelhos), centro elástico, frenagem
distribuída pelas rigidezes e temperatura e retração a partir do centro elástico (forças que se equilibram entre si).
Hipóteses do exercício da Aula 13: G = 0,1 kN/cm², elastômero de 3,6 cm, E = 30.600 MPa, ΔT = 15 °C, εcs = 15e-5.
Mesmas contas do confere_numeros.py (_neoprene).  Uso:  python -B -X utf8 figs_slide_horiz.py
"""
import math

import matplotlib.patches as patches

from comum import AZUL, CINZ, FS, VERM, br, estilo, nova, salva

estilo()

KN = 0.1 * 900 / 3.6                                    # kN/cm por aparelho (G·A/h: 0,1 × 30 × 30 / 3,6)
I = math.pi * 100 ** 4 / 64
KP1 = 3 * 3 * 3060 * I / 573 ** 3                      # 3 pilares de P1, 3EI/L³ cada
KP2 = 3 * 3 * 3060 * I / 589 ** 3                      # 3 pilares de P2, divididos com o trecho P2-E2
K = {"E1": 6 * KN, "P1": 1 / (1 / (12 * KN) + 1 / KP1), "P2": 1 / (1 / (6 * KN) + 1 / (KP2 / 2))}
XS = {"E1": 0.0, "P1": 23.0, "P2": 46.0}
SK = sum(K.values())
XCE = sum(K[a] * XS[a] for a in K) / SK
FREN = 165.0
D = FREN / SK
FREN_AP = {a: K[a] * D for a in K}
EPS = 15e-5 + 15e-5
TEMP = {a: K[a] * EPS * abs(XS[a] - XCE) * 100 for a in K}
TOTAL = {a: FREN_AP[a] + TEMP[a] for a in K}
NAP = {"E1": 6, "P1": 12, "P2": 6}
GAMA = {a: TOTAL[a] / NAP[a] / KN / 3.6 for a in K}


def fig_horiz():
    larg, alt = 920, 270
    fig, ax = nova(larg, alt)
    ax.set_position([0, 0, 1, 1])
    yt = 0.0
    ax.add_patch(patches.Rectangle((-1, yt), 48, 1.2, facecolor="#e4e4e4", edgecolor="black", lw=1.2))   # tabuleiro
    for a, x in XS.items():
        if a == "E1":
            ax.add_patch(patches.Polygon([[-3.5, -6.5], [0.6, -6.5], [0.6, -0.15], [-3.5, -0.15]], closed=True, facecolor="#cfcfcb", edgecolor="black", lw=1.0))
        else:
            ax.add_patch(patches.Rectangle((x - 0.5, -6.5), 1.0, 5.6, facecolor="#cfcfcb", edgecolor="black", lw=1.0))
            ax.add_patch(patches.Rectangle((x - 1.6, -0.95), 3.2, 0.8, facecolor="#cfcfcb", edgecolor="black", lw=1.0))
        ax.add_patch(patches.Rectangle((x - 0.35, -0.15), 0.7, 0.15, facecolor="#26282c"))
        ax.text(x, -7.2, a, ha="center", va="top", fontsize=FS, fontweight="bold")
        f = TOTAL[a]
        comp = 1.2 + f / 22
        ax.annotate("", xy=(x + 0.8, -2.0), xytext=(x + 0.8 + comp, -2.0),
                    arrowprops=dict(arrowstyle="-|>", color=VERM, lw=2.2, mutation_scale=14))
        ax.text(x + 1.0 + comp, -2.0, f"{br(f, 0)} kN", ha="left", va="center", fontsize=FS, color=VERM, fontweight="bold")
        ax.text(x + 1.0, -3.1, f"frenagem {br(FREN_AP[a], 0)}\ntemperatura {br(TEMP[a], 0)}", ha="left", va="top", fontsize=FS, color=CINZ, linespacing=1.1)
    # centro elástico
    ax.plot([XCE], [0.6], marker="*", ms=17, color=AZUL, mec="white", mew=0.8, zorder=5)
    ax.annotate(f"centro elástico, a {br(XCE, 1)} m de E1", xy=(XCE, 1.2), xytext=(XCE, 2.2), ha="center", va="bottom", fontsize=FS, color=AZUL,
                arrowprops=dict(arrowstyle="-", color=AZUL, lw=1.0))
    ax.text(0, 3.9, f"frenagem do TB-450: {br(FREN, 0)} kN", ha="left", va="center", fontsize=FS, color=VERM)
    ax.annotate("", xy=(25, 3.9), xytext=(20.5, 3.9), arrowprops=dict(arrowstyle="-|>", color=VERM, lw=2.4, mutation_scale=15))
    ax.text(47.5, 0.6, "junta", ha="left", va="center", fontsize=FS, color=CINZ)
    ax.set_xlim(-4, 60)
    ax.set_ylim(-8.6, 4.7)
    ax.axis("off")
    return salva(fig, "s-horiz", larg)


if __name__ == "__main__":
    print("K kN/m", {a: round(K[a] * 100) for a in K}, "xce", round(XCE, 2))
    print({a: (round(K[a] / SK * 100, 1), round(FREN_AP[a], 1), round(TEMP[a], 1), round(TOTAL[a], 1), round(GAMA[a], 3)) for a in K})
    fig_horiz()
