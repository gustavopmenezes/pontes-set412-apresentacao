"""Envoltórias da longarina L1 (Entrega 3, revisão 2) e trem-tipo (Entrega 2) refeitos para slide.

As envoltórias saem do mesmo motor da Entrega 3 (envoltorias.modelo_longarina), importado só para leitura.
O trem-tipo repete os valores da figura fig_tt_simpl_longarina da Entrega 2 (figs_e2.py), tirados do params.py.
Uso:  python -B -X utf8 figs_slide_e3_e2.py
"""
import contextlib
import io
import sys

from comum import AZUL, CINZ, FILL, FS, PUENTES, VERM, br, estilo, nova, salva

sys.path.insert(0, str(PUENTES / "entrega-3" / "rev2" / "scripts"))
with contextlib.redirect_stdout(io.StringIO()):
    import params as P  # noqa: E402
    from envoltorias import modelo_longarina, secoes_longarina_grafico  # noqa: E402
    ENV = modelo_longarina(secoes=secoes_longarina_grafico())
estilo()

import matplotlib.patches as patches  # noqa: E402
import numpy as np  # noqa: E402

L = P.L_VAO


def brmil(v):
    return br(v, 0)


def serie(esforco):
    rows = ENV.linhas(esforco)
    x = np.array([r["x"] for r in rows])
    g = np.array([r["g"] for r in rows])
    return x, g, g + np.array([r["qphi_max"] for r in rows]), g + np.array([r["qphi_min"] for r in rows])


def cia(ax):
    """Faixa do CIA = 1,25: os 5 m junto da junta de P2 (x de 18 a 23 m), com tracejado onde o φ muda."""
    for xa in sorted(P.x_muda_phi()):
        ax.axvspan(xa, L, color="#d9dee6", alpha=0.55, lw=0, zorder=0)
        ax.axvline(xa, color="#333333", lw=1.2, ls="--", zorder=1)


def faixas_phi(ax, y):
    """Onde o coeficiente de impacto muda (a 5 m da junta de P2) e o valor de cada lado."""
    x_muda = sorted(P.x_muda_phi())
    cia(ax)
    tr = ax.get_xaxis_transform()
    ax.text(x_muda[0] / 2, y, f"φ = {br(P.PHI_CENTRO)}", transform=tr, ha="center", va="top", fontsize=FS)
    ax.text((x_muda[0] + L) / 2, y, br(P.PHI_JUNTA), transform=tr, ha="center", va="top", fontsize=FS)


def camadas(fig, ax, sobre, nome):
    """Grava <nome>-base.png (sem as curvas) e <nome>-linhas.png (só as curvas, fundo transparente), alinhadas."""
    from comum import DPI, SAIDA
    import matplotlib.artist as martist
    todos = [a for a in fig.findobj(martist.Artist) if a not in (fig, fig.patch)]
    for a in sobre:
        a.set_visible(False)
    fig.savefig(SAIDA / f"{nome}-base.png", dpi=DPI, facecolor="white")
    estado = {a: a.get_visible() for a in todos}
    for a in todos:
        a.set_visible(False)
    ax.set_visible(True)
    ax.patch.set_visible(False)
    for a in sobre:
        a.set_visible(True)
    fig.savefig(SAIDA / f"{nome}-linhas.png", dpi=DPI, transparent=True)
    for a, v in estado.items():
        a.set_visible(v)
    for a in sobre:
        a.set_visible(True)


def fig_env_m():
    fig, ax = nova(450, 260)
    sx, mg, mmax, mmin = serie("M")
    ax.plot([0, L], [0, 0], color="black", lw=1.4)
    sobre = [ax.fill_between(sx, mmin, mmax, color=FILL, alpha=0.6, lw=0)]
    sobre += ax.plot(sx, mmax, color=VERM, lw=2.6)
    sobre += ax.plot(sx, mg, color="black", lw=1.8, ls="--")
    ax.invert_yaxis()
    imax = int(np.argmax(mmax))
    sobre.append(ax.text(L / 2, mmax[imax] + 150, f"máximo: {brmil(mmax[imax])} kN·m", ha="center", va="top", fontsize=FS, color=VERM))
    i_meio = int(np.argmin(np.abs(sx - L / 2)))
    sobre.append(ax.text(L / 2, mg[i_meio] + 330, f"perm.: {brmil(mg[i_meio])} kN·m", ha="center", va="top", fontsize=FS, color="black"))
    faixas_phi(ax, 0.99)
    ax.set_ylabel("M (kN·m)", labelpad=1)
    ax.set_xticks([0, L / 2, 18, L])
    ax.set_xticklabels(["P1", br(L / 2, 1) + " m", "18 m", "P2"])
    ax.set_yticks([0, 2000, 4000])
    ax.set_yticklabels(["0", "2.000", "4.000"])
    ax.set_xlim(-0.5, L + 0.5)
    ax.set_ylim(mmax[imax] + 1500, -1500)
    fig.subplots_adjust(left=0.21, right=0.985, top=0.985, bottom=0.115)
    camadas(fig, ax, sobre, "s-e3-envM")
    return salva(fig, "s-e3-envM", 450)


def fig_env_v():
    fig, ax = nova(450, 260)
    sx, vg, vmax, vmin = serie("V")
    ax.plot([0, L], [0, 0], color="black", lw=1.4)
    sobre = [ax.fill_between(sx, vmin, vmax, color=FILL, alpha=0.6, lw=0)]
    sobre += ax.plot(sx, vg, color="black", lw=1.8, ls="--")
    sobre += ax.plot(sx, vmax, color=VERM, lw=2.6)
    sobre += ax.plot(sx, vmin, color=AZUL, lw=2.6)
    sobre.append(ax.text(0.5, vmax[0] + 90, f"{br(vmax[0], 0)} kN em P1", ha="left", va="bottom", fontsize=FS, color=VERM))
    sobre.append(ax.text(L - 0.5, vmin[-1] - 110, f"{br(vmin[-1], 0)} kN em P2", ha="right", va="top", fontsize=FS, color=AZUL))
    cia(ax)
    ax.text((18 + L) / 2, 0.99, "CIA", transform=ax.get_xaxis_transform(), ha="center", va="top", fontsize=FS)
    ax.set_ylabel("V (kN)", labelpad=1)
    ax.set_xticks([0, L / 2, 18, L])
    ax.set_xticklabels(["P1", br(L / 2, 1) + " m", "18 m", "P2"])
    ax.set_yticks([-1000, 0, 1000])
    ax.set_yticklabels(["−1.000", "0", "1.000"])
    ax.set_xlim(-0.5, L + 0.5)
    ax.set_ylim(vmin.min() - 520, vmax.max() + 520)
    fig.subplots_adjust(left=0.235, right=0.985, top=0.985, bottom=0.115)
    camadas(fig, ax, sobre, "s-e3-envV")
    return salva(fig, "s-e3-envV", 450)


def fig_trem_tipo():
    """Trem-tipo completo e simplificado da longarina L1 (valores da Entrega 2, sem o impacto)."""
    fig, (e1, e2) = nova(380, 150, ncols=2)
    lq, lv, h1, h2 = 4.2, 6.0, 0.95, 0.45
    x2, lt = lq + lv, 2 * 4.2 + 6.0

    def bloco(ax, x0, x1, h):
        ax.add_patch(patches.Rectangle((x0, 0), x1 - x0, h, facecolor=FILL, edgecolor=VERM, lw=1.2, hatch="||"))

    def setas(ax, base):
        for k in range(3):
            xq = lq + 1.5 + 1.5 * k
            ax.annotate("", xy=(xq, base + 0.05), xytext=(xq, 1.75), arrowprops=dict(arrowstyle="-|>", color=VERM, lw=2.0, mutation_scale=13))

    q1 = br(P.q1_LONG, 1)
    q2 = br(P.q2_LONG, 1)
    bloco(e1, 0, lq, h1)
    bloco(e1, lq, x2, h2)
    bloco(e1, x2, lt, h1)
    setas(e1, h2)
    e1.text(lt / 2, 1.95, f"3 × {br(P.Q1_LONG, 1)} kN", ha="center", va="bottom", fontsize=FS, color=VERM)
    e1.text(lt / 2, -0.25, f"{q1} e {q2} kN/m", ha="center", va="top", fontsize=FS, color=VERM)
    bloco(e2, 0, lt, h1)
    setas(e2, h1)
    e2.text(lt / 2, 1.95, f"3 × {br(P.Q2_LONG_SIMPL, 1)} kN", ha="center", va="bottom", fontsize=FS, color=VERM)
    e2.text(lt / 2, -0.25, f"{q1} kN/m", ha="center", va="top", fontsize=FS, color=VERM)
    for ax, tit in ((e1, "completo"), (e2, "simplificado")):
        ax.plot([-0.3, lt + 0.3], [0, 0], color="black", lw=1.4)
        ax.text(lt / 2, 3.25, tit, ha="center", va="bottom", fontsize=FS, color="black")
        ax.set_xlim(-1.2, lt + 1.2)
        ax.set_ylim(-1.55, 4.55)
        ax.axis("off")
    fig.subplots_adjust(0.0, 0.0, 1.0, 1.0, wspace=0.02)
    return salva(fig, "s-e2-trem-tipo", 380)


if __name__ == "__main__":
    fig_env_m()
    fig_env_v()
    fig_trem_tipo()
