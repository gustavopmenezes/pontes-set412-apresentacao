"""Seção da longarina com a armadura do meio do vão (motor da revisão 3, só leitura) para o componente VigaArmada.

Grava ../components/viga/secao.json (cm, y a partir do fundo da viga).
Uso:  python -B -X utf8 viga_secao_dados.py
"""
import contextlib
import io
import json
import sys

sys.dont_write_bytecode = True
from comum import PUENTES, RAIZ  # noqa: E402

sys.path.insert(0, str(PUENTES / "entrega-4" / "rev3-desenhos" / "scripts"))
with contextlib.redirect_stdout(io.StringIO()):
    import dimensionamento as D  # noqa: E402
    import figs_e4 as F  # noqa: E402
    R = D.dimensionar()

r = lambda v: round(float(v), 2)  # noqa: E731
barras = [dict(x=r(it["x"]), y=r(it["y"])) for it in D.fi25_em(R["emendas"]["barras"], D.X_MEIO) if not it["trasp"]]
dados = dict(
    fonte="entrega-4/rev3-desenhos/scripts (dimensionamento.py e figs_e4.py), seção do meio do vão",
    poligono=[[r(x), r(y)] for x, y in F.poligono_viga()],
    altura=r(D.H_VIGA), comprimento_m=r(D.L_VIGA_FIS),
    fi25=dict(d=r(D.PHI_L), pos=barras),
    n7=[[[r(x), r(y)] for x, y in D.forma_n7(s)] for s in (1, -1)],
    n8=[[r(x), r(y)] for x, y in D.forma_n8()],
    pele=dict(d=r(D.PHI_PELE), pos=[[r(s * F.X_PELE), r(y)] for s in (-1, 1) for y in F.Y_PELE]),
    porta_misula=dict(d=r(D.PHI_PORTA), pos=[[r(x), r(y)] for x, y in F.PORTA + F.MISULA]),
    topo=dict(d=r(D.PHI_TOPO), pos=[[r(x), r(F.Y_TOPO)] for x in F.X_TOPO]),
    n11=dict(x=r(F.X_EST_MESA), y0=r(F.Y_EST_MESA[0]), y1=r(F.Y_EST_MESA[1])),
)
saida = RAIZ / "components" / "viga" / "secao.json"
saida.parent.mkdir(exist_ok=True)
saida.write_text(json.dumps(dados, ensure_ascii=False), encoding="utf8")
print(saida, len(barras), "barras de 25;", len(dados["pele"]["pos"]), "de pele")
