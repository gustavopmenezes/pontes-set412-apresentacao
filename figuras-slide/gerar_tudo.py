"""Gera todas as figuras para slide (public/img/s-*.png) e as miniaturas de conferência (_miniaturas/).

Uso:  python -B -X utf8 gerar_tudo.py        (dentro de apresentacao-final/figuras-slide)

Cada figura é desenhada no tamanho em que aparece no slide (1 pt = 1 px lógico), com letra de pelo menos 18 px.
Os scripts só leem as pastas das entregas e do estudo paramétrico; a saída fica nesta pasta e em public/img.
"""
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent

for nome in ("figs_slide_e4.py", "figs_slide_e3_e2.py", "figs_slide_estudo.py"):
    r = subprocess.run([sys.executable, "-B", "-X", "utf8", str(AQUI / nome)], cwd=AQUI)
    if r.returncode:
        sys.exit(f"ERRO em {nome}")
print("pronto: public/img/s-*.png; miniaturas em figuras-slide/_miniaturas")
