"""Confere se slides.<língua>.md tem a mesma estrutura do slides.md: mesmos separadores de slide, mesmas notas e a
mesma sequência de tags HTML e de componentes (só o texto muda). Também confere os dicionários e as explicações.
Uso:  python -B -X utf8 scripts/confere_traducao.py en
"""
from pathlib import Path
import json
import re
import sys

RAIZ = Path(__file__).resolve().parent.parent


def tags(t):
    return [m.group(1) for m in re.finditer(r"<(/?[A-Za-z][A-Za-z0-9-]*)", t)]


def main(l):
    pt = (RAIZ / "slides.md").read_text(encoding="utf8")
    tr = (RAIZ / f"slides.{l}.md").read_text(encoding="utf8")
    erros = []
    sp = re.split(r"^---[ \t]*$", pt, flags=re.M)
    st = re.split(r"^---[ \t]*$", tr, flags=re.M)
    if len(sp) != len(st):
        erros.append(f"separadores de slide: pt {len(sp)}, {l} {len(st)}")
    for i, (a, b) in enumerate(zip(sp, st)):
        ta, tb = tags(a), tags(b)
        if ta != tb:
            erros.append(f"bloco {i}: tags diferentes (pt {len(ta)}, {l} {len(tb)}); primeira diferença: "
                         + next((f"{x} x {y}" for x, y in zip(ta, tb) if x != y), "tamanho"))
        if a.count("<!--") != b.count("<!--"):
            erros.append(f"bloco {i}: número de notas diferente")
        ka = re.findall(r"^([A-Za-z]+):", a, flags=re.M) if i % 2 == 1 or i == 1 else []
        kb = re.findall(r"^([A-Za-z]+):", b, flags=re.M) if i % 2 == 1 or i == 1 else []
        if ka and [k for k in ka if k != 'seoMeta'] != [k for k in kb if k != 'seoMeta'] and i > 1:
            erros.append(f"bloco {i}: chaves do frontmatter diferentes {ka} x {kb}")
        if re.search(r"^(title|titulo|olho):[ \t]+[^\"'\s][^\n]*:\s", b, flags=re.M):
            erros.append(f"bloco {i}: título com ': ' sem aspas (quebra o YAML)")
    d = json.loads((RAIZ / "components" / "i18n" / f"{l}.json").read_text(encoding="utf8"))
    base = json.loads((RAIZ / "components" / "i18n" / "_textos-pt.json").read_text(encoding="utf8"))
    faltam = [s for s in base if s not in d]
    if faltam:
        erros.append(f"dicionário: faltam {len(faltam)} textos, ex.: {faltam[:3]}")
    e = json.loads((RAIZ / "components" / "explicacoes" / f"{l}.json").read_text(encoding="utf8"))
    titulos = set(m.group(2).strip().strip('"') for m in re.finditer(r"^(title|titulo):\s*(.*)$", tr, flags=re.M))
    sem = [k for k in e if k not in titulos]
    if sem:
        erros.append(f"explicações com chave que não é título do slides.{l}.md: {sem[:3]}")
    if len(e) < 30:
        erros.append(f"explicações: só {len(e)} de 31")
    for x in erros:
        print("ERRO:", x)
    print("OK" if not erros else f"{len(erros)} erro(s)")


if __name__ == "__main__":
    main(sys.argv[1])
