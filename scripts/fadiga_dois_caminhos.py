"""Fadiga das barras de flexão pelos dois caminhos da Aula 8, com os dados do motor da Entrega 4 (só leitura).

Uso:  python -B -X utf8 scripts/fadiga_dois_caminhos.py

Caminho 1 (Aula 8, slides 20 a 22: "cálculo simplificado conforme Walter Pfeil"): seção T ou I,
    sigma_s = M / (z . As), com z = d - hf/2.
Caminho 2 (exercício resolvido da Aula 8 e memorial): estádio II, com alfa_e = 10,
    sigma_s = alfa_e . M . (d - x2) / I2.
Os dois usam os mesmos momentos da combinação frequente e as mesmas barras efetivas de cada estação
(grade de 0,25 m do motor). O script não grava nada na pasta da Entrega 4: importa o motor com
sys.dont_write_bytecode e escreve só dados/fadiga.json nesta pasta. Também mede a área de fôrma da viga.
"""
from pathlib import Path
import json
import math
import sys

sys.dont_write_bytecode = True
RAIZ = Path(__file__).resolve().parent.parent
MOTOR = RAIZ.parent / "entrega-4" / "rev3-desenhos" / "scripts"
sys.path.insert(0, str(MOTOR))

import contextlib  # noqa: E402
import io  # noqa: E402

with contextlib.redirect_stdout(io.StringIO()):
    import dimensionamento as D  # noqa: E402
    R = D.dimensionar()


def acha(d, nome, prof=0):
    """Procura no resultado do motor a chave pedida (o dicionário é aninhado)."""
    if isinstance(d, dict):
        if nome in d:
            return d[nome]
        if prof < 2:
            for v in d.values():
                r = acha(v, nome, prof + 1)
                if r is not None:
                    return r
    return None


def main():
    grupos = acha(R, "grupos")
    E = None
    for k, v in R.items():
        if isinstance(v, dict) and "Mfmax" in v and "xs" in v and len(v["xs"]) > 60:
            E = v
            break
    if E is None or grupos is None:
        sys.exit("ERRO: não achei a grade do detalhamento ou os grupos de barras no resultado do motor: " + ", ".join(R.keys()))

    pior1 = pior2 = None
    linhas = []
    for i, x in enumerate(E["xs"]):
        mmax, mmin = float(E["Mfmax"][i]), float(E["Mfmin"][i])
        if mmax <= 1.0:
            continue
        n = D.n_efetivas_em(grupos, float(x))
        As, d = n * D.AS1[D.PHI_L], D.d_util(n)
        z = d - D.H_LAJE / 2.0
        d1 = (mmax - mmin) * 100.0 / (z * As) * 10.0            # MPa
        d2 = D.fadiga_flexao(mmax, mmin, As, d)["dss"]            # MPa
        reg = dict(x=float(x), lado=E["lado"][i], n=n, As=As, d=d, z=z, dM=mmax - mmin, simplificado=d1, estadio2=d2)
        linhas.append(reg)
        if pior1 is None or d1 > pior1["simplificado"]:
            pior1 = reg
        if pior2 is None or d2 > pior2["estadio2"]:
            pior2 = reg
    meio = [r for r in linhas if abs(r["x"] - D.X_MEIO) < 1e-6][0]

    # fôrma: laterais e fundo da seção I (a face de cima da mesa fica livre), vezes o comprimento da viga
    lados = 0.0
    for y0, y1, b0, b1 in D.SEGMENTOS[:-1]:
        lados += 2.0 * math.hypot(y1 - y0, (b1 - b0) / 2.0)
    perimetro = (lados + D.SEGMENTOS[0][2]) / 100.0               # m
    forma = perimetro * D.L_VIGA_FIS

    saida = dict(
        hf=D.H_LAJE, lim_reta=D.DFSD_FAD[D.PHI_L], lim_dobrada=95.0,
        pior_simplificado=pior1, pior_estadio2=pior2, meio=meio, estacoes=len(linhas),
        perimetro_forma_m=perimetro, comprimento_viga_m=D.L_VIGA_FIS, area_forma_m2=forma,
        area_viga_m2=D.A_VIGA / 1e4,
    )
    (RAIZ / "dados").mkdir(exist_ok=True)
    (RAIZ / "dados" / "fadiga.json").write_text(json.dumps(saida, ensure_ascii=False, indent=1), encoding="utf8", newline="\n")
    for nome, r in (("simplificado, pior", pior1), ("estadio II, pior", pior2), ("meio do vao", meio)):
        print(f"{nome}: x = {r['x']:.2f} {r['lado']} n = {r['n']} d = {r['d']:.2f} z = {r['z']:.2f} dM = {r['dM']:.1f}"
              f"  simplificado = {r['simplificado']:.2f} MPa  estadio II = {r['estadio2']:.2f} MPa")
    print(f"forma: perimetro {perimetro:.4f} m x {D.L_VIGA_FIS} m = {forma:.2f} m2; estacoes: {len(linhas)}")


if __name__ == "__main__":
    main()
