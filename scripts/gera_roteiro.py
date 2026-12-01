"""Gera o ROTEIRO.md a partir das notas do apresentador em slides.md (fonte única da fala).

Uso:  python -B -X utf8 scripts/gera_roteiro.py

Cada slide tem no frontmatter: olho, title (titulo no slide 1), quem, tempo (segundos) e mostrar.
Os slides de apoio (depois do "obrigado", para as perguntas) têm `apoio: true` e não têm tempo:
ficam fora do total, da estimativa e das deixas.
A nota do apresentador é o último comentário HTML do slide, neste formato:

    [quem · tempo · acumulado]          linha lida também pela central de decks
    **Quem fala: Nome** · tempo · ...   nome em destaque, para o modo apresentador e para o PDF com notas
    texto falado                        um ou mais parágrafos; [clique] marca onde apertar a tecla
    **Deixa:** ...                      quem vem depois e as palavras que disparam a passagem (não é falada)

As duas primeiras linhas são reescritas por este script a partir do frontmatter.
O tempo estimado conta as palavras da fala a 140 por minuto. Número conta pelo que se fala
("175,0" vale sete palavras: cento e setenta e cinco vírgula zero), para não subestimar os slides cheios de valores.
O limite do professor é de 7:00; a fala é planejada para terminar com 15 a 20 s de folga.
"""
from pathlib import Path
import re
import sys

RAIZ = Path(__file__).resolve().parent.parent
PALAVRAS_POR_MIN = 140
LIMITE_S = 7 * 60
FOLGA_MIN_S, FOLGA_MAX_S = 10, 30


def parte_nota(nota):
    """Separa a nota em (fala, deixa), sem as duas linhas de cabeçalho."""
    nota = nota.strip()
    nota = re.sub(r"^\[[^\]]*\]\s*", "", nota).strip()
    nota = re.sub(r"^\*\*(?:Quem fala|Slide de apoio|Slide do Apêndice)[^\n]*\n?", "", nota).strip()
    deixa = ""
    m = re.search(r"^\*\*Deixa:\*\*\s*(.*)$", nota, flags=re.M | re.S)
    if m:
        deixa = " ".join(m.group(1).split())
        nota = nota[: m.start()].strip()
    return nota, deixa


def slides():
    partes = re.split(r"^---[ \t]*$", (RAIZ / "slides.md").read_text(encoding="utf8"), flags=re.M)
    partes = partes[1:]  # antes do primeiro '---' não há nada
    for i in range(0, len(partes) - 1, 2):
        fm, corpo = partes[i], partes[i + 1]
        campos = {}
        for linha in fm.splitlines():
            m = re.match(r"^([A-Za-z]+):\s*(.*)$", linha)
            if m:
                campos[m.group(1)] = m.group(2).strip().strip('"')
        campos["apoio"] = campos.get("apoio", "") == "true"
        notas = re.findall(r"<!--(.*?)-->", corpo, flags=re.S)
        fala, deixa = parte_nota(notas[-1]) if notas else ("", "")
        yield campos, fala, deixa


def mmss(s):
    s = int(round(s))
    return f"{s // 60}:{s % 60:02d}"


def atualiza_cabecalhos():
    """Duas primeiras linhas de cada nota: [quem · tempo · acumulado] e **Quem fala: ...**."""
    caminho = RAIZ / "slides.md"
    texto = caminho.read_text(encoding="utf8")
    acumulado = 0
    cab = []
    for c, _, _ in slides():
        quem = c.get("quem", "")
        if c["apoio"]:
            cab.append(f"[Apêndice · {quem}]\n\n**Slide do Apêndice** · quem responde: {quem}")
            continue
        tempo = int(c.get("tempo", 0))
        acumulado += tempo
        cab.append(f"[{quem} · {mmss(tempo)} · acumulado {mmss(acumulado)}]\n\n"
                   f"**Quem fala: {quem}** · tempo {mmss(tempo)} · acumulado {mmss(acumulado)}")
    it = iter(cab)
    novo = re.sub(r"(<!--\n)\[[^\]\n]*\]\n\n\*\*[^\n]*", lambda m: m.group(1) + next(it), texto)
    if novo != texto:
        caminho.write_text(novo, encoding="utf8", newline="\n")


def palavras_do_inteiro(n):
    """Quantas palavras tem o número lido em voz alta (com os 'e')."""
    if n < 21:
        return 1
    if n < 100:
        return 1 if n % 10 == 0 else 3
    if n < 1000:
        resto = n % 100
        return 1 if resto == 0 else 2 + palavras_do_inteiro(resto)
    mil, resto = divmod(n, 1000)
    total = (palavras_do_inteiro(mil) if mil > 1 else 0) + 1
    if resto:
        total += palavras_do_inteiro(resto) + (1 if resto < 100 or resto % 100 == 0 else 0)
    return total


def palavras_do_numero(tok):
    """'175,0' = cento e setenta e cinco vírgula zero; '9%' = nove por cento; 'P2' = pê dois."""
    total = 0
    if re.search(r"[A-Za-z]", tok):
        total += 1
    for m in re.finditer(r"\d[\d.]*(?:,\d+)?", tok):
        num = m.group(0).rstrip(".")
        inteiro, _, frac = num.partition(",")
        total += palavras_do_inteiro(int(inteiro.replace(".", "") or 0))
        if frac:
            zeros = len(frac) - len(frac.lstrip("0"))
            total += 1 + zeros + (palavras_do_inteiro(int(frac)) if frac.strip("0") else 0)
    if "%" in tok:
        total += 2
    return max(total, 1)


def palavras_faladas(texto):
    total = 0
    for tok in texto.replace("[clique]", " ").split():
        if re.search(r"\d", tok):
            total += palavras_do_numero(tok)
        elif re.search(r"\w", tok):
            total += 1
    return total


def por_pessoa():
    """{nome: dict(slides=[...], tempo=s, est=s)} só dos slides falados, na ordem em que aparecem."""
    r = {}
    for n, (c, fala, _) in enumerate(slides(), 1):
        if c["apoio"]:
            continue
        p = r.setdefault(c.get("quem", ""), {"slides": [], "tempo": 0, "est": 0.0})
        p["slides"].append(n)
        p["tempo"] += int(c.get("tempo", 0))
        p["est"] += palavras_faladas(fala) / PALAVRAS_POR_MIN * 60
    return r


def main():
    atualiza_cabecalhos()
    tabela, blocos, apoio = [], [], []
    acumulado = 0
    estimado_total = 0
    for n, (c, fala, deixa) in enumerate(slides(), 1):
        quem = c.get("quem", "")
        titulo = c.get("titulo") or c.get("title", "")
        olho = "Capa" if n == 1 else c.get("olho", "")
        if c["apoio"]:
            apoio.append("\n".join([f"## Slide {n} · {olho}", "", f"**Slide do Apêndice** · quem responde: {quem}", "",
                                    f"**Na tela:** {titulo}", "", "**O que dizer:**", "", fala, ""]))
            continue
        tempo = int(c.get("tempo", 0))
        acumulado += tempo
        pf = palavras_faladas(fala)
        est = pf / PALAVRAS_POR_MIN * 60
        estimado_total += est
        tabela.append(f"| {n} | {olho} | {quem} | {mmss(tempo)} | {mmss(acumulado)} | {pf} | {mmss(est)} |")
        b = [f"## Slide {n} · {olho}", "", f"**Quem fala: {quem}** · **Tempo:** {mmss(tempo)} · **Acumulado:** {mmss(acumulado)}", "",
             f"**Na tela:** {titulo}", ""]
        if c.get("mostrar"):
            b += [f"**Apontar:** {c['mostrar']}", ""]
        b += ["**Fala:**", "", fala, ""]
        if deixa:
            b += [f"**Deixa:** {deixa}", ""]
        blocos.append("\n".join(b))

    pp = por_pessoa()
    pessoas = [f"| {q} | {p['slides'][0]} a {p['slides'][-1]} | {mmss(p['tempo'])} | {mmss(p['est'])} |" for q, p in pp.items()]
    divisao = "; ".join(f"**{q}** nos slides {p['slides'][0]} a {p['slides'][-1]}" for q, p in pp.items())
    n_falados = len(tabela)

    linhas = [
        "# Roteiro da apresentação final",
        "",
        "SET 412 Pontes de Concreto · Perfil 4 / Seção E0 · 01/12/2026 · no máximo 7 minutos, mais 3 de perguntas. Números da revisão 2 da Entrega 4 (arranjo simétrico, 18 Ø 25).",
        "",
        "Este arquivo é gerado por `scripts/gera_roteiro.py` a partir das notas do apresentador em `slides.md`. Para mudar a fala, edite a nota do slide e gere de novo. A fala daqui é a mesma das notas e a do `apresentacao-final-COM-NOTAS.pdf`.",
        "",
        "## Tempo e divisão",
        "",
        "| Slide | Item do enunciado | Quem fala | Tempo | Acumulado | Palavras faladas | Estimativa pela fala |",
        "|---|---|---|---|---|---|---|",
        *tabela,
        f"| | **Total** | | **{mmss(acumulado)}** | | | **{mmss(estimado_total)}** |",
        "",
        "| Quem | Slides | Tempo previsto | Estimativa pela fala |",
        "|---|---|---|---|",
        *pessoas,
        "",
        f"O limite do professor é de 7:00. A fala foi planejada para ocupar quase todo o tempo, com {mmss(LIMITE_S - acumulado)} de folga para as duas trocas de quem fala. A estimativa conta {PALAVRAS_POR_MIN} palavras por minuto, com cada número contado pelo que se fala em voz alta.",
        "",
        f"Divisão: {divisao}. Para trocar, mude `quem:` no frontmatter dos slides e gere de novo.",
        "",
        "A **deixa** de cada slide diz quem vem depois e quais são as últimas palavras da fala. Ela não é falada. Nas duas trocas de apresentador, a última frase da fala já anuncia o colega, e é ele quem avança o slide. Onde a fala traz **[clique]**, aperte a tecla uma vez: aparece um elemento que estava escondido.",
        "",
        f"Os slides depois do {n_falados} são o **Apêndice**: não entram nos 7 minutos e servem para os 3 minutos de perguntas.",
        "",
        "Como ensaiar: cada um lê a sua parte em voz alta com cronômetro, duas vezes, e depois os três ensaiam juntos uma vez, com as trocas. Se passar do tempo do slide, corte a penúltima frase da fala; a última é a deixa. As respostas para as perguntas estão em `PERGUNTAS.md`.",
        "",
        *blocos,
        "# Apêndice (não entra no tempo)",
        "",
        *apoio,
    ]
    (RAIZ / "ROTEIRO.md").write_text("\n".join(linhas).rstrip() + "\n", encoding="utf8", newline="\n")
    print(f"ROTEIRO.md gerado: {n_falados} slides falados e {len(apoio)} de apoio; tempo previsto {mmss(acumulado)}, estimativa pela fala {mmss(estimado_total)}")
    maior = max(acumulado, estimado_total)
    if maior > LIMITE_S:
        print("ATENCAO: passou de 7:00")
        sys.exit(1)
    if not FOLGA_MIN_S <= LIMITE_S - acumulado <= FOLGA_MAX_S:
        print(f"AVISO: a folga prevista ({LIMITE_S - acumulado} s) está fora da faixa de {FOLGA_MIN_S} a {FOLGA_MAX_S} s")


if __name__ == "__main__":
    main()
