"""Gráficos do estudo paramétrico refeitos para slide, em preto e branco e com letra de 18 px.

Lê os arquivos de ../../estudo-parametrico (limite_degraus.csv e resultados.csv) sem rodar nem importar nada de lá.
Uso:  python -B -X utf8 figs_slide_estudo.py
"""
import csv

from comum import FS, PUENTES, br, estilo, nova, salva

estilo()
ESTUDO = PUENTES / "estudo-parametrico"


def num(s):
    s = (s or "").strip().replace(".", "").replace(",", ".") if "," in (s or "") else (s or "").strip()
    return float(s) if s else None


def le(nome):
    with open(ESTUDO / nome, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, delimiter=";"))


# ------------------------------------------------------------------ cascata do aço no limite
ROTULOS = {"a": "projeto", "b": "sem a\n18ª barra", "c": "ancoragem\nde 45 cm", "d": "estribos\najustados", "e": "CIA 1,0\nna viga", "f": "teto\nteórico"}


def fig_cascata():
    deg = le("limite_degraus.csv")
    custo = [num(d["custo_longarina"]) for d in deg]
    taxa = [num(d["taxa_kg_m3"]) for d in deg]
    bdi = [num(d["preco_longarina_com_BDI"]) for d in deg]
    n = len(deg)
    fig, ax = nova(920, 330)
    y0 = min(custo) - 2100
    for i, (d, c) in enumerate(zip(deg, custo)):
        if i:
            ant = custo[i - 1]
            hach = d["degrau"] == "f"
            ax.bar(i, ant - c, bottom=c, width=0.5, color="white" if hach else "0.72", edgecolor="0.25", lw=1.0, hatch="///" if hach else None, zorder=2)
            ax.plot([i - 1 + 0.36, i - 0.25], [ant, ant], color="0.35", lw=0.9, ls="--", zorder=1)
        ax.plot([i - 0.36, i + 0.36], [c, c], color="black", lw=5.0 if i == 0 else 3.4, solid_capstyle="butt", zorder=3)
        var = "" if i == 0 else f"\n{br((c / custo[0] - 1) * 100, 1)}%"
        ax.text(i, c - 230, f"R$ {br(c / 1000, 1)} mil" if i == 0 else f"{br(c / 1000, 1)} mil{var}", ha="center", va="top", fontsize=FS, linespacing=1.15,
                fontweight="bold" if i == 0 else "normal", zorder=4, bbox=dict(facecolor="white", edgecolor="none", pad=0.6, alpha=0.9))
    ax.set_xticks(range(n))
    ax.set_xticklabels([ROTULOS[d["degrau"]] for d in deg])
    ax.tick_params(axis="x", length=0, pad=4)
    ax.set_yticks([])
    for sp in ("left", "right", "top"):
        ax.spines[sp].set_visible(False)
    tr = ax.get_xaxis_transform()
    for i in range(n):
        ax.text(i, -0.30, f"{br(taxa[i], 1)} kg/m³", transform=tr, ha="center", va="top", fontsize=FS, color="0.25")
        if bdi[i]:
            ax.text(i, -0.44, f"BDI: {br(bdi[i] / 1000, 1)} mil", transform=tr, ha="center", va="top", fontsize=FS, color="0.25")
    ax.text(n - 0.45, max(custo) + 300, "custo direto por longarina (R$ mil)", ha="right", va="top", fontsize=FS, color="0.25")
    ax.set_xlim(-0.55, n - 0.45)
    ax.set_ylim(y0, max(custo) + 350)
    fig.subplots_adjust(left=0.005, right=0.995, top=0.985, bottom=0.36)
    return salva(fig, "s-estudo-cascata", 920)


# ------------------------------------------------------------------ custo por m² × vão
CURVAS = (("custo_super_m2", "superestrutura", "black", "-", "o"),
          ("custo_super_mont_m2", "com montagem", "0.35", "--", "s"),
          ("custo_total_m2", "com infraestrutura (estimada)", "black", ":", "^"))


def fronteira(res, chave):
    """Menor custo por divisão de vãos entre os casos que passam nas verificações da Entrega 4 (estribo até Ø 10),
    com o gabarito e com as longarinas a cada 2,0 a 3,0 m: o mesmo critério da fig4 do estudo."""
    out = {}
    for r in res:
        if r["estudo"] != "principal" or r["viavel_E4"] != "sim" or r["laje_na_faixa_E1"] != "sim":
            continue
        v = num(r[chave])
        if v is None:
            continue
        k = int(r["N_VAOS"])
        if k not in out or v < out[k][0]:
            out[k] = (v, r)
    return out


def fig_custo_vao():
    res = le("resultados.csv")
    ad = next(r for r in res if r["adotado"] == "sim" and r["estudo"] == "principal")
    fig, ax = nova(600, 380)
    vaos = None
    for chave, rot, cor, ls, mk in CURVAS:
        fr = fronteira(res, chave)
        vaos = sorted(fr, reverse=True)               # 8, 7, ... 3 vãos: vão crescente
        ys = [fr[k][0] for k in vaos]
        ax.plot(range(len(vaos)), ys, color=cor, ls=ls, lw=2.4, marker=mk, ms=8, mfc=cor, mec=cor, label=rot, zorder=3)
        i_ad = vaos.index(int(ad["N_VAOS"]))
        v_ad = num(ad[chave])
        assert abs(fr[int(ad["N_VAOS"])][0] - v_ad) < 0.005, (chave, fr[int(ad["N_VAOS"])][0], v_ad)
        ax.plot(i_ad, v_ad, marker="*", ms=24, mfc="white", mec="black", mew=1.8, ls="none", zorder=5)
        if chave != "custo_super_mont_m2":
            ax.text(i_ad - 0.12, v_ad + (150 if chave == "custo_total_m2" else -85), br(v_ad, 0), ha="right",
                    va="bottom" if chave == "custo_total_m2" else "top", fontsize=FS, fontweight="bold", zorder=6)
    ax.set_xticks(range(len(vaos)))
    ax.set_xticklabels([br(92.0 / k, 1) for k in vaos])
    ax.set_xlabel("vão (m), dividindo os 92 m", labelpad=1)
    ax.set_ylabel("R$ por m²", labelpad=6)
    ax.set_yticks([1000, 1500, 2000])
    ax.set_yticklabels(["1.000", "1.500", "2.000"])
    ax.set_ylim(650, 2950)
    ax.set_xlim(-0.3, len(vaos) - 0.7)
    ax.grid(axis="y", color="0.85", lw=0.7)
    for sp in ("right", "top"):
        ax.spines[sp].set_visible(False)
    h, l = ax.get_legend_handles_labels()
    ax.legend(h[::-1], l[::-1], loc="upper center", frameon=False, borderaxespad=0.0, handlelength=1.9, labelspacing=0.12, handletextpad=0.5)
    fig.subplots_adjust(left=0.185, right=0.985, top=0.99, bottom=0.135)
    return salva(fig, "s-estudo-custo-vao", 600)


# ------------------------------------------------------------------ mapa vão × altura
FAM_BASE = "I talão 60 (3 × 6 Ø25)"


def fig_mapa():
    """Custo da ponte por m² (com montagem e infraestrutura por hipótese) em cada vão e altura, com 6 longarinas e a
    seção da entrega. Branco: passa nas verificações e respeita o gabarito. Cinza: passa, mas o gabarito de 3,00 m
    não fecha. Hachurado: não passa nas verificações da Entrega 4."""
    import matplotlib.patches as patches
    res = [r for r in le("resultados.csv") if r["estudo"] == "principal" and r["familia"] == FAM_BASE and r["N_LONGARINAS"] == "6"]
    vaos = sorted({int(r["N_VAOS"]) for r in res if int(r["N_VAOS"]) >= 3}, reverse=True)
    alts = sorted({num(r["H_VIGA"]) for r in res})
    cel = {(int(r["N_VAOS"]), num(r["H_VIGA"])): r for r in res}
    fig, ax = nova(920, 400)
    for j, h in enumerate(alts):
        for i, k in enumerate(vaos):
            r = cel.get((k, h))
            passa = r is not None and r["passa_E4"] == "sim"
            gab = r is not None and r["gabarito_ok"] == "sim"
            v = num(r["custo_total_m2"]) if r is not None else None
            if passa and gab:
                fc, hat, cor = "white", None, "black"
            elif passa:
                fc, hat, cor = "0.80", None, "0.25"
            else:
                fc, hat, cor = "white", "////", None
            ax.add_patch(patches.Rectangle((i, j), 1, 1, facecolor=fc, edgecolor="0.45", lw=0.8, hatch=hat))
            if cor and v is not None:
                ad = r["adotado"] == "sim"
                ax.text(i + 0.5, j + 0.5, br(v, 0), ha="center", va="center", fontsize=FS, color=cor, fontweight="bold" if ad else "normal")
                if ad:
                    ax.add_patch(patches.Rectangle((i, j), 1, 1, fill=False, edgecolor="black", lw=3.5, zorder=5))
    ax.set_xlim(0, len(vaos))
    ax.set_ylim(0, len(alts))
    ax.set_xticks([i + 0.5 for i in range(len(vaos))])
    ax.set_xticklabels([f"{br(92.0 / k, 1)} m" for k in vaos])
    ax.set_yticks([j + 0.5 for j in range(len(alts))][::2])
    ax.set_yticklabels([br(h / 100, 2) for h in alts][::2])
    ax.tick_params(length=0)
    ax.set_ylabel("altura da viga (m)", labelpad=8)
    ax.xaxis.tick_top()
    for sp in ax.spines.values():
        sp.set_visible(False)
    fig.subplots_adjust(left=0.105, right=0.995, top=0.925, bottom=0.01)
    return salva(fig, "s-estudo-mapa", 920)


# ------------------------------------------------------------------ custo por m² em parcelas, e o efeito da altura
def fig_parcelas():
    """Esquerda: custo por m² do caso mais barato que passa em cada vão, empilhado em superestrutura, montagem e
    infraestrutura (hipótese). Direita: custo por m² × altura da viga em três vãos, com a seção da entrega."""
    res = le("resultados.csv")
    fr = fronteira(res, "custo_total_m2")
    vaos = sorted(fr, reverse=True)                                   # 8 ... 4 vãos: vão crescente
    sup = [num(fr[k][1]["custo_super_m2"]) for k in vaos]
    mon = [num(fr[k][1]["custo_super_mont_m2"]) - s for k, s in zip(vaos, sup)]
    inf = [num(fr[k][1]["custo_total_m2"]) - num(fr[k][1]["custo_super_mont_m2"]) for k in vaos]
    tot = [a + b + c for a, b, c in zip(sup, mon, inf)]
    ad = next(r for r in res if r["adotado"] == "sim" and r["estudo"] == "principal")
    i_ad = vaos.index(int(ad["N_VAOS"]))
    assert abs(tot[i_ad] - num(ad["custo_total_m2"])) < 0.01
    fig, (ax, bx) = nova(920, 360, ncols=2, gridspec_kw=dict(width_ratios=[1.45, 1.0]))
    x = list(range(len(vaos)))
    ax.stackplot(x, sup, mon, inf, colors=["0.45", "0.68", "0.88"], edgecolor="white", lw=0.8,
                 labels=["superestrutura", "montagem", "infraestrutura"])
    ax.plot(x, tot, color="black", lw=2.4, marker="o", ms=7, zorder=4)
    ax.plot(i_ad, tot[i_ad], marker="*", ms=24, mfc="white", mec="black", mew=1.8, ls="none", zorder=5)
    ax.text(i_ad, tot[i_ad] - 150, f"adotado:\n{br(tot[i_ad], 0)}", ha="center", va="top", fontsize=FS, fontweight="bold", linespacing=1.0)
    ax.text(0.15, tot[0] + 70, br(tot[0], 0), ha="left", va="bottom", fontsize=FS)
    ax.set_xticks(x)
    ax.set_xticklabels([br(92.0 / k, 1) for k in vaos])
    ax.set_xlabel("vão (m): os 92 m em 8, 7, 6, 5, 4 e 3 vãos", labelpad=1)
    ax.set_ylabel("custo direto (R$/m²)", labelpad=4)
    ax.set_yticks([0, 1000, 2000])
    ax.set_yticklabels(["0", "1.000", "2.000"])
    ax.set_ylim(0, 2750)
    ax.set_xlim(-0.15, len(vaos) - 0.85)
    for sp in ("right", "top"):
        ax.spines[sp].set_visible(False)
    h, l = ax.get_legend_handles_labels()
    ax.legend(h[::-1], l[::-1], loc="upper right", frameon=False, borderaxespad=0.0, handlelength=1.2,
              labelspacing=0.12, handletextpad=0.4)
    # direita: efeito da altura
    base = [r for r in res if r["estudo"] == "principal" and r["familia"] == FAM_BASE and r["N_LONGARINAS"] == "6"
            and r["passa_E4"] == "sim"]
    for k, ls, mk in ((6, ":", "s"), (5, "--", "^"), (4, "-", "o")):
        rr = sorted((r for r in base if int(r["N_VAOS"]) == k), key=lambda r: num(r["H_VIGA"]))
        hs = [num(r["H_VIGA"]) / 100 for r in rr]
        cs = [num(r["custo_total_m2"]) for r in rr]
        bx.plot(hs, cs, color="black", ls=ls, lw=1.8, zorder=3)
        for r, hh, c in zip(rr, hs, cs):
            ok = r["gabarito_ok"] == "sim"
            bx.plot(hh, c, marker=mk, ms=8, mfc="black" if ok else "white", mec="black", mew=1.4, ls="none", zorder=4)
        bx.text(hs[-1] + 0.05, cs[-1], f"{br(92.0 / k, 1)} m", ha="left", va="center", fontsize=FS)
    bx.plot(num(ad["H_VIGA"]) / 100, num(ad["custo_total_m2"]), marker="*", ms=24, mfc="white", mec="black", mew=1.8,
            ls="none", zorder=5)
    bx.set_xlabel("altura da viga (m)", labelpad=1)
    bx.set_xticks([1.5, 1.95, 2.55])
    bx.set_xticklabels(["1,50", "1,95", "2,55"])
    bx.set_yticks([1700, 1900, 2100])
    bx.set_yticklabels(["1.700", "1.900", "2.100"])
    bx.set_xlim(1.4, 3.0)
    bx.set_ylim(1580, 2230)
    bx.grid(axis="y", color="0.85", lw=0.7)
    for sp in ("right", "top"):
        bx.spines[sp].set_visible(False)
    fig.subplots_adjust(left=0.105, right=0.995, top=0.985, bottom=0.135, wspace=0.28)
    return salva(fig, "s-estudo-parcelas", 920)


if __name__ == "__main__":
    import sys
    if sys.argv[1:] == ["cascata"]:
        fig_cascata()
    else:
        fig_parcelas()
        fig_cascata()
        fig_custo_vao()
        fig_mapa()
