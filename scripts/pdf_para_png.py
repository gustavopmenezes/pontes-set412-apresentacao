"""Renderiza cada página do PDF exportado em PNG (1920 px de largura) para a conferência visual.

Uso:  python -B -X utf8 scripts/pdf_para_png.py
Saída: _conferencia/slide-NN.png (pasta fora do git). Também informa páginas, proporção e fontes embutidas.
"""
from pathlib import Path
import pymupdf

RAIZ = Path(__file__).resolve().parent.parent
PDF = RAIZ / "apresentacao-final.pdf"
SAIDA = RAIZ / "_conferencia"


def main():
    SAIDA.mkdir(exist_ok=True)
    doc = pymupdf.open(PDF)
    fontes = set()
    for i, pag in enumerate(doc, 1):
        z = 1920 / pag.rect.width
        pag.get_pixmap(matrix=pymupdf.Matrix(z, z)).save(SAIDA / f"slide-{i:02d}.png")
        for f in pag.get_fonts(full=True):
            fontes.add((f[3], f[2], "embutida" if f[0] else "nao embutida"))
    p0 = doc[0].rect
    print(f"paginas: {len(doc)}  tamanho: {p0.width:.0f} x {p0.height:.0f} pt  proporcao: {p0.width / p0.height:.4f} (16:9 = {16 / 9:.4f})")
    for f in sorted(fontes):
        print("fonte:", *f)


if __name__ == "__main__":
    main()
