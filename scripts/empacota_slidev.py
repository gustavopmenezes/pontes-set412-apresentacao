"""Empacota o build do Slidev e o Python embutível oficial para uso offline no Windows."""

from argparse import ArgumentParser
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from gera_roteiro import RAIZ


ABRIR = r"""@echo off
setlocal
cd /d "%~dp0"
"runtime\python.exe" "servir.py"
if errorlevel 1 pause
"""

SERVIR = """from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import webbrowser

pasta = Path(__file__).resolve().parent / 'slides'
handler = partial(SimpleHTTPRequestHandler, directory=pasta)
with ThreadingHTTPServer(('127.0.0.1', 0), handler) as servidor:
    url = f'http://127.0.0.1:{servidor.server_port}/#/presenter/1'
    print(f'Modo apresentador: {url}', flush=True)
    print('Mantenha esta janela aberta enquanto estiver usando os slides.', flush=True)
    webbrowser.open(url)
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        pass
"""

INSTRUCOES = """SET 412 Pontes de Concreto
Ponte rodoviária em vigas pré-moldadas de concreto armado

No Windows de 64 bits, extraia o ZIP inteiro e clique em Abrir Pontes.cmd.
Mantenha a janela aberta enquanto usa os slides. Funciona sem internet.
O modo apresentador mostra as notas. Abra Ensaio com áudio para ouvir
a apresentação completa ou a parte de um integrante. Ao terminar o
ensaio completo, aparecem o tempo final e as perguntas de treino.

Para apresentar, volte à capa e use a vista de slides do Slidev. Use as
setas para avançar, incluindo os cliques da animação, e F para tela cheia.
Em outros sistemas, sirva a pasta slides em HTTP local e abra /#/presenter/1.
"""


def main():
    parser = ArgumentParser()
    parser.add_argument("runtime", type=Path, help="pasta extraída do Python embutível oficial")
    parser.add_argument("saida", type=Path)
    args = parser.parse_args()
    dist = RAIZ / "dist"
    if not (dist / "index.html").is_file() or not (dist / "ensaio" / "slide-01.mp3").is_file():
        parser.error("gere o áudio e execute o build do Slidev antes de empacotar")
    if not (args.runtime / "python.exe").is_file() or not (args.runtime / "LICENSE.txt").is_file():
        parser.error("informe a pasta do Python embutível, incluindo LICENSE.txt")
    with ZipFile(args.saida, "w", compression=ZIP_DEFLATED, compresslevel=5) as pacote:
        pacote.writestr("Abrir Pontes.cmd", ABRIR.replace("\n", "\r\n"))
        pacote.writestr("servir.py", SERVIR)
        pacote.writestr("LEIA-ME.txt", INSTRUCOES)
        for arquivo in sorted(dist.rglob("*")):
            if arquivo.is_file():
                pacote.write(arquivo, Path("slides") / arquivo.relative_to(dist))
        for arquivo in sorted(args.runtime.iterdir()):
            if arquivo.is_file() and not arquivo.name.endswith("-embed-amd64.zip"):
                pacote.write(arquivo, Path("runtime") / arquivo.name)
    print(args.saida)


if __name__ == "__main__":
    main()

