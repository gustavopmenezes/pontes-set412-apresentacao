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


ROT = {
    "pt": dict(fren="frenagem", temp="temperatura", tb="frenagem do TB-450", junta="junta", ce="de E1"),
    "en": dict(fren="braking", temp="temperature", tb="TB-450 braking", junta="joint", ce="from E1"),
    "es": dict(fren="frenado", temp="temperatura", tb="frenado del TB-450", junta="junta", ce="desde E1"),
    "fr": dict(fren="freinage", temp="température", tb="freinage du TB-450", junta="joint", ce="depuis E1"),
    "ru": dict(fren="торможение", temp="температура", tb="торможение TB-450", junta="шов", ce="от E1"),
}


def num(v, d, l):
    s = br(v, d)
    if l == "en":
        s = s.replace(".", "#").replace(",", ".").replace("#", ",")
    elif l in ("fr", "ru", "es"):
        s = s.replace(".", " ")
    return s


def fig_horiz(l="pt"):
    r = ROT[l]
    larg, alt = 920, 280
    fig, ax = nova(larg, alt)
    ax.set_position([0, 0, 1, 1])
    yt = 0.0
    ax.add_patch(patches.Rectangle((-1, yt), 48, 1.2, facecolor="#e4e4e4", edgecolor="black", lw=1.2))   # tabuleiro
    for a, x in XS.items():
        if a == "E1":
            ax.add_patch(patches.Polygon([[-3.5, -5.0], [0.6, -5.0], [0.6, -0.15], [-3.5, -0.15]], closed=True, facecolor="#cfcfcb", edgecolor="black", lw=1.0))
        else:
            ax.add_patch(patches.Rectangle((x - 0.5, -5.0), 1.0, 4.1, facecolor="#cfcfcb", edgecolor="black", lw=1.0))
            ax.add_patch(patches.Rectangle((x - 1.6, -0.95), 3.2, 0.8, facecolor="#cfcfcb", edgecolor="black", lw=1.0))
        ax.add_patch(patches.Rectangle((x - 0.35, -0.15), 0.7, 0.15, facecolor="#26282c"))
        ax.text(x, -5.15, a, ha="center", va="top", fontsize=FS, fontweight="bold")
        f = TOTAL[a]
        comp = 1.2 + f / 22
        ax.annotate("", xy=(x + 0.8, -2.0), xytext=(x + 0.8 + comp, -2.0),
                    arrowprops=dict(arrowstyle="-|>", color=VERM, lw=2.2, mutation_scale=14))
        ax.text(x + 1.0 + comp, -2.0, f"{num(f, 0, l)} kN", ha="left", va="center", fontsize=FS, color=VERM, fontweight="bold")
        ax.text(x + 1.0, -3.1, f"{r['fren']} {num(FREN_AP[a], 0, l)}\n{r['temp']} {num(TEMP[a], 0, l)}", ha="left", va="top", fontsize=FS, color=CINZ, linespacing=1.1)
    # centro elástico: marcador sobre o tabuleiro, tracejado até os apoios, chamada e distâncias a cada apoio
    ax.plot([XCE, XCE], [1.2, -8.9], color=AZUL, lw=1.4, ls=(0, (5, 4)), zorder=4)
    ax.plot([XCE], [0.6], marker="*", ms=19, color=AZUL, mec="white", mew=0.8, zorder=6)
    ax.annotate(f"$x_{{CE}}$ = {num(XCE, 1, l)} m {r['ce']}", xy=(XCE + 0.3, 1.0), xytext=(30.5, 3.0), ha="left", va="center", fontsize=FS, color=AZUL,
                arrowprops=dict(arrowstyle="-|>", color=AZUL, lw=1.3, mutation_scale=12, connectionstyle="arc3,rad=0.2"))
    for a, x in XS.items():
        yc = -7.0 if a != "P2" else -8.6
        ax.annotate("", xy=(x, yc), xytext=(XCE, yc), arrowprops=dict(arrowstyle="<|-|>", color=AZUL, lw=1.0, mutation_scale=9, shrinkA=0, shrinkB=0))
        ax.plot([x, x], [yc - 0.4, yc + 0.4], color=AZUL, lw=1.0)
        ax.text((x + XCE) / 2 + (0 if a != "P1" else 2.6), yc - 0.35, f"{num(abs(x - XCE), 1, l)} m", ha="center", va="top", fontsize=FS, color=AZUL)
    ax.text(0, 4.1, f"{r['tb']}: {num(FREN, 0, l)} kN", ha="left", va="center", fontsize=FS, color=VERM)
    ax.annotate("", xy=(25, 4.1), xytext=(20.5, 4.1), arrowprops=dict(arrowstyle="-|>", color=VERM, lw=2.4, mutation_scale=15))
    ax.text(47.5, 0.6, r["junta"], ha="left", va="center", fontsize=FS, color=CINZ)
    ax.set_xlim(-4, 60)
    ax.set_ylim(-10.7, 4.7)
    ax.axis("off")
    return salva(fig, "s-horiz" if l == "pt" else f"s-horiz.{l}", larg)


if __name__ == "__main__":
    print("K kN/m", {a: round(K[a] * 100) for a in K}, "xce", round(XCE, 2))
    print({a: (round(K[a] / SK * 100, 1), round(FREN_AP[a], 1), round(TEMP[a], 1), round(TOTAL[a], 1), round(GAMA[a], 3)) for a in K})
    for l in ROT:
        fig_horiz(l)
