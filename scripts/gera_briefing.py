"""Gera o BRIEFING.pdf (uma página A4, ou duas: a segunda com o que o professor comentou) a partir do BRIEFING.md, pelo Edge sem janela.

Uso:  python -B -X utf8 scripts/gera_briefing.py

O BRIEFING.md é escrito à mão. Os números dele passam pelo confere_numeros.py, e os tempos da tabela
são comparados aqui com os do slides.md. O script falha se o PDF não tiver exatamente uma página.
"""
from pathlib import Path
import re
import subprocess
import sys
import tempfile

import markdown
import pymupdf

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gera_roteiro import mmss, por_pessoa  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
MD = RAIZ / "BRIEFING.md"
PDF = RAIZ / "BRIEFING.pdf"
EDGE = Path("C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe")

CSS = """
@page { size: A4; margin: 9mm 12mm; }
body { font-family: 'Segoe UI', Arial, sans-serif; font-size: 9.2pt; line-height: 1.25; color: #16181d; margin: 0; }
h1 { font-size: 15.5pt; margin: 0 0 4pt; }
h2 { font-size: 11pt; margin: 7pt 0 3pt; padding-bottom: 1.5pt; border-bottom: 1.2pt solid #1f2a37; }
p { margin: 0 0 4pt; }
ul, ol { margin: 0 0 3pt; padding-left: 15pt; }
li { margin: 0 0 2pt; }
table { border-collapse: collapse; width: 100%; margin: 0 0 4pt; }
th { text-align: left; font-size: 9pt; color: #4b5563; border-bottom: 1.2pt solid #1f2a37; padding: 1pt 6pt 2pt 0; }
td { border-bottom: 0.5pt solid #cfcfca; padding: 2pt 6pt 2pt 0; }
code { font-family: Consolas, monospace; font-size: 9.2pt; }
"""


def confere_tempos(texto):
    pp = por_pessoa()
    for quem, p in pp.items():
        faixa = f"{p['slides'][0]} a {p['slides'][-1]}"
        if not re.search(r"\*\*" + re.escape(quem) + r"\*\* \| " + faixa + r" \|[^\n]*\| " + mmss(p["tempo"]) + r" \|", texto):
            sys.exit(f"ERRO: no BRIEFING.md, {quem} deveria ter os slides {faixa} e o tempo {mmss(p['tempo'])}, como no slides.md.")
    total = mmss(sum(p["tempo"] for p in pp.values()))
    if f"fecha em {total}" not in texto:
        sys.exit(f"ERRO: o total do BRIEFING.md não é {total}.")


def main():
    texto = MD.read_text(encoding="utf8")
    confere_tempos(texto)
    duas = "<!-- pagina 2 -->" in texto
    texto = texto.replace("<!-- pagina 2 -->", '<div style="break-before: page"></div>')
    corpo = markdown.markdown(texto, extensions=["tables"])
    pagina = f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Briefing</title><style>{CSS}</style></head><body>{corpo}</body></html>'
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        arq = Path(tmp) / "briefing.html"
        arq.write_text(pagina, encoding="utf8")
        subprocess.run([str(EDGE), "--headless", "--disable-gpu", "--no-pdf-header-footer", f"--user-data-dir={tmp}/perfil",
                        f"--print-to-pdf={PDF}", arq.as_uri()], check=True, capture_output=True, timeout=120)
    n = len(pymupdf.open(PDF))
    print(f"BRIEFING.pdf: {n} página(s)")
    if n != (2 if duas else 1):
        sys.exit("ERRO: o briefing passou do tamanho (uma página, ou duas com a marca da página 2). Encurte o BRIEFING.md.")
    if duas and "O que erramos" not in pymupdf.open(PDF)[1].get_text():
        sys.exit("ERRO: a página 2 do briefing deve começar no que o professor comentou.")


if __name__ == "__main__":
    main()
