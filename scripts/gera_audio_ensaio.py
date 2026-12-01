"""Gera a narração local do ensaio com Piper e FFmpeg a partir das notas do Slidev."""
from argparse import ArgumentParser
from io import BytesIO
import json
from pathlib import Path
import re
import subprocess
import tempfile
import wave

from piper import PiperVoice

from gera_roteiro import RAIZ, slides


def texto_falado(fala):
    fala = re.sub(r"\*\*|__|\x60", "", fala)
    fala = re.sub(r"R\$\s*([\d.,]+)", r"\1 reais", fala)
    for origem, destino in {
        "Ø": "diâmetro",
        "kN·m": "quilonewton metro",
        "kN": "quilonewtons",
        "MPa": "megapascais",
        "kg/m³": "quilos por metro cúbico",
        "kg/m²": "quilos por metro quadrado",
        "kg": "quilos",
        "m²": "metros quadrados",
        "m³": "metros cúbicos",
        "%": " por cento",
        "TB-450": "tê bê quatrocentos e cinquenta",
    }.items():
        fala = fala.replace(origem, destino)
    return " ".join(fala.split())


def ffmpeg(*args, dados=None):
    return subprocess.run(
        ["ffmpeg", "-hide_banner", "-loglevel", "error", *map(str, args)],
        input=dados, capture_output=True, check=True,
    ).stdout


def narrar_slide(voz, fala, segundos, destino):
    taxa = voz.config.sample_rate
    segmentos = []
    for trecho in re.split(r"\[clique\]", fala, flags=re.I):
        audio = BytesIO()
        if trecho.strip():
            with wave.open(audio, "wb") as arquivo:
                voz.synthesize_wav(texto_falado(trecho), arquivo)
            audio.seek(0)
            with wave.open(audio, "rb") as arquivo:
                segmentos.append(arquivo.readframes(arquivo.getnframes()))
        else:
            segmentos.append(b"")

    pausas = 1.7 if len(segmentos) > 2 else 0.35
    limite = segundos - pausas * (len(segmentos) - 1) - 0.65
    duracao = sum(map(len, segmentos)) / (2 * taxa)
    ritmo = max(0.80, duracao / limite)
    if abs(ritmo - 1.0) > 0.005:
        segmentos = [
            ffmpeg("-f", "s16le", "-ar", taxa, "-ac", 1, "-i", "pipe:0",
                   "-af", f"atempo={ritmo:.5f}", "-f", "s16le", "pipe:1", dados=pcm)
            if pcm else pcm for pcm in segmentos
        ]

    audio = bytearray()
    cliques = []
    for indice, pcm in enumerate(segmentos):
        if indice:
            cliques.append(round(len(audio) / (2 * taxa), 3))
            audio.extend(bytes(2 * round(pausas * taxa)))
        audio.extend(pcm)
    tamanho = 2 * taxa * segundos
    if len(audio) > tamanho:
        raise ValueError(f"A fala passou de {segundos}s: {destino.name}")
    audio.extend(bytes(tamanho - len(audio)))
    ffmpeg("-y", "-f", "s16le", "-ar", taxa, "-ac", 1, "-i", "pipe:0",
           "-codec:a", "libmp3lame", "-b:a", "64k", destino, dados=bytes(audio))
    return cliques


def main():
    parser = ArgumentParser()
    parser.add_argument("modelo", type=Path, help="arquivo ONNX da voz em português")
    argumentos = parser.parse_args()
    voz = PiperVoice.load(argumentos.modelo)
    pasta = RAIZ / "public" / "ensaio"
    pasta.mkdir(exist_ok=True)
    trilhas = []
    with tempfile.TemporaryDirectory(dir=pasta) as temporario:
        temporario = Path(temporario)
        for numero, (campos, fala, _) in enumerate(slides(), 1):
            if campos["apoio"]:
                continue
            segundos = int(campos["tempo"])
            if not fala or segundos <= 0:
                raise ValueError(f"Slide {numero} sem fala ou tempo")
            nome = f"slide-{numero:02d}.mp3"
            cliques = narrar_slide(voz, fala, segundos, temporario / nome)
            trilhas.append(dict(slide=numero, quem=campos["quem"], segundos=segundos,
                                audio=f"ensaio/{nome}", cliques=cliques))
            print(f"Slide {numero}: {campos['quem']}, {segundos}s, cliques {cliques}", flush=True)
        for trilha in trilhas:
            nome = Path(trilha["audio"]).name
            (temporario / nome).replace(pasta / nome)
    manifesto = RAIZ / "dados" / "audio-ensaio.json"
    manifesto.write_text(json.dumps(trilhas, ensure_ascii=False, indent=2) + "\n", encoding="utf8")
    print(f"Total: {sum(trilha['segundos'] for trilha in trilhas)} s")


if __name__ == "__main__":
    main()

