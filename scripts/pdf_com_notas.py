"""Monta o apresentacao-final-COM-NOTAS.pdf: uma página A4 por slide, com o slide em cima e a nota embaixo.

Uso:  python -B -X utf8 scripts/pdf_com_notas.py   (depois do pnpm export)

O slide entra como página vetorial do apresentacao-final.pdf. A nota vem do mesmo leitor do ROTEIRO.md
(gera_roteiro.slides), então o texto falado é o mesmo nos três lugares. Serve para imprimir ou ler no celular.
"""
from pathlib import Path
import html
import sys

import pymupdf

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gera_roteiro import slides, mmss  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
PDF = RAIZ / "apresentacao-final.pdf"
SAIDA = RAIZ / "apresentacao-final-COM-NOTAS.pdf"
FONTES = Path("C:/Windows/Fonts")  # Segoe UI; o MuPDF não lê os .woff do deck. Sem ela, cai na fonte sem serifa padrão.

LARG, ALT = pymupdf.paper_size("a4")
MARGEM = 36

CSS = """
@font-face { font-family: ss; src: url(segoeui.ttf); }
@font-face { font-family: ss; font-weight: bold; src: url(segoeuib.ttf); }
* { font-family: ss, sans-serif; color: #16181d; }
.cab { font-size: 10pt; color: #4b5563; margin: 0 0 4pt 0; }
.quem { font-size: 19pt; font-weight: bold; margin: 0; }
.tempo { font-size: 12pt; color: #4b5563; margin: 2pt 0 8pt 0; }
.apontar { font-size: 11.5pt; color: #4b5563; margin: 0 0 8pt 0; }
.fala { font-size: 15pt; line-height: 1.38; margin: 0 0 7pt 0; }
.deixa { font-size: 12.5pt; line-height: 1.3; margin: 8pt 0 0 0; padding-top: 6pt; border-top: 1px solid #1f2a37; }
b { font-weight: bold; }
"""


def frases(fala):
    """Uma frase por linha, para ler em voz alta sem se perder."""
    import re
    texto = " ".join(fala.split()).replace("[clique]", "|[clique]")
    partes = []
    for bloco in texto.split("|"):
        partes += re.split(r"(?<=[.!?])\s+(?=[A-ZÁÉÍÓÚÂÊÔÃÕ])", bloco.strip())
    saida = []
    for p in partes:
        if not p:
            continue
        if p.startswith("[clique]"):
            saida.append(f'<p class="fala"><b>(clique)</b> {html.escape(p[len("[clique]"):].strip())}</p>')
        else:
            saida.append(f'<p class="fala">{html.escape(p)}</p>')
    return "".join(saida)


def main():
    origem = pymupdf.open(PDF)
    lista = list(slides())
    if len(origem) != len(lista):
        sys.exit(f"ERRO: o PDF tem {len(origem)} páginas e o slides.md tem {len(lista)} slides. Rode o pnpm export antes.")
    doc = pymupdf.open()
    arq = pymupdf.Archive(str(FONTES)) if (FONTES / "segoeui.ttf").exists() else None
    acumulado = 0
    for n, (c, fala, deixa) in enumerate(lista, 1):
        tempo = 0 if c["apoio"] else int(c.get("tempo", 0))
        acumulado += tempo
        pag = doc.new_page(width=LARG, height=ALT)
        larg = LARG - 2 * MARGEM
        alt_slide = larg * origem[n - 1].rect.height / origem[n - 1].rect.width
        caixa = pymupdf.Rect(MARGEM, MARGEM, MARGEM + larg, MARGEM + alt_slide)
        pag.show_pdf_page(caixa, origem, n - 1)
        pag.draw_rect(caixa, color=(0.6, 0.6, 0.6), width=0.5)
        olho = "Capa" if n == 1 else c.get("olho", "")
        corpo = (
            f'<p class="cab">Slide {n} de {len(lista)} · {html.escape(olho)}</p>'
            f'<p class="quem">{html.escape(c.get("quem", ""))}</p>'
            + (f'<p class="tempo">slide de apoio, fora dos 7 minutos · quem responde</p>' if c["apoio"]
               else f'<p class="tempo">tempo {mmss(tempo)} · acumulado {mmss(acumulado)}</p>')
        )
        if c.get("mostrar"):
            corpo += f'<p class="apontar"><b>Apontar:</b> {html.escape(c["mostrar"])}</p>'
        corpo += frases(fala)
        if deixa:
            corpo += f'<p class="deixa"><b>Deixa:</b> {html.escape(deixa)}</p>'
        area = pymupdf.Rect(MARGEM, caixa.y1 + 14, LARG - MARGEM, ALT - MARGEM)
        sobra, escala = pag.insert_htmlbox(area, corpo, css=CSS, archive=arq, scale_low=0.7)
        if sobra < 0:
            sys.exit(f"ERRO: a nota do slide {n} não coube na página.")
        print(f"slide {n}: {c.get('quem', '')}, escala do texto {escala:.2f}")
    doc.set_metadata({"title": "Pontes de Concreto · Perfil 4 / Seção E0 · slides com notas do apresentador"})
    doc.save(SAIDA, garbage=4, deflate=True)
    print(f"{SAIDA.name}: {len(doc)} páginas")


if __name__ == "__main__":
    main()
