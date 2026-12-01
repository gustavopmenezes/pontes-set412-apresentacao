"""Comum às figuras para slide: tamanho físico igual ao de exibição e conferência da letra.

Regra: a figura é desenhada com 1 pt = 1 px lógico do slide (figsize = largura/72 × altura/72 polegadas).
Assim, uma fonte de 18 pt aparece com 18 px quando a imagem é mostrada na largura para a qual foi feita.
O PNG sai com 4 vezes essa resolução (288 dpi).
"""
from pathlib import Path
import sys

sys.dont_write_bytecode = True

import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.text import Text  # noqa: E402

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
PUENTES = RAIZ.parent
SAIDA = RAIZ / "public" / "img"
MINI = AQUI / "_miniaturas"
DPI = 288
FS = 18.0            # menor letra permitida, em px lógicos

VERM = "#C81414"
AZUL = "#1846B8"
CINZ = "#555555"
CONCR = "#E4E4E4"
LAJE = "#F2EEE2"
FILL = "#F6CACA"
FILLB = "#CFDAF3"

RC = {
    "font.family": "DejaVu Sans", "font.size": FS, "axes.labelsize": FS, "xtick.labelsize": FS,
    "ytick.labelsize": FS, "legend.fontsize": FS, "axes.titlesize": FS, "mathtext.default": "regular",
    "axes.linewidth": 1.0, "xtick.major.pad": 2, "ytick.major.pad": 2,
}


def estilo():
    """Aplica o estilo dos slides (chamar depois de importar scripts das entregas, que mexem no rcParams)."""
    plt.rcParams.update(RC)


estilo()


def br(v, d=2):
    if abs(round(v, d)) < 0.5 * 10 ** (-d):
        v = 0.0
    s = f"{v:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return s.replace("-", "−")


def nova(larg, alt, **kw):
    """Figura para ser mostrada com `larg` × `alt` px lógicos."""
    return plt.subplots(figsize=(larg / 72.0, alt / 72.0), facecolor="white", **kw)


def salva(fig, nome, larg):
    """Grava public/img/<nome>.png e uma miniatura na largura de exibição; devolve a menor letra em px lógicos."""
    fig.canvas.draw()
    menor, qual = 1e9, ""
    for t in fig.findobj(Text):
        if t.get_visible() and t.get_text().strip():
            if t.get_fontsize() < menor:
                menor, qual = t.get_fontsize(), t.get_text().strip().replace("\n", " ")[:30]
    larg_fig = fig.get_size_inches()[0] * 72.0
    menor_px = menor * larg / larg_fig
    SAIDA.mkdir(parents=True, exist_ok=True)
    MINI.mkdir(exist_ok=True)
    caminho = SAIDA / f"{nome}.png"
    fig.savefig(caminho, dpi=DPI, facecolor="white")
    fig.savefig(MINI / f"{nome}.png", dpi=72.0 * larg / larg_fig * 2, facecolor="white")   # 2× a largura de exibição
    w, h = fig.get_size_inches() * 72.0
    plt.close(fig)
    assert menor_px >= FS - 1e-6, f"{nome}: '{qual}' com {menor_px:.1f} px"
    print(f"{nome}.png: {w:.0f} × {h:.0f} px lógicos; menor letra {menor_px:.1f} px ({qual})")
    return caminho
