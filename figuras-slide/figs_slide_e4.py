"""Figuras da Entrega 4 (revisão 3) refeitas para slide, com letra de 18 px e menos rótulos.

Adaptação de entrega-4/rev3-desenhos/scripts/figs_e4.py (fig_secoes, fig_apoio, fig_escalonamento,
fig_estribos) e da folha 2/2 de forma (fig_forma_corte, fig_forma_elev, fig_estribo_detalhe). Os números saem do mesmo motor (dimensionamento.py), importado só para leitura.
Uso:  python -B -X utf8 figs_slide_e4.py
"""
import contextlib
import io
import math
import sys

from comum import AZUL, CINZ, CONCR, FILLB, FS, LAJE, PUENTES, VERM, br, estilo, nova, salva

# motor do detalhamento final (cópia da rev3 com o estribo da mesa pela mísula superior e 2 Ø 10 por face)
sys.path.insert(0, str(PUENTES / "entrega-final" / "scripts" / "e4_prancha"))
with contextlib.redirect_stdout(io.StringIO()):
    import dimensionamento as D  # noqa: E402
    import params as P  # noqa: E402
    import figs_e4 as F  # noqa: E402  (só as funções de desenho; não grava nada ao importar)
    R = D.dimensionar()

estilo()
import matplotlib.patches as patches  # noqa: E402
import numpy as np  # noqa: E402

DIAM = "Ø"


def fig_secoes():
    """As três seções de estudo, com o arranjo real das barras; só o título e a armadura de cada uma."""
    fade, barras = R["fade"], R["emendas"]["barras"]
    x_ap = P.L_VAO - D.X_FACE_APOIO
    dados = [("apoio", x_ap, R["n_apoio"], "A-A: apoio"),
             ("int", D.X_INT, R["n_ef"]["int"], f"B-B: {br(D.X_INT, 2)} m"),
             ("meio", D.X_MEIO, R["n_max"], "C-C: meio")]
    fig, axs = nova(470, 400, ncols=3)
    meia = 58.0
    for ax, (k, xs_, nb, tit) in zip(axs, dados):
        ax.add_patch(patches.Polygon(F.poligono_viga(), closed=True, facecolor=CONCR, edgecolor="black", lw=1.2))
        ax.add_patch(patches.Polygon(F.poligono_viga(), closed=True, facecolor="none", edgecolor="#b4b4b0", hatch="///", lw=0))   # concreto em corte
        ax.add_patch(patches.Rectangle((-meia, D.H_VIGA), 2 * meia, D.H_LAJE, facecolor=LAJE, edgecolor="black", lw=1.0))
        its = D.fi25_em(barras, xs_)
        pos = [(it["x"], it["y"]) for it in its if not it["trasp"]]
        trp = [(it["x"], it["y"]) for it in its if it["trasp"]]
        assert len(pos) == nb
        F.desenha_armaduras(ax, nb, lw_est=1.3, pos=pos, trasp=trp, aum=0.9)
        s = fade[k]["s_zona"]
        ax.text(0, D.H_TOT + 86, tit, ha="center", va="bottom", fontsize=FS)
        ax.text(0, D.H_TOT + 48, f"{nb} {DIAM} 25", ha="center", va="bottom", fontsize=FS, color=VERM, fontweight="bold")
        ax.text(0, D.H_TOT + 10, f"{DIAM} 10 c/{F.fmt_s(s)}", ha="center", va="bottom", fontsize=FS, color=VERM)
        ax.set_xlim(-meia - 6, meia + 6)
        ax.set_ylim(-6, D.H_TOT + 126)
        ax.set_aspect("equal")
        ax.axis("off")
    fig.subplots_adjust(0.0, 0.0, 1.0, 1.0, wspace=0.0)
    return salva(fig, "s-e4-secoes", 470)


def fig_apoio():
    """Ponta da viga sobre o aparelho de P2, com a ancoragem reta."""
    anc = R["anc"]
    s_ponta, s_ap, s_face = D.X_PONTA * 100.0, D.X_APARELHO * 100.0, D.X_FACE_APOIO * 100.0
    b_ap, s_barra = D.B_APARELHO * 100.0, D.X_BARRA_PONTA * 100.0
    s_ini, s_fim = 118.0, -32.0
    y_ini, y_fim = -47.0, 43.0
    larg = 360
    fig, ax = nova(larg, larg * (y_fim - y_ini) / (s_ini - s_fim))

    def X(s):
        return -s
    xa, xb, ytop = X(s_ini - 2), X(s_ponta), 40.0
    ax.add_patch(patches.Rectangle((xa, 0), xb - xa, ytop, facecolor=CONCR, edgecolor="none"))
    ax.plot([xb, xb], [0, ytop], color="black", lw=1.6)
    ax.plot([xa, xb], [0, 0], color="black", lw=1.6)
    ax.add_patch(patches.Rectangle((X(s_face), -5), b_ap, 5, facecolor="#9A9A9A", edgecolor="black", lw=1.0))
    ax.add_patch(patches.Rectangle((X(s_face) - 6, -13), b_ap + 12, 8, facecolor="white", edgecolor="black", lw=1.0, hatch="////"))
    ax.plot([X(0), X(0)], [y_ini + 1, y_fim - 1], color=CINZ, lw=1.0, ls="-.")
    s_e = D.X_EST_INI * 100.0
    while s_e < s_ini - 4:
        ax.plot([X(s_e), X(s_e)], [F.Y_EST_TALAO[0], ytop], color=VERM, lw=0.8, alpha=0.6)
        s_e += R["zonas"][0][2]
    for i, _nc in enumerate(D.camadas_de(R["n_apoio"])):
        y = D.Y1_CAM + i * D.DY_CAM
        ax.plot([xa, X(s_barra)], [y, y], color=VERM, lw=4.0, solid_capstyle="butt")

    def cota(x0, x1, y, txt):
        ax.annotate("", xy=(x1, y), xytext=(x0, y), arrowprops=dict(arrowstyle="<|-|>", color=CINZ, lw=0.9, mutation_scale=9, shrinkA=0, shrinkB=0))
        ax.text((x0 + x1) / 2, y, txt, ha="center", va="center", fontsize=FS, color=CINZ, bbox=dict(facecolor="white", edgecolor="none", pad=0.8))
    y1, y2, y3 = -21.0, -31.0, -41.0
    cota(X(s_face), X(s_barra), y1, br(anc["disp"], 0))
    cota(X(s_face), X(s_ponta), y2, br((D.X_FACE_APOIO - D.X_PONTA) * 100, 0))
    cota(X(s_ap), X(0), y3, br(s_ap, 0))
    for s, y0, yb in ((s_face, -5, y2 - 1.5), (s_barra, D.Y1_CAM, y1 - 1.5), (s_ponta, 0, y2 - 1.5), (s_ap, -13, y3 - 1.5)):
        ax.plot([X(s), X(s)], [yb, y0], color=CINZ, lw=0.6)
    lbn = anc["lb_nec_reta"]
    yl = 32.5
    ax.annotate("", xy=(X(s_face - lbn), yl), xytext=(X(s_face), yl), arrowprops=dict(arrowstyle="<|-|>", color=VERM, lw=1.1, mutation_scale=9, shrinkA=0, shrinkB=0))
    ax.plot([X(s_face), X(s_face)], [-5, yl + 3], color=VERM, lw=0.8, ls=":")
    ax.plot([X(s_face - lbn), X(s_face - lbn)], [yl - 3, yl + 3], color=VERM, lw=0.8)
    ax.text(X(s_face + 3), yl, f"ℓ$_{{b,nec}}$ = {br(lbn, 1)}", ha="right", va="center", fontsize=FS, color=VERM, bbox=dict(facecolor=CONCR, edgecolor="none", pad=1.0))
    ax.text(X(84), 20.5, f"{R['n_apoio']} {DIAM} 25 retas", ha="center", va="center", fontsize=FS, color=VERM, bbox=dict(facecolor=CONCR, edgecolor="none", pad=1.0))
    ax.text(X(s_face) - 9.0, -13.5, f"aparelho\n{br(b_ap, 0)} × {br(b_ap, 0)}", ha="right", va="center", fontsize=FS, color="black", linespacing=1.0)
    ax.set_xlim(X(s_ini), X(s_fim))
    ax.set_ylim(y_ini, y_fim)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.subplots_adjust(0.0, 0.0, 1.0, 1.0)
    return salva(fig, "s-e4-apoio", larg)


def fig_escalonamento():
    """Diagrama decalado da meia-viga e as barras de Ø 25."""
    esc = R["esc"]
    ts, As_nec, As_dec = esc["xm"], esc["As_nec"], esc["As_dec"]
    cap = R["cob_flexao"]["cap"]
    Ab = D.AS1[D.PHI_L]
    L2 = P.L_VAO / 2
    fig, (ax, axb) = nova(460, 430, nrows=2, sharex=True, gridspec_kw=dict(height_ratios=[1.55, 1.0]))
    ax.fill_between(ts, 0, cap, color=CONCR, lw=0)
    ax.plot(ts, As_nec, color=VERM, lw=1.3, ls="--", label="necessária")
    ax.plot(ts, As_dec, color=VERM, lw=2.6, label="decalada")
    ax.plot(ts, cap, color="black", lw=1.8, label="disponível")
    grupos = sorted(R["grupos"], key=lambda g: g[1])
    for c in esc["cortes"]:
        ax.axvline(c["x_ini"], color=CINZ, lw=0.8, ls=":")
    sec = ax.secondary_yaxis("right")
    sec.set_yticks([R["n_apoio"] * Ab, R["n_max"] * Ab])
    sec.set_yticklabels([f"{R['n_apoio']} {DIAM} 25", f"{R['n_max']} {DIAM} 25"])
    ax.set_yticks([0, 40, 80])
    ax.set_ylabel("A$_s$ (cm²)", labelpad=1)
    ax.set_ylim(0, 96)
    ax.legend(loc="lower right", framealpha=0.95, borderaxespad=0.2, handlelength=1.3, labelspacing=0.15, borderpad=0.25, handletextpad=0.4)
    n = len(grupos)
    for i, (ng, x0, x1, comp) in enumerate(grupos):
        y = n - i
        xm0 = min(x0, P.L_VAO - x1)
        axb.plot([xm0, L2], [y, y], color=VERM, lw=3.2, solid_capstyle="butt")
        axb.plot([xm0, xm0], [y - 0.22, y + 0.22], color=VERM, lw=1.6)
        txt = f"{ng} corridas" if xm0 <= D.X_FACE_APOIO else f"2 de {br(comp, 2)} m"
        axb.text(L2 - 0.15, y + 0.12, txt, ha="right", va="bottom", fontsize=FS)
    axb.set_ylim(0.6, n + 0.95)
    axb.set_yticks([])
    for sp in ("left", "right", "top"):
        axb.spines[sp].set_visible(False)
    axb.set_xlabel("distância ao apoio (m)", labelpad=1)
    axb.set_xlim(0, L2 + 0.05)
    axb.set_xticks([0, 4, 8, L2])
    axb.set_xticklabels(["0", "4", "8", br(L2, 1)])
    fig.subplots_adjust(left=0.135, right=0.80, top=0.985, bottom=0.115, hspace=0.06)
    return salva(fig, "s-e4-escalonamento", 460)


def fig_estribos():
    """Armadura transversal necessária × adotada ao longo do vão."""
    Ed = R["Ed"]
    xs, L, req = Ed["xs"], P.L_VAO, R["req_det"]
    fig, ax = nova(440, 250)
    xs_f = np.unique(np.concatenate([np.linspace(0, L, 2301)] + [[a - 1e-6, a + 1e-6, L - a - 1e-6, L - a + 1e-6] for a, _b, _s in R["zonas"]]))
    xs_f = xs_f[(xs_f >= 0) & (xs_f <= L)]
    efet = np.array([D.asw_efetiva_em(R["zonas"], float(x))[0] for x in xs_f])
    ax.fill_between(xs_f, 0, efet, color=FILLB, lw=0)
    ax.plot(xs_f, efet, color=AZUL, lw=2.2, label="adotada")
    ax.plot(xs, req, color=VERM, lw=2.2, label="necessária")
    # espaçamento escrito só nos trechos do lado de P1 e no do meio (do outro lado é igual)
    for a, b, s in R["zonas"]:
        asw = 2 * D.AS1[D.PHI_EST] * 100.0 / s
        xm = (a + b) / 2 if b < L / 2 - 1e-9 else L / 2
        ha, y = "center", asw + 0.35
        if abs(s - 12.5) < 1e-9:
            xm, ha, y = b + 0.25, "left", asw + 1.1      # trecho estreito: texto à direita do degrau
        elif abs(s - 15.0) < 1e-9:
            xm, ha, y = a + 0.2, "left", asw + 0.3       # idem, a partir do começo do trecho
        ax.text(xm, y, f"c/{F.fmt_s(s)}", ha=ha, va="bottom", fontsize=FS, color=AZUL)
    ax.set_xticks([0, 5, 10, 15, 20, L])
    ax.set_xticklabels(["P1", "5", "10", "15", "20", "P2"])
    ax.set_yticks([0, 5, 10, 15])
    ax.set_ylabel("A$_{sw}$/s (cm²/m)", labelpad=1)
    ax.set_xlim(-0.4, L + 0.4)
    ax.set_ylim(0, 21.5)
    ax.grid(axis="y", color="#DDDDDD", lw=0.6)
    ax.legend(loc="upper center", bbox_to_anchor=(0.62, 1.0), framealpha=0.95, borderaxespad=0.15, handlelength=1.2, labelspacing=0.1, borderpad=0.2, handletextpad=0.4)
    fig.subplots_adjust(left=0.135, right=0.99, top=0.985, bottom=0.115)
    return salva(fig, "s-e4-estribos", 440)


# ---------------------------------------------------------------- revisão 3: forma e estribos
def _cota_h(ax, x0, x1, y, txt, lado="cima", cor=CINZ, fundo=False):
    """Cota horizontal com traço oblíquo nas pontas; texto acima, abaixo ou sobre a linha (fundo branco)."""
    ax.plot([x0, x1], [y, y], color=cor, lw=0.8)
    for x in (x0, x1):
        ax.plot([x - 1.6, x + 1.6], [y - 1.6, y + 1.6], color=cor, lw=1.2)
    if txt:
        if fundo:
            ax.text((x0 + x1) / 2, y, txt, ha="center", va="center", fontsize=FS, color=cor,
                    bbox=dict(facecolor="white", edgecolor="none", pad=0.6))
        else:
            ax.text((x0 + x1) / 2, y + (1.5 if lado == "cima" else -1.5), txt, ha="center",
                    va="bottom" if lado == "cima" else "top", fontsize=FS, color=cor)


def _cadeia_v(ax, ys, x, lado="dir", cor=CINZ):
    ax.plot([x, x], [ys[0], ys[-1]], color=cor, lw=0.8)
    for y in ys:
        ax.plot([x - 1.6, x + 1.6], [y - 1.6, y + 1.6], color=cor, lw=1.2)
    for a, b in zip(ys[:-1], ys[1:]):
        ax.text(x + (2.5 if lado == "dir" else -2.5), (a + b) / 2, br(b - a, 0),
                ha="left" if lado == "dir" else "right", va="center", fontsize=FS, color=cor)


def fig_forma_corte():
    """Corte A-A da forma (seção constante), cotado em cm, como na folha 2/2."""
    larg, alt = 300, 430
    fig, ax = nova(larg, alt)
    ax.set_position([0, 0, 1, 1])
    Hv, Hl = D.H_VIGA, D.H_LAJE
    ys = [s[0] for s in D.SEGMENTOS[:-1]] + [Hv]                 # 0, 25, 55, 158, 179, 195
    bm, bw, bt = D.B_MESA, D.BW, D.B_TALAO
    ax.add_patch(patches.Polygon(F.poligono_viga(), closed=True, facecolor=CONCR, edgecolor="black", lw=1.8))
    xl = 62.0
    for y, lw_ in ((Hv, 0.9), (Hv + D.H_PRELAJE, 0.6), (Hv + Hl, 0.9)):
        ax.plot([-xl, xl], [y, y], color=CINZ, lw=lw_, ls=(0, (5, 3)))
    for sx in (-1, 1):
        ax.plot([sx * xl - 2, sx * xl + 2], [Hv - 3, Hv + Hl + 3], color=CINZ, lw=0.8)
    ax.text(0, Hv + Hl / 2, f"laje {br(D.H_PRELAJE, 0)} + {br(Hl - D.H_PRELAJE, 0)}", ha="center", va="center",
            fontsize=FS, color=CINZ)
    # mesa, em cima
    yt, yt2 = Hv + Hl + 12, Hv + Hl + 30
    xs = [-bm / 2, -bw / 2, bw / 2, bm / 2]
    for x in xs:
        base = Hv + Hl + 1
        ax.plot([x, x], [base, (yt2 if abs(x) > bw else yt) + 2], color=CINZ, lw=0.5)
    for a, b in zip(xs[:-1], xs[1:]):
        _cota_h(ax, a, b, yt, br(b - a, 0))
    _cota_h(ax, -bm / 2, bm / 2, yt2, br(bm, 0))
    # talão, embaixo
    yb2 = -14.0
    for x in (-bt / 2, bt / 2):
        ax.plot([x, x], [-1, yb2 - 2], color=CINZ, lw=0.5)
    _cota_h(ax, -bt / 2, bt / 2, yb2, br(bt, 0), lado="baixo")
    # alturas: à direita, a cadeia das partes; à esquerda, a viga e a laje
    xd = bm / 2 + 10
    larg_em = {0.0: bt / 2, 25.0: bt / 2, 55.0: bw / 2, 158.0: bw / 2, 179.0: bm / 2, 195.0: bm / 2}
    for y in ys:
        ax.plot([larg_em[y] + 1.5, xd + 1.5], [y, y], color=CINZ, lw=0.5)
    _cadeia_v(ax, ys, xd)
    xe = -bm / 2 - 20
    for y, xo in ((0.0, -bt / 2), (Hv + Hl, -xl)):
        ax.plot([xe - 1.5, xo - 1.5], [y, y], color=CINZ, lw=0.5)
    _cadeia_v(ax, [0.0, Hv, Hv + Hl], xe, lado="esq")
    ytopo, ybase = Hv + Hl + 48, -36.0
    esc = alt / (ytopo - ybase)
    ax.set_ylim(ybase, ytopo)
    meio = 6.0
    ax.set_xlim(meio - larg / esc / 2, meio + larg / esc / 2)
    ax.set_aspect("equal")
    ax.axis("off")
    return salva(fig, "s-e4-forma-corte", larg)


def fig_forma_elev():
    """Elevação da longarina, em escala, com aparelhos, transversinas e laje tracejadas e as cotas em m."""
    larg = 600
    Lv, Hv, Hl = D.L_VIGA_FIS * 100.0, D.H_VIGA, D.H_LAJE
    a_ap, b_ap = D.D_PONTA_APARELHO * 100.0, D.B_APARELHO * 100.0
    x_eixo = -D.X_PONTA * 100.0
    btr, htr = P.B_TRANSV * 100.0, P.H_TRANSV * 100.0
    x0, x1 = -70.0, Lv + 70.0
    y0, y1 = -280.0, 345.0
    esc = larg / (x1 - x0)
    fig, ax = nova(larg, (y1 - y0) * esc)
    ax.set_position([0, 0, 1, 1])
    ax.add_patch(patches.Rectangle((0, 0), Lv, Hv, facecolor="white", edgecolor="black", lw=2.2))
    for y in (D.SEGMENTOS[1][0], D.SEGMENTOS[-2][0]):      # limites do talão e da mesa, linha fina
        ax.plot([0, Lv], [y, y], color="black", lw=0.5)
    tr = dict(color=CINZ, lw=0.8, ls=(0, (5, 3)))
    ax.plot([-25, Lv + 25], [Hv + Hl, Hv + Hl], **tr)
    for t0 in (0.0, Lv / 2 - btr / 2, Lv - btr):
        ax.plot([t0, t0, t0 + btr, t0 + btr], [Hv, Hv - htr, Hv - htr, Hv], **tr)
    for xa in (a_ap, Lv - a_ap):
        ax.add_patch(patches.Rectangle((xa - b_ap / 2, -9), b_ap, 9, facecolor="#333333", edgecolor="none"))
    for xe, nome in ((x_eixo, "P1"), (Lv - x_eixo, "P2")):
        ax.plot([xe, xe], [-250, Hv + Hl + 40], color=CINZ, lw=0.7, ls=(0, (8, 3, 1.5, 3)))
        ax.text(xe, Hv + Hl + 44, nome, ha="center", va="bottom", fontsize=FS, color="black")
    ax.annotate(f"transversinas {br(btr, 0)} × {br(htr, 0)} cm", xy=(Lv / 2 - btr / 2, Hv - 20), xytext=(700, Hv + Hl + 8),
                ha="center", va="bottom", fontsize=FS, color=CINZ, arrowprops=dict(arrowstyle="-", color=CINZ, lw=0.8))
    ax.text(1830, Hv + Hl + 8, f"laje de {br(Hl, 0)} cm", ha="center", va="bottom", fontsize=FS, color=CINZ)
    # cotas
    r1, r2, r3 = -48.0, -145.0, -238.0
    for xa, xp in ((a_ap, 0.0), (Lv - a_ap, Lv)):
        ax.plot([xa, xa], [-10, r1 - 4], color=CINZ, lw=0.5)
        _cota_h(ax, min(xa, xp), max(xa, xp), r1, "")
    ax.text(a_ap + 25, r1, f"{br(a_ap, 0)} cm", ha="left", va="center", fontsize=FS, color=CINZ)
    ax.text(Lv - a_ap - 25, r1, f"{br(a_ap, 0)} cm", ha="right", va="center", fontsize=FS, color=CINZ)
    ax.text(Lv / 2, r1, f"aparelhos {br(b_ap, 0)} × {br(b_ap, 0)} cm", ha="center", va="center", fontsize=FS, color=CINZ)
    for xp in (0.0, Lv):
        ax.plot([xp, xp], [-2, r2 - 4], color=CINZ, lw=0.5)
    _cota_h(ax, 0, Lv, r2, f"{br(Lv / 100, 2)} m (viga pré-moldada)", fundo=True)
    _cota_h(ax, x_eixo, Lv - x_eixo, r3, f"{br(P.L_VAO, 2)} m (vão de cálculo, entre eixos)", fundo=True)
    ax.set_xlim(x0, x1)
    ax.set_ylim(y0, y1)
    ax.set_aspect("equal")
    ax.axis("off")
    return salva(fig, "s-e4-forma-elev", larg)


def fig_estribo_detalhe():
    """Seção do meio do vão com a alma encurtada: N7 em J (par espelhado) e N8 pela mísula, com chamadas."""
    larg, alt = 390, 400
    esc = 1.62
    corte0, corte1 = 92.0, 150.0
    dy = corte1 - corte0

    def T(y):
        return y if y <= corte0 else y - dy
    fig, ax = nova(larg, alt)
    ax.set_position([0, 0, 1, 1])
    Hv, Hl = D.H_VIGA, D.H_LAJE
    pol = [(x, T(y)) for x, y in F.poligono_viga()]
    ax.add_patch(patches.Polygon(pol, closed=True, facecolor=CONCR, edgecolor="black", lw=1.4))
    ax.add_patch(patches.Polygon(pol, closed=True, facecolor="none", edgecolor="#b4b4b0", hatch="///", lw=0))   # concreto em corte
    meia = 62.0
    ax.add_patch(patches.Rectangle((-meia, T(Hv)), 2 * meia, Hl, facecolor=LAJE, edgecolor="black", lw=1.0))
    yq = T(corte0)
    ax.add_patch(patches.Rectangle((-12, yq - 3), 24, 4, facecolor="white", edgecolor="none", zorder=4))
    zz = np.array([(-16, yq - 1), (-3, yq - 1), (-1, yq + 3), (1, yq - 5), (3, yq - 1), (16, yq - 1)])
    ax.plot(zz[:, 0], zz[:, 1], color="black", lw=1.0, zorder=5)
    # armadura que não é estribo, em cinza
    barras = R["emendas"]["barras"]
    for it in D.fi25_em(barras, D.X_MEIO):
        if not it["trasp"]:
            ax.add_patch(patches.Circle((it["x"], it["y"]), D.PHI_L / 2, facecolor="#4A4A4A", edgecolor="none", zorder=3))
    for x, y in F.PORTA + F.MISULA:
        ax.add_patch(patches.Circle((x, y), D.PHI_PORTA / 2 + 0.4, facecolor="#4A4A4A", edgecolor="none", zorder=3))
    for sx in (-1, 1):
        for y in F.Y_PELE:
            if y < corte0 - 3 or y > corte1 + 3:
                ax.add_patch(patches.Circle((sx * F.X_PELE, T(y)), D.PHI_PELE / 2 + 0.4, facecolor="white",
                                            edgecolor="#4A4A4A", lw=0.9, zorder=3))
    f11 = D.forma_n11_misula()                              # N11 pela mísula superior, ramos cruzados na alma
    ax.plot([p[0] for p in f11], [T(p[1]) for p in f11], color="#4A4A4A", lw=1.0, solid_joinstyle="miter")
    for x, y in D.barras_misula_sup():
        for sx in (-1, 1):
            ax.add_patch(patches.Circle((sx * x, T(y)), D.PHI_MISULA / 2 + 0.4, facecolor="#4A4A4A", edgecolor="none", zorder=3))
    # N8 primeiro, N7 por cima
    kw = dict(lw=2.4, solid_joinstyle="miter", solid_capstyle="butt", zorder=6)
    p8 = D.forma_n8()
    ax.plot([p[0] for p in p8], [T(p[1]) for p in p8], color=AZUL, **kw)
    for s in (1, -1):
        p7 = D.forma_n7(s)
        ax.plot([p[0] for p in p7], [T(p[1]) for p in p7], color=VERM, **kw)
    ponta = D.forma_n7(1)[0][1] - Hv                       # 17,5 cm acima do topo da viga
    seta = dict(arrowstyle="-|>", lw=1.0, mutation_scale=11, shrinkA=2, shrinkB=1)

    def chama(xy_t, xy_a, txt, cor, ha):
        ax.annotate(txt, xy=xy_a, xytext=xy_t, ha=ha, va="center", fontsize=FS, color=cor,
                    arrowprops=dict(color=cor, **seta), zorder=7)
    y_hook = T(D.forma_n7(1)[0][1])
    chama((-52, T(Hv) + Hl + 30), (-14, y_hook + 0.5), f"ponta do N7: {br(ponta, 1)} cm\nna laje, gancho de 90°", VERM, "center")
    chama((32, T(Hv) + Hl + 30), (6.5, T(172)), "N7 em J,\n2 por posição", VERM, "left")
    a8 = math.degrees(math.atan2(D.Y_PONTA_N8 - D.Y_JOELHO_N8, D.X_EST_TALAO + D.X_RAMO_ALMA))
    chama((36, T(118)), (6.5, D.Y_PONTA_N8 + 4), f"N8: gancho\nde {br(180 - (90 - a8), 0)}°", AZUL, "left")
    chama((-40, 64), (-17.5, 47), "N8 pela\nmísula", AZUL, "right")
    chama((38, 28), (D.X_EST_TALAO, 12), "pés do N7\ne base do N8", "black", "left")
    ax.set_xlim(-larg / 2 / esc, larg / 2 / esc)
    yb = -12.0
    ax.set_ylim(yb, yb + alt / esc)
    ax.set_aspect("equal")
    ax.axis("off")
    return salva(fig, "s-e4-estribo", larg)


if __name__ == "__main__":
    fig_forma_corte()
    fig_forma_elev()
    fig_estribo_detalhe()
    fig_secoes()
    fig_apoio()
    fig_escalonamento()
    fig_estribos()
