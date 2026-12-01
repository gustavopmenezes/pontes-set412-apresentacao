"""Tira as notas do apresentador (os comentários <!-- --> de cada slide) dos slides*.md antes do build publicado.

O site publicado é a versão de entrega: sem falas. Roda só no GitHub Actions, sobre a cópia do checkout."""
import pathlib
import re

for p in pathlib.Path(__file__).resolve().parent.parent.glob('slides*.md'):
    s = p.read_text(encoding='utf8')
    n = len(re.findall(r'<!--.*?-->', s, flags=re.S))
    p.write_text(re.sub(r'<!--.*?-->', '', s, flags=re.S), encoding='utf8')
    print(p.name, n, 'notas tiradas')
