"""Gera FALAS-PARA-IMPRIMIR.pdf: só as falas dos slides do corpo, em ordem, letra grande, com a miniatura do slide,
quem fala, o tempo e os [clique] marcados; separador na troca de apresentador; no fim, o plano B.

Uso:  python -B -X utf8 scripts/gera_falas.py   (antes: pnpm export e scripts/pdf_para_png.py, para as miniaturas)
"""
from pathlib import Path
import html
import re
import subprocess
import sys
import tempfile

import markdown
import pymupdf

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from gera_roteiro import mmss, slides  # noqa: E402
from gera_guia import PLANO_B  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
PDF = RAIZ / "FALAS-PARA-IMPRIMIR.pdf"
EDGE = Path("C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe")


def main():
    falados = [(c, f) for c, f, _ in slides() if not c["apoio"]]
    t = [int(c["tempo"]) for c, _ in falados]
    soma = lambda a, b: mmss(sum(t[a - 1:b]))  # noqa: E731
    blocos = []
    anterior = None
    acum = 0
    for n, (c, fala) in enumerate(falados, 1):
        quem = c["quem"]
        acum += int(c["tempo"])
        if anterior and quem != anterior:
            blocos.append(f'<div class="troca">agora fala {html.escape(quem)}</div>')
        anterior = quem
        titulo = c.get("title") if n > 1 else c.get("titulo")
        texto = html.escape(" ".join(fala.split()))
        texto = texto.replace("[clique]", '<span class="clique">▶ clique</span>')
        mini = (RAIZ / "_conferencia" / f"slide-{n:02d}.png").as_uri()
        blocos.append(f'''<div class="bloco"><img src="{mini}" alt="">
<div><div class="cab"><b>{n} · {html.escape(titulo)}</b><span>{html.escape(quem)} · {mmss(int(c["tempo"]))} · até {mmss(acum)}</span></div>
<p>{texto}</p></div></div>''')
    plano = markdown.markdown(PLANO_B.format(t15=soma(1, 5), t611=soma(6, 11), t1216=soma(12, 16), t17=soma(1, 7), t816=soma(8, 16), t116=soma(1, 16)),
                              extensions=["tables"])
    respostas = markdown.markdown((RAIZ / "RESPOSTAS-01-12.md").read_text(encoding="utf8") + "\n\n" + (RAIZ / "PERGUNTAS-MARCUS-EXTRA.md").read_text(encoding="utf8"))
    css = """
@page { size: A4; margin: 9mm 11mm; }
body { font-family: 'Segoe UI', Arial, sans-serif; font-size: 14pt; line-height: 1.3; color: #111; }
h1 { font-size: 16pt; margin: 0 0 4pt; }
.bloco { display: grid; grid-template-columns: 46mm 1fr; gap: 4mm; padding: 2.2mm 0; border-bottom: 0.5pt solid #bbb; break-inside: avoid; }
.bloco img { width: 46mm; border: 0.5pt solid #999; }
.cab { display: flex; justify-content: space-between; gap: 6pt; font-size: 12pt; }
.cab span { color: #444; white-space: nowrap; }
p { margin: 2pt 0 0; }
.clique { background: #1f2a37; color: #fff; font-size: 11pt; padding: 0 4pt; border-radius: 2pt; white-space: nowrap; }
.troca { margin: 3mm 0 1mm; padding: 1.5mm 3mm; background: #c0392b; color: #fff; font-weight: 700; font-size: 13pt; break-after: avoid; }
.planob { break-before: page; font-size: 12pt; }
.respostas { break-before: page; font-size: 12pt; line-height: 1.28; } .respostas h2 { font-size: 15pt; margin: 8pt 0 4pt; } .respostas h3 { font-size: 13pt; margin: 6pt 0 3pt; } .respostas li { margin-bottom: 3pt; } .respostas p { margin: 0 0 5pt; } .respostas ul { margin: 0 0 5pt; padding-left: 14pt; }
.planob table { border-collapse: collapse; width: 100%; } .planob th, .planob td { border-bottom: 0.5pt solid #bbb; padding: 3pt 5pt 3pt 0; text-align: left; vertical-align: top; }
"""
    corpo = (f'<h1>Falas da apresentação · Pontes de Concreto, Perfil 4 / Seção E0</h1>'
             f'<div class="troca">fala {html.escape(falados[0][0]["quem"])}</div>' + "\n".join(blocos)
             + f'<div class="respostas">{respostas}</div>'
             + f'<div class="planob">{plano}</div>')
    pagina = f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Falas</title><style>{css}</style></head><body>{corpo}</body></html>'
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        arq = Path(tmp) / "falas.html"
        arq.write_text(pagina, encoding="utf8")
        subprocess.run([str(EDGE), "--headless", "--disable-gpu", "--no-pdf-header-footer", "--allow-file-access-from-files",
                        f"--user-data-dir={tmp}/perfil", f"--print-to-pdf={PDF}", arq.as_uri()], check=True, capture_output=True, timeout=180)
    doc = pymupdf.open(PDF)
    print(f"{PDF.name}: {len(doc)} páginas")


if __name__ == "__main__":
    main()
