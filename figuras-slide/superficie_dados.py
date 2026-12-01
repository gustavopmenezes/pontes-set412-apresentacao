"""Dados da superfície de custo (components/Superficie.vue), com o mesmo recorte do mapa vão × altura do deck.

Recorte (igual a fig_mapa de figs_slide_estudo.py): estudo principal, seção da entrega ("I talão 60 (3 × 6 Ø25)"),
6 longarinas, 2 a 8 vãos (todas as divisões de 92 m do estudo); grandeza: custo_total_m2 (custo da ponte por m², com montagem e infraestrutura por hipótese).
Lê ../../estudo-parametrico/resultados.csv sem rodar nem importar nada de lá. Grava ../components/superficie/dados.json.
Uso:  python -B -X utf8 superficie_dados.py
"""
import csv
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
AQUI = Path(__file__).resolve().parent
ESTUDO = AQUI.parent.parent / "estudo-parametrico"
SAIDA = AQUI.parent / "components" / "superficie" / "dados.json"
FAM_BASE = "I talão 60 (3 × 6 Ø25)"
CUSTO_MAPA_ADOTADO = 1658          # valor mostrado no mapa s-estudo-mapa.png (arredondado ao real)


def num(s):
    s = (s or "").strip()
    if "," in s:
        s = s.replace(".", "").replace(",", ".")
    return float(s) if s else None


def main():
    with open(ESTUDO / "resultados.csv", encoding="utf-8-sig", newline="") as f:
        res = [r for r in csv.DictReader(f, delimiter=";")
               if r["estudo"] == "principal" and r["familia"] == FAM_BASE and r["N_LONGARINAS"] == "6"]
    vaos_n = sorted({int(r["N_VAOS"]) for r in res if int(r["N_VAOS"]) >= 2}, reverse=True)   # 8 ... 2
    alts = sorted({num(r["H_VIGA"]) for r in res})                                             # cm
    cel = {(int(r["N_VAOS"]), num(r["H_VIGA"])): r for r in res}
    celulas = []
    adotado = None
    for i, k in enumerate(vaos_n):
        for j, h in enumerate(alts):
            r = cel.get((k, h))
            passa = r is not None and r["passa_E4"] == "sim"
            gab = r is not None and r["gabarito_ok"] == "sim"
            v = num(r["custo_total_m2"]) if r is not None else None
            c = dict(i=i, j=j, vao=round(92.0 / k, 2), n_vaos=k, h=round(h / 100, 2),
                     custo=round(v, 1) if (passa and v is not None) else None,
                     passa=passa, gabarito_ok=gab, viavel=passa and gab,
                     adotado=r is not None and r["adotado"] == "sim")
            if passa:
                c.update(taxa=round(num(r["taxa_kg_m3"]), 1), esp=round(num(r["esp_media_m"]) * 100, 1),
                         custo_m=round(num(r["custo_longarina"]) / num(r["L_VAO"]), 0))
            celulas.append(c)
            if c["adotado"]:
                adotado = c
    assert adotado is not None, "adotado não encontrado"
    assert adotado["n_vaos"] == 4 and abs(adotado["h"] - 1.95) < 1e-9, adotado
    assert round(adotado["custo"]) == CUSTO_MAPA_ADOTADO, (adotado["custo"], CUSTO_MAPA_ADOTADO)
    viaveis = [c for c in celulas if c["viavel"]]
    com_custo = [c for c in celulas if c["custo"] is not None]
    menor = min(viaveis, key=lambda c: c["custo"])
    dados = dict(
        fonte="estudo-parametrico/resultados.csv: estudo principal, " + FAM_BASE + ", 6 longarinas; custo_total_m2",
        grandeza="custo da ponte por m² de tabuleiro, com montagem e infraestrutura por hipótese (R$/m²)",
        vaos=[round(92.0 / k, 2) for k in vaos_n], n_vaos=vaos_n, alturas=[round(h / 100, 2) for h in alts],
        celulas=celulas, adotado=adotado, menor_viavel=menor,
        faixa_com_custo=[min(c["custo"] for c in com_custo), max(c["custo"] for c in com_custo)],
        faixa_viavel=[min(c["custo"] for c in viaveis), max(c["custo"] for c in viaveis)],
    )
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    SAIDA.write_text(json.dumps(dados, ensure_ascii=False, indent=1), encoding="utf8", newline="\n")
    print(f"adotado: {adotado['vao']} m, {adotado['h']} m, {adotado['custo']} R$/m²")
    print(f"menor viável: {menor['vao']} m, {menor['h']} m, {menor['custo']} R$/m²")
    print(f"faixa com custo: {dados['faixa_com_custo']}; viável: {dados['faixa_viavel']}; viáveis: {len(viaveis)} de {len(celulas)}")


if __name__ == "__main__":
    main()
