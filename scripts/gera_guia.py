"""Gera o GUIA-GUSTAVO-TODAS-AS-PARTES.md e .pdf: para cada slide falado, a miniatura, a fala completa, três números
de cor (com a página do pacote da revisão 3) e as perguntas prováveis; no fim, o plano B de divisão.

Uso:  python -B -X utf8 scripts/gera_guia.py      (antes: pnpm export e scripts/pdf_para_png.py, para as miniaturas)

As falas e os tempos saem do slides.md (as mesmas notas do ROTEIRO.md). Os números e as páginas estão conferidos no
confere_numeros.py (MEMORIAL e DERIVADOS); as respostas resumem o PERGUNTAS.md.
"""
from pathlib import Path
import html
import subprocess
import sys
import tempfile

import markdown
import pymupdf

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from gera_roteiro import mmss, slides  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
MD = RAIZ / "GUIA-GUSTAVO-TODAS-AS-PARTES.md"
PDF = RAIZ / "GUIA-GUSTAVO-TODAS-AS-PARTES.pdf"
EDGE = Path("C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe")

# por slide falado: três números (valor, o que é, de onde vem) e perguntas (pergunta, resposta curta)
GUIA = {
    1: ([("92 m", "entre os encontros E1 e E2", "E1, p. 4 do pacote"),
         ("4 × 23 m", "vãos iguais", "E1, p. 4"),
         ("30,40 m", "largura total, dois tabuleiros de 15,15 m", "E1, p. 3")],
        [("Quem fala o quê?", "Fabio de 1 a 5, João Victor de 6 a 11, Gustavo de 12 a 16; quem termina anuncia o próximo.")]),
    2: ([("15,15 m", "por tabuleiro, seção E0", "E1, p. 3"),
         ("4,65 e 8,87 m", "nível normal e de cheia; a cheia cobre 82 m", "E1, p. 4"),
         ("4 × 23 m", "vãos, com os pilares no seco no nível normal", "E1, p. 4")],
        [("Por que quatro vãos de 23 m e não vãos menores?",
          "É a divisão com os três pilares no seco no nível normal e um só comprimento de viga. Vãos menores barateiam a viga, mas acrescentam pilares, e alguns caem na água."),
         ("O que é o terreno prolongado?",
          "O perfil tem 100 m levantados; fora dessa janela, o terreno segue a inclinação das bordas.")]),
    3: ([("4 × 23 = 92 m", "vãos iguais, pilares no seco", "E1, p. 4"),
         ("L/h = 11,8", "23 m ÷ 1,95 m; faixa de 10 a 15 para ponte rodoviária de concreto armado", "Aula 1, slide 81; apostila El Debs e Takeya, Tabela 4.2, p. 80"),
         ("6 a cada 2,83 m", "longarinas I sob a laje de 25 cm", "E1, p. 5")],
        [("De onde vem a faixa de 10 a 15?",
          "Da tabela de esbeltez da Aula 1 (slide 81), que é a Tabela 4.2 da apostila: ponte rodoviária em viga, concreto armado, l0/h de 10 a 15; protendida, 15 a 20.")]),
    4: ([("25 cm", "laje: pré-laje de 6 + capa de concreto de 19", "E1, p. 5"),
         ("TB-450", "450 kN em 6 rodas de 75 kN, 6,0 × 3,0 m, + 5 kN/m²", "E2, p. 22"),
         ("30 × 30 cm", "aparelhos de neoprene", "E4 9.8, p. 81")],
        [("O que é a pré-laje e por que vocês usaram?",
          "Placa pré-moldada de 6 cm apoiada nas mesas das longarinas, que vence 1,83 m e serve de fôrma para os 19 cm de capa de concreto moldada no local, sem escoramento sobre a água. A fase de construção foi verificada (E4 9.6)."),
         ("O que é superestrutura e infraestrutura?",
          "Pela apostila (El Debs e Takeya), a superestrutura vence o vão (laje, longarinas, transversinas); o aparelho de apoio fica entre ela e a infraestrutura (travessas, pilares, blocos e estacas)."),
         ("Por que a junta em P2 e não em P1 e P3?",
          "As vigas são biapoiadas em todos os tramos; só a laje é contínua sobre P1 e P3. Juntas Jeene de 4 cm só em E1, P2 e E2 (E1 3.4, p. 9 a 12); por isso o CIA ficou só junto delas.")]),
    5: ([("437 kN", "peso de cada longarina", "E1, p. 12"),
         ("48 m", "treliça lançadeira, apoiada no aterro de E1 e nas travessas", "E1, p. 12"),
         ("22 semanas", "prazo estimado pelo grupo, com a produção das vigas em paralelo às fundações", "hipóteses no slide")],
        [("Como a viga chega ao vão?",
          "Pela treliça lançadeira de 48 m, apoiada no aterro de E1 e nas travessas: a viga chega de carreta pelo aterro, é içada pelos dois carros, levada ao tramo e arriada sobre os aparelhos (E1 4.2, p. 12)."),
         ("De onde vêm os prazos?",
          "São estimativas do grupo: uma fôrma metálica com desforma diária dá as 48 vigas em cerca de 10 semanas; a treliça lança 2 a 4 vigas por dia; as etapas se sobrepõem."),
         ("Como é a prova de carga?",
          "Treminhões canavieiros carregados param nos dois tabuleiros, do meio do vão até junto dos apoios, e relógios comparadores medem a flecha; depois atravessam a ponte nos dois sentidos (prova dinâmica).")]),
    6: ([("43,1 kN/m", "permanente por longarina: viga 19,1 + laje 15,8 + barreiras, capa e recapeamento 8,3", "E2 Tabela 1, p. 22"),
         ("68,0 φ kN", "por eixo do TB-450 na L1: 75 × (0,504 + 0,403) × φ", "E2, p. 22 a 25"),
         ("7.282 kN·m e 1.401 kN", "momento de cálculo no vão e cortante em P2", "E4 Tabelas 1 e 2, p. 58")],
        [("Por que o salto aos 18 m?",
          "Ali começam os 5 m junto da junta de P2, onde vale o CIA de 1,25; o impacto passa de 1,23 para 1,53 e o momento de cálculo salta de 4.917 para 5.473 kN·m (p. 41)."),
         ("Por que o TB-450 encostado na barreira?",
          "É a posição transversal que mais carrega a L1 pela linha de influência de Engesser-Courbon: ordenadas 0,504 e 0,403 sob as rodas (E2, p. 24).")]),
    7: ([("18 Ø 25", "no meio do vão; o cálculo pede 17 (81,3 de 88,4 cm²)", "E4, p. 62"),
         ("67,4 MPa", "fadiga das barras para 175 MPa (61% de folga)", "E4, p. 65"),
         ("84,2 de 85 MPa", "fadiga dos estribos a 19,55 m: a menor folga, 1%", "E4, p. 66")],
        [("Por que a fadiga governa os estribos?",
          "Na fadiga a parcela do concreto cai à metade e o limite do estribo é 85 MPa; o estribo de P2 passou de 11,7 para 14,9 cm²/m."),
         ("Por que 18 barras se 17 bastavam?",
          "Para o arranjo ficar simétrico, com três camadas de 6 e cortes aos pares; custa 22 kg por viga, 0,8%.")]),
    8: ([("165 kN", "frenagem do TB-450 no trecho contínuo de 46 m", "Aula 12; complemento no Apêndice"),
         ("146, 90 e 115 kN", "força longitudinal em E1, P1 e P2 (frenagem + temperatura e retração); rigidezes 15.000, 21.200 e 10.300 kN/m, parcelas de 32, 46 e 22%", "rigidezes da Aula 13 e da Atividade 3"),
         ("20,7 m", "centro elástico do trecho E1-P2, a partir de E1; distorção do neoprene 0,27 de 0,5", "Atividade 3; Aulas 12 e 13")],
        [("Como a força se divide entre os apoios?",
          "Pela rigidez de cada apoio: o neoprene (G·A/h = 25 kN/cm por aparelho) em série com os pilares (3EI/L³). A frenagem de 165 kN se divide em 32, 46 e 22% (53 + 75 + 37). Temperatura e retração deslocam o tabuleiro a partir do centro elástico, a 20,7 m de E1: as forças se equilibram (93 = 15 + 78) e, em cada apoio, somam-se à frenagem no sentido desfavorável."),
         ("E o vento?",
          "Estimativa: 1,5 kN/m² em 3,0 m de altura exposta (viga, laje e barreira), 4,5 kN/m, cerca de 104 kN por apoio interno, dividido entre os aparelhos.")]),
    9: ([("23 m", "viga pré-moldada de 22,96 m para o vão de cálculo de 23,00 m entre eixos", "E4 9.8, p. 81"),
         ("100 × 16 e 60 × 25 cm", "mesa e talão; alma de 20 cm; altura de 195 cm", "E4 9.8, p. 81"),
         ("119 m²", "fôrma metálica por viga, 20 utilizações (SICRO)", "E4, p. 85")],
        [("Por que 23 m se a viga tem 22,96?",
          "A peça pré-moldada tem 22,96 m (E4 9.8); o vão de cálculo é de 23,00 m entre eixos dos apoios. Na fala arredondamos para 23 m."),
         ("Por que as transversinas estão tracejadas?",
          "São moldadas no local, como a laje; não fazem parte da peça pré-moldada.")]),
    10: ([("146°", "ângulo interno da dobra do N8, entre o ramo inclinado e a ponta; a barra gira 34°", "E4 9.4, p. 74; folha 1/2"),
          ("269 e 233 cm", "comprimentos de corte do N7 e do N8", "E4 9.4, p. 74 e 75"),
          ("135°", "ganchos do N11, estribo da mesa, Ø 8 c/15", "folha 1/2, nota dos ganchos")],
         [("Por que 146° e não 135° ou 136°?",
           "O ângulo acompanha a inclinação da mísula: a ponta sobe na vertical, junto do ramo do N7, e o ramo inclinado é paralelo à mísula (33 × 49,5 cm). Na referência da Aula 12, com outra mísula, dá 136°.")]),
    11: ([("17,5 cm", "ponta do estribo da alma (N7) dentro da laje", "E4 9.4, p. 74"),
         ("146°", "ganchos do estribo do talão (N8), que acompanha a mísula", "E4 9.4, p. 74"),
         ("18, 16 e 10 Ø 25", "barras no meio do vão, em B-B e no apoio", "E4, p. 62")],
        [("Como é o estribo?",
          "Duas barras em J por posição na alma, com as pontas entrando 17,5 cm na laje, como na referência da Aula 12; o do talão acompanha a mísula."),
         ("Mudou algum cálculo?",
          "Nenhuma verificação mudou: os dois ramos na alma continuam nas mesmas posições.")]),
    12: ([("189 kg/m³", "taxa com 15% de folga (3.313 kg ÷ 17,5 m³)", "E4 item 10, p. 83"),
          ("63,4 cm", "espessura média: 221 m³ de um tramo ÷ 15,15 × 23 m", "E4 item 10, p. 83"),
          ("57 kg/m²", "aço das longarinas por m² de tabuleiro", "E4 item 10, p. 83")],
         [("Isso é muito ou pouco?",
           "Na mesma base (sem folga, com traspasses), a L1 tem 174 kg/m³: acima das equipes de 2019 (136) e 2020 (129, contínua), abaixo do Viaduto 1 (315), Tabela 17. Protendidas de 20 m têm 80 a 130 kg/m³ de passiva (Coelho, 2023). Para espessura média e kg/m² não há índice nas aulas."),
          ("Quanto daria sem a folga?", "165 kg/m³ sem folga nem traspasses; 174 sem folga e com traspasses (p. 86).")]),
    13: ([("R$ 48 mil", "custo direto de uma longarina, SINAPI de 10/2026", "E4 Tabela 18, p. 85"),
          ("65%", "parcela do aço no custo", "E4, p. 85"),
          ("R$ 62 mil", "com o BDI do DNIT de 30% (R$ 58 mil com o do TCU, 21%)", "E4, p. 85")],
         [("O que entra no custo?", "A fabricação da longarina no canteiro: aço, concreto e fôrma. Transporte, içamento, laje e infraestrutura estão no custo da ponte, slide 16."),
          ("De onde vem o BDI?", "DNIT (SICRO), obras de arte especiais de médio porte, 30,04%; a média do TCU, 20,97%, vem do Acórdão 2622/2013.")]),
    14: ([("R$ 1.658 por m²", "custo direto da ponte no adotado, com a infraestrutura estimada", "estudo paramétrico, ESTUDO.md"),
          ("23 m e 1,95 m", "vão e altura do ponto viável mais barato", "estudo paramétrico"),
          ("8,1%", "o que a superestrutura economizaria com 5 vãos, com dois pilares na água", "ESTUDO.md")],
         [("Por que o custo por m² cai quando o vão aumenta?",
           "A viga fica mais cara, mas há menos pilares, blocos e estacas, que pesam mais; a soma cai até 23 m, e com vãos maiores nenhuma viga da seção passa."),
          ("Por que só esses vãos?", "São as divisões inteiras dos 92 m, de 2 a 8 vãos; com 46 m nada passa.")]),
    15: ([("1,0%", "economia sem a 18ª barra, com 45 cm de ancoragem e estribos ajustados", "ESTUDO.md"),
          ("3,2%", "com CIA 1,0 na viga; no projeto a junta de P2 mantém o CIA", "ESTUDO.md"),
          ("174 contra 315 kg/m³", "L1 contra o Viaduto 1, na mesma base (sem folga, com traspasses)", "E4, p. 86")],
         [("As duas conclusões se contradizem?",
           "Não: na concepção (vão, altura, número de vigas) o adotado é o ponto viável mais barato; no detalhamento, com a mesma geometria, ainda dá para tirar cerca de 1% do aço. O teto de 10,6% usa a armadura exatamente igual à necessária, sem barras comerciais."),
          ("Os 3,2% valem para a viga apresentada?",
           "Exigem recalcular com CIA de 1,0 na viga e refazer as emendas; no projeto mantivemos 1,25 junto da junta.")]),
    16: ([("R$ 5,0 a 6,2 milhões", "a ponte com BDI de 30% (DNIT); R$ 3,9 a 4,7 milhões de custo direto", "longarinas calculadas + estimados do estudo"),
          ("R$ 1,8 a 2,2 mil", "por m² de tabuleiro, com BDI", "2 × 92 × 15,15 m²"),
          ("2 a 3 famílias", "capital para viver de renda no padrão DIEESE, cerca de R$ 2,4 milhões por família", "DIEESE, maio de 2026; retirada real de 4% ao ano")],
         [("O que é calculado e o que é estimado?",
           "Calculadas: as 48 longarinas (R$ 48 mil cada). Estimados pelo estudo paramétrico, com volumes da Entrega 1 e preços SINAPI e SICRO: laje e transversinas, montagem e infraestrutura (sem ou com aço). Aço da laje, barreiras, pavimento, encontros e aterros não entram na conta."),
          ("De onde vem a comparação com as famílias?",
           "Salário mínimo necessário do DIEESE em maio de 2026, R$ 7.999,44 por mês para família de 4 (R$ 96 mil por ano); com retirada real de 4% ao ano, cerca de R$ 2,4 milhões por família. Só cerca de 1% dos adultos brasileiros tem patrimônio acima de R$ 2 milhões (UBS); juntar R$ 2,4 milhões em 35 anos a 4% real pede cerca de R$ 2,7 mil por mês.")]),
}

PLANO_B = """## Plano B: se faltar alguém

Tempos do slides.md: slides 1 a 5 somam {t15}, 6 a 11 somam {t611}, 12 a 16 somam {t1216}; 1 a 7 somam {t17} e 8 a 16 somam {t816}.

| Situação | Divisão | Tempos | Troca |
|---|---|---|---|
| Falta o João Victor | Fabio 1 a 7; Gustavo 8 a 16 | {t17} e {t816} | no fim do slide 7, o Fabio diz "o Gustavo mostra as forças horizontais e os desenhos"; no slide 11, cortar "O Gustavo mostra as taxas e o custo" |
| Falta o Fabio | Gustavo 1 a 7; João Victor 8 a 16 | {t17} e {t816} | no slide 5, cortar "O João Victor mostra as cargas"; no fim do slide 7, "o João Victor mostra as forças horizontais"; no slide 11, o João Victor corta "O Gustavo mostra as taxas e o custo" |
| Faltam os dois | Gustavo 1 a 16 | {t116} | sem trocas; cortar as frases de passagem dos slides 5 e 11 |

Quem assume mais slides lê antes a página daquele slide neste guia e ouve o áudio do ensaio.
"""


def main():
    falados = [(c, f) for c, f, _ in slides() if not c["apoio"]]
    assert len(falados) == 16
    t = [int(c["tempo"]) for c, _ in falados]
    soma = lambda a, b: mmss(sum(t[a - 1:b]))  # noqa: E731
    md = ["# Guia do Gustavo: todas as partes", "",
          "Para apresentar qualquer slide, se o Fabio ou o João Victor faltar. Para cada slide falado: a imagem, a fala completa (igual às notas do deck), "
          "três números para saber de cor, com a página do pacote (ou o estudo paramétrico), e as perguntas prováveis.", "",
          "**Áudio do ensaio:** as 16 falas narradas (voz Piper, local) estão em `apresentacao-final/public/ensaio/slide-01.mp3` a `slide-16.mp3`, "
          "e no deck aberto com `pnpm dev`, pelo ensaio do Slidev. Também em `dist/ensaio/`.", ""]
    for n, (c, fala) in enumerate(falados, 1):
        nums, pergs = GUIA[n]
        titulo = c.get("title") if n > 1 else c.get("titulo")
        md += [f"## Slide {n} · {titulo}", "",
               f"<img class=\"mini\" src=\"_conferencia/slide-{n:02d}.png\" alt=\"slide {n}\">", "",
               f"**Quem fala no plano A:** {c['quem']} · tempo {mmss(int(c['tempo']))}", "",
               "**Fala:** " + " ".join(fala.split()), "",
               "**De cor:**", ""]
        md += [f"- **{v}**: {o} ({src})" for v, o, src in nums]
        md += ["", "**Perguntas prováveis:**", ""]
        md += [f"- *{p}* {r}" for p, r in pergs]
        md += [""]
    md += [PLANO_B.format(t15=soma(1, 5), t611=soma(6, 11), t1216=soma(12, 16), t17=soma(1, 7), t816=soma(8, 16), t116=soma(1, 16))]
    texto = "\n".join(md)
    MD.write_text(texto, encoding="utf8", newline="\n")

    corpo = markdown.markdown(texto, extensions=["tables"])
    corpo = corpo.replace('src="_conferencia/', f'src="{(RAIZ / "_conferencia").as_uri()}/')
    css = """
@page { size: A4; margin: 10mm 13mm; }
body { font-family: 'Segoe UI', Arial, sans-serif; font-size: 9.6pt; line-height: 1.3; color: #16181d; }
h1 { font-size: 16pt; margin: 0 0 4pt; }
h2 { font-size: 11.5pt; margin: 10pt 0 4pt; padding-bottom: 1.5pt; border-bottom: 1.2pt solid #1f2a37; break-after: avoid; }
p { margin: 0 0 4pt; } ul { margin: 0 0 4pt; padding-left: 15pt; } li { margin: 0 0 2pt; }
img.mini { width: 62mm; float: right; margin: 0 0 4pt 8pt; border: 0.5pt solid #999; }
h2 { clear: both; }
table { border-collapse: collapse; width: 100%; } th, td { border-bottom: 0.5pt solid #bbb; padding: 2pt 5pt 2pt 0; text-align: left; vertical-align: top; }
code { font-family: Consolas, monospace; font-size: 9pt; }
"""
    pagina = f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>{html.escape("Guia do Gustavo")}</title><style>{css}</style></head><body>{corpo}</body></html>'
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        arq = Path(tmp) / "guia.html"
        arq.write_text(pagina, encoding="utf8")
        subprocess.run([str(EDGE), "--headless", "--disable-gpu", "--no-pdf-header-footer", "--allow-file-access-from-files",
                        f"--user-data-dir={tmp}/perfil", f"--print-to-pdf={PDF}", arq.as_uri()], check=True, capture_output=True, timeout=180)
    doc = pymupdf.open(PDF)
    print(f"{PDF.name}: {len(doc)} páginas; imagens na primeira página: {len(doc[0].get_images())}")


if __name__ == "__main__":
    main()
