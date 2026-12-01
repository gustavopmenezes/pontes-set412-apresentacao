"""Realoca a página das entradas de MEMORIAL do confere_numeros.py quando o pacote é regerado e o texto muda de página.

Uso:  python -B -X utf8 scripts/realoca_paginas.py     (depois, rode o confere_numeros.py)

Só troca o número da página de uma entrada que não é mais achada na página antiga e é achada numa página vizinha
da mesma entrega. Não mexe em valor nenhum: se um valor sumiu do pacote, o script avisa e o conferidor acusa.
As páginas citadas no PERGUNTAS.md ("p. X, pacote Y") continuam sendo conferidas à mão.
"""
from pathlib import Path
import sys

import pymupdf

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import confere_numeros as c  # noqa: E402

ARQ = Path(__file__).resolve().parent / "confere_numeros.py"


def main():
    doc = pymupdf.open(c.PACOTE)
    pags = [c.normaliza(pg.get_text()) for pg in doc]
    fim_e4 = len(pags) - 3                      # as três últimas páginas são as folhas (A0 da E1, 1/2 e 2/2 da E4)
    linhas = ARQ.read_text(encoding="utf8").splitlines()
    trocas = 0
    for item in c.MEMORIAL:
        valor, oque, pag = item[0], item[1], item[2]
        busca = c.normaliza(item[3] if len(item) > 3 else valor)
        if pag < 53 or (pag <= len(pags) and c.acha(busca, pags[pag - 1])):
            continue
        candidatas = sorted(range(53, fim_e4 + 1), key=lambda q: (abs(q - pag), q))
        nova = next((q for q in candidatas if c.acha(busca, pags[q - 1])), None)
        if nova is None:
            print(f"NAO ACHEI NO PACOTE: {valor} ({oque}); estava na página {pag}")
            continue
        prefixo = f'    ("{valor}", "{oque}", {pag}'
        idx = [i for i, ln in enumerate(linhas) if ln.startswith(prefixo)]
        if len(idx) != 1:
            print(f"entrada ambígua, troque à mão: {valor} ({oque})")
            continue
        linhas[idx[0]] = linhas[idx[0]].replace(prefixo, f'    ("{valor}", "{oque}", {nova}', 1)
        trocas += 1
        print(f"{valor}: página {pag} -> {nova}")
    ARQ.write_text("\n".join(linhas) + "\n", encoding="utf8", newline="\n")
    print(f"pacote com {len(pags)} páginas; entradas realocadas: {trocas}")


if __name__ == "__main__":
    main()
