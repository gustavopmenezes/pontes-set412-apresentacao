"""Confere os números do deck, do PERGUNTAS.md e do BRIEFING.md contra o memorial (pacote da Entrega 4, revisão 3).

Uso:  python -B -X utf8 scripts/confere_numeros.py

O que faz:
1. abre o pacote só para leitura e extrai o texto de cada página;
2. para cada linha de MEMORIAL, procura o valor na página citada do pacote;
3. para cada linha de DERIVADOS, refaz a conta e compara com o valor escrito;
4. varre slides.md (slide, fórmulas e notas), PERGUNTAS.md e BRIEFING.md e acusa todo número que não esteja em nenhuma das listas;
5. escreve CONFERENCIA-NUMEROS.md e sai com erro se algo não bater.

Referências (página, item, tabela, norma, data) são retiradas antes da varredura. Os números que só existem
dentro das figuras originais (PNG) não passam por aqui: a figura é a do memorial.
"""
from pathlib import Path
import hashlib
import math
import re
import sys
import time

import pymupdf

RAIZ = Path(__file__).resolve().parent.parent
REV = "rev3-desenhos"
PACOTE = RAIZ.parent / "entrega-4" / REV / "ENTREGA 4 - PONTES DE CONCRETO - PACOTE.pdf"

# (valor como aparece no deck, o que é, página do pacote, texto a procurar na página [opcional])
MEMORIAL = [
    # Entrega 1 (páginas 1 a 18 do pacote)
    ("0,40", "largura de cada barreira New Jersey, m", 3),
    ("2,50", "acostamento externo, m", 3),
    ("3,75", "faixa de rolamento, m", 3),
    ("0,60", "acostamento interno, m", 3),
    ("15,15", "largura de cada tabuleiro, m", 3),
    ("30,40", "largura total da travessia, m", 3),
    ("0,10", "junta longitudinal entre os tabuleiros, m", 3),
    ("4,65", "cota do nível normal (C.M.N.), m", 4),
    ("8,87", "cota do nível de cheia (C.M.C.), m", 4),
    ("5 à 87", "estacas entre as quais a cheia cobre o vale", 4, "estacas 5 e 87"),
    ("82", "extensão sujeita a inundação, m", 4, "82 m"),
    ("0 e 92", "estacas dos encontros", 4, "estacas 0 e 92"),
    ("23,00", "vão de cada tramo, m", 4),
    ("23", "vão de cada tramo, m (fala)", 4, "23,00"),
    ("4 × 23,00", "quatro vãos de 23,00 m", 4, "4 vãos de 23,00"),
    ("92", "distância entre encontros, m", 4, "92 metros"),
    ("11,8", "esbeltez vão/altura da viga", 4),
    ("4,73, 4,89 e 4,73", "alturas dos fustes, m", 4, "4,73 / 4,89 / 4,73"),
    ("14,10", "cota do greide, m", 5),
    ("0,31", "inclinação do terreno prolongado à esquerda, m/m", 5, "0,31 m/m"),
    ("0,50 m/m", "inclinação do terreno prolongado à direita", 5, "0,50"),
    ("100 m levantados", "janela levantada do perfil, m", 5, "janela de 100 m"),
    ("−12", "estaca em que o greide encontra o terreno prolongado, à esquerda", 6, "-12"),
    ("106", "estaca em que o greide encontra o terreno prolongado, à direita", 6, "+106"),
    ("69", "estaca do pilar P3", 4, "estaca 69"),
    ("2 e 3 m", "faixa usual de espaçamento entre longarinas", 6, "200 cm e 300 cm"),
    ("20 a 25 cm", "espessura de laje compatível com esse espaçamento", 7, "20-25 cm"),
    ("3,00", "gabarito acima da cheia, m", 5),
    ("3 metros", "gabarito acima da cheia, m (fala)", 5, "3,00 m"),
    ("22,50", "distância entre aparelhos de apoio, m", 5),
    ("2,83", "distância entre eixos de longarinas, m", 6),
    ("6 longarinas", "longarinas por tabuleiro", 6),
    ("10 a 15", "faixa de esbeltez, ponte rodoviária em concreto armado", 7),
    ("25", "espessura da laje, cm", 7, "25 cm"),
    ("6 + 19", "pré-laje + capa, cm", 8, "0,06 + 0,19"),
    ("6 cm", "pré-laje, cm", 7, "6 cm"),
    ("1,95", "altura da longarina, m", 8),
    ("195", "altura da longarina, cm", 8, "1,95 m"),
    ("22,96", "comprimento da longarina pré-moldada, m", 8),
    ("100, 20 e 60", "mesa, alma e talão da longarina, cm", 8, "1,00 / 0,20 / 0,60"),
    ("40 × 170", "seção da transversina, cm", 8, "0,40 × 1,70"),
    ("40 por 170", "seção da transversina, cm (fala)", 8, "0,40 × 1,70"),
    ("3 Ø 100", "pilares por eixo, diâmetro em cm", 8, "Ø 1,00 m"),
    ("100 × 160", "travessa, cm", 8, "1,00 × 1,60"),
    ("2 estacas Ø 80", "estacas por bloco", 8),
    ("2 de apoio + 1", "transversinas por tramo", 9, "3 por tramo"),
    ("2 × 46", "trechos de laje contínua, m", 9, "dois trechos contínuos de 46 m"),
    ("60", "trecho usual de laje contínua, m", 9, "cerca de 60 m"),
    ("4 cm", "abertura da junta e da fresta, cm", 9, "abertura de 4 cm"),
    ("437", "peso de cada longarina, kN", 12, "437 kN"),
    ("48", "comprimento da treliça lançadeira, m", 12, "48 m"),
    # Entrega 2 (páginas 19 a 34)
    ("94,69", "peso da laje de 25 cm no tabuleiro, kN/m", 22),
    ("43,12", "ação permanente por longarina, kN/m", 22),
    ("258,74", "ação permanente do tabuleiro, kN/m", 22),
    ("10,72", "barreiras New Jersey do tabuleiro, kN/m", 22),
    ("10,33", "pavimentação asfáltica do tabuleiro, kN/m", 22),
    ("28,70", "recapeamento do tabuleiro, kN/m", 22),
    ("3 cm", "capa asfáltica", 22, "3 cm × 14,35"),
    ("2,63", "painel de transversina entre almas, m", 22),
    ("1,70", "altura da transversina, m", 22, "2,63 · 1,70"),
    ("22,36", "meia transversina de meio de vão sobre a L1, kN", 22),
    ("75", "carga estática de roda do TB-450, kN", 22, "P = 75 kN"),
    ("2,770", "área da linha de influência sob a multidão", 26),
    ("0,549", "ordenada da LI transversal na borda", 24),
    ("0,504", "ordenada sob a primeira roda", 24),
    ("0,403", "ordenada sob a segunda roda", 24),
    ("67,97", "Q1 do trem-tipo completo, kN por eixo", 25),
    ("13,85", "q1 do trem-tipo, kN/m", 26),
    ("7,05", "q2 do trem-tipo, kN/m", 26),
    ("54,37", "Q2 do trem-tipo simplificado, kN", 26),
    ("1,290", "CIV", 31),
    ("0,95", "CNF", 31),
    ("1,25", "CIA", 31),
    ("1,53", "φ com CIA", 31),
    ("1,23", "φ sem CIA", 31),
    ("5 m", "faixa de aplicação do CIA junto da junta, m", 31),
    # Entrega 3 (páginas 35 a 52)
    ("0,1%", "diferença na validação com o exemplo da disciplina", 36),
    ("1,2259", "φ sem CIA", 38),
    ("1,5324", "φ com CIA", 38),
    ("18,00", "abscissa em que começa o CIA, m", 38),
    ("18 metros", "abscissa em que começa o CIA, m (fala)", 38, "18,00"),
    ("1.464,8", "Md da transversina no vão central, kN·m", 46, "1464,8"),
    ("84,9", "momento permanente da transversina no vão central, kN·m", 46, "1,35 · 84,9"),
    ("900,1", "momento da carga móvel da transversina no vão central, kN·m", 46, "1,5 · 900,1"),
    ("8,97", "carga permanente da laje, kN/m²", 48),
    # Entrega 4, revisão 3 (páginas 53 a 88; as folhas são as páginas 89 a 91)
    ("3,0", "cobrimento nominal, cm", 55, "3,0 cm"),
    ("0,3", "limite de abertura de fissuras, mm", 55, "0,3 mm"),
    ("1,35", "γg", 56),
    ("1,5", "γq", 56),
    ("0,5", "ψ1 da combinação frequente", 56),
    ("17,25", "seção intermediária, m", 55),
    ("11,50", "meio do vão, m", 55),
    ("7.281,9", "Md no meio do vão, kN·m", 58),
    ("1.401,2", "Vd em P2, kN", 58),
    ("1.257,8", "Vd em P1, kN", 58),
    ("2.922,3", "Mfad,máx em x = 18,00 m (dir.), kN·m", 58),
    ("1.996,5", "Mfad,mín em x = 18,00 m, kN·m", 58),
    ("507,1", "Vg no apoio, kN", 58),
    ("477,7", "φ·Vq no apoio P2, kN", 58),
    ("4.917,1", "Md em x = 18,00 m sem CIA, kN·m", 58),
    ("5.472,6", "Md em x = 18,00 m com CIA, kN·m", 58),
    ("191,5", "largura colaborante bf, cm", 59),
    ("220", "altura da seção composta, cm", 59, "220 cm"),
    ("12.408", "área da seção composta, cm²", 59),
    ("20 + 131,5 + 40,0", "parcelas de bf, cm", 59),
    ("18,91", "armadura mínima de flexão, cm²", 60),
    ("496", "armadura máxima, cm²", 60),
    ("7,6", "0,8x máximo no ELU, cm", 60, "7,6 cm"),
    ("6 + 6 + 6", "barras por camada no meio do vão", 61),
    ("4,75", "posição das barras de dentro, cm do eixo", 61),
    ("14,75", "posição das barras do meio, cm do eixo", 61),
    ("24,75", "posição das barras de canto, cm do eixo", 61),
    ("209,75", "altura útil no meio do vão, cm", 61, "209,750"),
    ("7,0", "vão livre para o vibrador, cm", 61, "7,0 cm"),
    ("5 cm", "vão mínimo adotado para o vibrador", 61),
    ("45°", "inclinação das bielas no modelo I", 62),
    ("81,32", "As necessária no meio do vão, cm²", 62),
    ("88,36", "As adotada no meio do vão, cm²", 62),
    ("83,45", "As das 17 barras que o cálculo pede, cm²", 62),
    ("17", "barras que bastariam no meio do vão", 62, "17 barras"),
    ("49,09", "As que chega ao apoio, cm²", 62),
    ("68,73", "As das 14 barras inteiramente ancoradas em x = 18,00 m, cm²", 62),
    ("211,18", "altura útil com 14 barras, cm", 62),
    ("0,4", "braço de alavanca z = d − 0,4x", 62, "0,4 · "),
    ("0,27", "coeficiente de VRd2", 63, "0,27 · "),
    ("0,9", "braço 0,9·d dos estribos", 63, "0,9 · "),
    ("0,45", "fcd,fad = 0,45·fcd", 65, "0,45 · "),
    ("95", "limite de fadiga das barras desviadas (dobradas com pino de 8ϕ), MPa", 64, "95 MPa"),
    ("212,7", "σs,máx em x = 18,00 m (dir.), MPa", 65),
    ("145,3", "σs,mín em x = 18,00 m, MPa", 65),
    ("36,28", "linha neutra no estádio II com 14 barras, cm", 65),
    ("0,25 m", "grade da varredura do vão", 67),
    ("18 Ø 25", "barras no meio do vão", 62),
    ("16 Ø 25", "barras em x = 17,25 m", 62),
    ("14 Ø 25", "barras inteiramente ancoradas em x = 18,00 m", 62),
    ("10 Ø 25", "barras no apoio", 62),
    ("2.718", "VRd2, kN", 63),
    ("0,515", "Vd/VRd2 em P2", 63),
    ("11,69", "estribo pelo ELU em P2, cm²/m", 63),
    ("2,81", "estribo mínimo, cm²/m", 63),
    ("15,70", "Ø 10 c/10, cm²/m", 63),
    ("153,14", "decalagem do lado de P2, cm", 64),
    ("161,61", "decalagem do lado de P1, cm", 64),
    ("62,3", "Δσs no meio do vão, MPa", 64),
    ("175", "limite de fadiga das barras, MPa", 64, "175 MPa"),
    ("4,14", "tensão de fadiga do concreto, MPa", 65),
    ("12,86", "limite de fadiga do concreto, MPa", 65),
    ("67,4", "maior Δσs do vão, MPa", 65),
    ("85", "limite de fadiga dos estribos, MPa", 65, "85 MPa"),
    ("507,10", "|V| mínimo de fadiga em P2, kN", 65),
    ("745,96", "|V| máximo de fadiga em P2, kN", 65),
    ("220,79", "Vc de fadiga, kN", 65),
    ("108,2", "Δσsw com a armadura do ELU, MPa", 65),
    ("80,6", "Δσsw em P2 com Ø 10 c/10, MPa", 66),
    ("14,89", "estribo necessário em P2 com a fadiga, cm²/m", 66),
    ("12,44", "estribo necessário em x = 19,55 m, cm²/m", 66),
    ("12,56", "Ø 10 c/12,5, cm²/m", 66),
    ("84,2", "Δσsw em x = 19,55 m, MPa", 66),
    ("19,55", "seção mais apertada, m", 66),
    ("9,95", "estribo pelo ELU em P1, cm²/m", 66),
    ("11,91", "estribo necessário em P1 com a fadiga, cm²/m", 66),
    ("3,39", "estribo pelo ELU em x = 17,25 m, cm²/m", 66),
    ("9,22", "estribo necessário em x = 17,25 m, cm²/m", 66),
    ("7,85", "Ø 10 c/20, cm²/m", 66),
    ("0,134", "wk no meio do vão, mm", 67),
    ("0,146", "maior wk do vão, em x = 18,00 m, mm", 67),
    ("1,869", "τd na ligação mesa-alma, MPa", 68),
    ("6,48", "limite da biela na ligação mesa-alma, MPa", 68),
    ("4,69", "costura mesa-alma junto de P2, cm²/m", 68),
    ("1,5 cm²/m", "costura mínima", 68),
    ("2,90 m", "costura acima do mínimo para x ≤ 2,90 m", 68),
    ("18,95", "costura acima do mínimo para x ≥ 18,95 m", 68),
    ("17,15 a 18,40", "seção de emenda E6, onde cai x = 17,25 m", 70),
    ("5 barras de traspasse", "barras de traspasse do Ø 25 em x = 17,25 m", 70),
    ("68,84", "comprimento de ancoragem básico, cm", 71),
    ("1.023,0", "força a ancorar no apoio, kN", 72),
    ("23,53", "As,calc no apoio, cm²", 72),
    ("22,90", "comprimento das barras corridas, m", 72),
    ("19,90", "comprimento do par cortado, m", 72),
    ("17,90", "comprimento do par cortado, m", 72),
    ("13,40", "comprimento do par cortado, m", 72),
    ("8,60", "comprimento do par cortado, m", 72),
    ("2,18", "menor folga do diagrama decalado, cm²", 72),
    ("7,20", "distância ao apoio da menor folga do decalado, m", 71),
    ("30 × 30", "aparelho de apoio, cm", 73),
    ("38", "face interna do aparelho à ponta da viga, cm", 73, "38 cm"),
    ("35", "comprimento disponível para ancorar, cm", 73, "35 cm"),
    ("4,0", "cobrimento lateral das barras de canto, cm", 73, "4,0 cm"),
    ("7,5", "3 Ø, cm", 73, "7,5 cm"),
    ("33,0", "ancoragem reta necessária, cm", 73),
    ("33 centímetros", "ancoragem reta necessária, cm (fala)", 73, "33,0"),
    ("35,0", "ancoragem disponível, cm", 73),
    ("25,0", "ancoragem mínima, cm", 73),
    ("10 barras", "mínimo de barras para a ancoragem reta caber", 73, "pelo menos 10 barras"),
    ("3,45", "fim do trecho c/10, m", 74),
    ("c/10", "espaçamento de estribos", 74),
    ("c/12,5", "espaçamento de estribos", 74),
    ("c/15", "espaçamento de estribos", 74),
    ("c/20", "espaçamento de estribos", 74),
    ("10 Ø 10", "barras de pele por face", 75),
    ("Ø 10", "diâmetro dos estribos e da pele", 74),
    ("10 milímetros", "diâmetro dos estribos (fala)", 74, "Ø 10"),
    ("0,057", "wk na pele, mm", 76),
    ("40 cm", "balanço da mesa, cm", 77, "40 cm"),
    ("4 Ø 16", "armadura superior da mesa", 77),
    ("Ø 8 c/15", "estribo da mesa", 77),
    ("0,40 m", "balanço da mesa, m", 77),
    ("1,83", "vão livre da pré-laje, m", 77),
    ("19", "capa moldada no local, cm", 77, "19 cm"),
    ("7,25", "carga na fase de construção, kN/m²", 77),
    ("1,0 kN/m²", "carga de construção", 77),
    ("6,63", "reação da pré-laje na ponta da mesa, kN/m", 77),
    ("5,17", "Md do balanço da mesa, kN·m/m", 77),
    ("0,95 cm²/m", "As calculada no balanço da mesa", 77, "0,95 cm2/m"),
    ("2,90", "As mínima do balanço da mesa, cm²/m", 77, "2,90 cm2/m"),
    ("3,35", "Ø 8 c/15, cm²/m", 78),
    ("12 m", "comprimento das barras comerciais", 78),
    ("4,60 a 7,65", "trecho sem espelho, emendas das corridas, m", 79),
    ("15,35 a 18,40", "trecho sem espelho, emendas das corridas, m (a frase vira a página; os dois extremos estão na Tabela 13)", 80, "15,35 a 16,60"),
    ("212,75", "altura útil das 10 barras do apoio, cm", 73),
    ("33,2", "ancoragem necessária com a altura útil do apoio, cm", 73),
    ("173,6", "taxa de aço da L1 sem folga e com os traspasses, kg/m³", 86),
    ("174", "o mesmo, na Tabela 17 de comparação, kg/m³", 84, "18 Ø 25 174"),
    ("80 a 130", "armadura passiva de longarinas protendidas de 20 m (Coelho, 2023), kg/m³", 84, "80 e 130"),
    ("20 m", "vão das longarinas protendidas de Coelho (2023)", 84, "vão de 20 m"),
    ("15 a 20", "esbeltez de ponte rodoviária protendida na tabela da Entrega 1", 7, "15 a 20"),
    ("47.974,47", "custo direto de uma longarina na Tabela 18, R$", 85),
    ("826,08", "custo das longarinas por m² de tabuleiro, R$/m²", 85),
    ("62.386,00", "preço de uma longarina com o BDI do DNIT, R$", 85),
    ("1.074,23", "longarinas por m² de tabuleiro com o BDI do DNIT, R$/m²", 85),
    ("58.034,72", "preço de uma longarina com o BDI do TCU, R$", 85),
    ("65%", "aço no custo direto da longarina", 85, "65%"),
    ("24%", "concreto no custo direto da longarina", 85, "24%"),
    ("125", "traspasse das barras de Ø 25, cm", 79, "125 cm"),
    ("1,8", "α0t do traspasse", 79),
    ("124,9", "traspasse calculado, cm", 79),
    ("33%", "limite inferior da faixa de α0t = 1,8", 79),
    ("36%", "barras emendadas na seção mais carregada", 80),
    ("50%", "limite de barras emendadas na mesma seção", 80),
    ("4,60 a 5,85", "seção de emenda E1, m", 80),
    ("5 das 14", "barras emendadas e presentes na seção E1", 80, "5 (família A)"),
    ("2.880,98", "aço de uma longarina sem folga, kg", 83),
    ("880,058", "estribos N7 e N8 na Tabela 16, kg", 83),
    ("3.313,13", "aço de uma longarina com 15% de folga, kg", 83),
    ("15%", "folga do roteiro", 82),
    ("17,4955", "volume de uma longarina, m³", 83),
    ("0,762", "área da seção da longarina, m²", 81),
    ("432,1", "folga de 15%, kg", 87),
    ("156,4", "aço dos traspasses, kg", 81),
    ("189,4", "taxa de aço da longarina, kg/m³", 83),
    ("175,0", "taxa da revisão 2, citada na nota de revisão", 54, "era 175,0"),
    ("104,97", "volume das seis longarinas, m³", 83),
    ("87,11", "volume da laje de um tramo, m³", 83),
    ("28,87", "volume das três transversinas, m³", 83),
    ("220,95", "volume de concreto de um tramo, m³", 83),
    ("348,45", "área de tabuleiro de um tramo, m²", 83),
    ("0,634", "espessura média da superestrutura, m", 83),
    ("57,0", "aço das longarinas por m² de tabuleiro, kg/m²", 83),
    ("9%", "folga da armadura de flexão no meio do vão", 85),
    ("36%", "fadiga das barras no meio do vão, fração do limite", 85),
    ("45%", "fissuração no meio do vão, fração do limite", 85),
    ("22,0", "aço a mais do arranjo simétrico, kg", 85),
    ("0,8%", "aço a mais do arranjo simétrico, fração do aço sem folga", 85),
    ("24 m", "vão do Viaduto 1", 86),
    ("1,63", "altura da seção composta do Viaduto 1, m", 84),
    ("6.971", "Md do Viaduto 1, kN·m", 86),
    ("7.282", "Md da L1 arredondado, kN·m", 86),
    ("28 Ø 25", "armadura de flexão do Viaduto 1", 84),
    ("22.615", "aço das vigas do Viaduto 1, kg", 86),
    ("71,85", "concreto das vigas do Viaduto 1, m³", 86),
    ("315", "taxa de aço do Viaduto 1 sem folga, kg/m³", 86, "315 kg/m³"),
    ("129", "taxa da equipe de 2020, Tabela 17, kg/m³", 84, "6 Ø 25 129"),
    ("136", "ângulo do gancho do N8 na referência da Aula 12, graus", 74, "136°"),
    ("21,35", "vão da equipe de 2019, Tabela 17, m", 84),
    ("1,55", "início do par de 19,90 m, a partir do eixo do apoio (Tabela 10)", 72, "1,55 1,55 a 21,45"),
    ("2,55", "início do par de 17,90 m (Tabela 10)", 72, "2,55 2,55 a 20,45"),
    ("4,80", "início do par de 13,40 m (Tabela 10)", 72, "4,80 4,80 a 18,20"),
    ("136", "taxa da equipe de 2019, Tabela 17, kg/m³", 84, "13 Ø 25 136"),
    ("10,5", "L/h da L1 com a laje, Tabela 17", 84, "2,20 10,5"),
    ("4.917,1", "Md,máx em x = 18 m com φ = 1,2259, kN·m", 41),
    ("5.472,6", "Md,máx em x = 18 m com φ = 1,5324, kN·m", 41),
    ("164,7", "taxa de aço da L1 sem folga, kg/m³", 86),
    ("0,548", "área da viga do Viaduto 1 no vão, m²", 86),
    ("100 × 16", "mesa da viga, cm", 81),
    ("60 × 25", "talão da viga, cm", 81),
    ("21", "mísula superior, cm", 81, "mísula superior de 21"),
    ("30", "mísula inferior, cm", 81, "mísula inferior de 30"),
    ("20 cm", "alma da viga", 81, "alma de 20 cm"),
    ("30 × 30 × 5", "aparelho de neoprene, cm", 81),
    ("23 cm", "centro do aparelho até a ponta da viga", 81, "a 23 cm da ponta"),
    ("17,50", "volume de uma longarina, m³", 81),
    ("437,4", "peso de uma longarina, kN", 81),
    ("17,5", "ponta do N7 dentro da laje, cm", 74, "17,5 cm"),
    ("146°", "gancho do N8", 74, "146°"),
    ("269", "corte do N7, cm", 74),
    ("233", "corte do N8, cm", 74),
    ("7,71", "aço de estribo por posição, m", 74),
    ("167", "posições de estribo na viga", 74, "167 posições"),
    ("13 × 209", "estribo da alma fechado da revisão 2, cm", 74),
    ("90°", "gancho da ponta do N7", 74, "gancho de 90°"),
    ("4 das 10", "barras que chegam a P2 só pela ancoragem", 86, "Das 10 barras que chegam a P2, quatro"),
    ("794", "estribos da alma e do talão, kg", 86, "794 kg"),
    ("28%", "estribos da alma e do talão, fração do aço sem folga", 86),
    ("18 posições", "posições de estribo a mais nas emendas", 86),
    ("11%", "peças de detalhamento, fração do aço sem folga", 86),
    ("316", "peças de detalhamento, kg", 86, "somam 316 kg"),
    ("0,92", "razão da flexão no ELU", 87),
    ("76,36", "As exigida pelo diagrama decalado a 7,20 m do apoio, cm²", 87),
    ("78,54", "As disponível a 7,20 m do apoio (16 Ø 25), cm²", 87),
    ("0,97", "razão da cobertura do diagrama decalado", 87),
    ("0,52", "razão da biela comprimida", 87),
    ("0,99", "razão dos estribos e da fadiga dos estribos", 87),
    ("0,39", "razão da fadiga da armadura longitudinal", 87),
    ("0,32", "razão da fadiga do concreto", 87),
    ("0,49", "razão da abertura de fissuras", 87),
    ("0,19", "razão da abertura de fissuras na pele", 87),
    ("0,29", "razão da ligação mesa-alma", 87),
    ("0,94", "razão da ancoragem no apoio", 87),
    ("0,71", "razão das emendas na mesma seção", 87),
    ("0,87", "razão da armadura transversal da mesa", 87),
]

# (valor como aparece, o que é, conta em Python, de onde vêm as parcelas)
DERIVADOS = [
    ("7.985", "Ø 40 da longarina da equipe de 2018, kg (conta nossa)", "809.5 * 9.865", "809,5 m × 9,865 kg/m, folhas do detalhamento de 2018"),
    ("3.235", "estribos da longarina da equipe de 2018, kg (conta nossa)", "292 * 2 * 5.75 * 0.963", "292 posições × 2 peças × 5,75 m × 0,963 kg/m"),
    ("1,073", "área da seção da longarina de 2018, m²", "1.073", "relatório da equipe de 2018, p. 11"),
    ("44", "comprimento da longarina de 2018, m", "8 + 28 + 8", "balanços de 8 m e vão central de 28 m"),
    ("203", "taxa de 2018 lendo um estribo por posição, kg/m³", "(7985 + 3235 / 2) / (1.073 * 44)", "conta nossa"),
    ("238", "taxa da longarina da equipe de 2018, sem folga, com traspasses, kg/m³ (conta nossa)", "11220 / (1.073 * 44)", "folhas 01 e 02 do detalhamento da longarina da equipe de 2018 (drive-civil-pontes/Projetos antigos/2018); 7.985 kg de Ø 40 + 3.235 kg de estribos; seção de 1,073 m² × 44 m"),
    ("43", "calço mais alto, cm (arredondado)", "43.3", "calços de 15,0 a 43,3 cm, E1 p. 6"),
    ("135", "gancho do N11, graus", "135", "folha 1/2, nota dos ganchos: N11 a 135°"),
    ("3,5", "espaçamento máximo entre vigas pré-moldadas com mesas largas, m (Leonhardt, apud El Debs e Takeya, Fig. 4.11, p. 79)", "3.5", "apostila El Debs e Takeya, p. 79"),
    ("16", "espessura mínima de alma de viga pré-moldada, cm (Leonhardt, apud El Debs e Takeya, Fig. 4.11, p. 79)", "16", "apostila, p. 79"),
    ("20 m", "vão máximo de laje maciça em tramo único (Leonhardt, apud El Debs e Takeya, p. 72)", "20", "apostila, p. 72"),
    ("2,30", "altura máxima pela esbeltez 10 para 23 m, m", "23 / 10", "Aula 1, slide 81"),
    ("2.000", "peso de vigas pré-moldadas de 53 m montadas por treliça, kN (Leonhardt, apud El Debs e Takeya, Anexo 8, p. 6)", "2000", "apostila, Anexo 8"),
    ("63,4", "espessura média em cm: concreto de um tramo ÷ área do tabuleiro", "220.95 / 348.45 * 100", "220,95 m³ e 348,45 m² (E4, Tabela 16)"),
    ("1,62", "aℓ junto de P1, m", "161.61 / 100", "161,61 cm (E4 9.2, p. 70)"),
    ("34", "giro da dobra do N8 (180° menos o ângulo interno), graus", "180 - math.degrees(math.acos(-49.5 / 59.5))", "ramo inclinado 33 × 49,5 cm (59,5), ponta vertical (E4 9.4)"),
    ("2.302.752", "48 longarinas a R$ 47.974", "48 * 47974", "custo direto de uma longarina × 48"),
    ("725.168", "laje e transversinas, dois tabuleiros", "2 * 362584", "estudo paramétrico, um tabuleiro × 2"),
    ("442.278", "montagem, dois tabuleiros", "2 * 221139", "estudo paramétrico, um tabuleiro × 2"),
    ("392.236", "infraestrutura só com concreto, dois tabuleiros", "2 * 196118", "estudo paramétrico, um tabuleiro × 2"),
    ("1.272.038", "infraestrutura com fôrma e aço, dois tabuleiros", "2 * 636019", "estudo paramétrico, um tabuleiro × 2"),
    ("3.862.434", "ponte, custo direto, mínimo", "2 * (24 * 47974 + 362584 + 221139 + 196118)", "longarinas calculadas + estimados"),
    ("4.742.236", "ponte, custo direto, máximo", "2 * (24 * 47974 + 362584 + 221139 + 636019)", "longarinas calculadas + estimados"),
    ("5.022.709", "ponte com BDI de 30,04%, mínimo", "3862434 * 1.3004", "BDI DNIT"),
    ("6.166.804", "ponte com BDI de 30,04%, máximo", "4742236 * 1.3004", "BDI DNIT"),
    ("4.672.386", "ponte com BDI de 20,97%, mínimo", "3862434 * 1.2097", "BDI TCU"),
    ("5.736.683", "ponte com BDI de 20,97%, máximo", "4742236 * 1.2097", "BDI TCU"),
    ("1.802", "ponte com BDI, mínimo, por m² de tabuleiro", "5022709 / (2 * 92 * 15.15)", "2 × 92 × 15,15 m²"),
    ("2.212", "ponte com BDI, máximo, por m² de tabuleiro", "6166804 / (2 * 92 * 15.15)", "2 × 92 × 15,15 m²"),
    ("7.999,44", "salário mínimo necessário DIEESE, maio de 2026, R$/mês", "7999.44", "DIEESE e Conab, análise mensal da cesta básica, maio de 2026 (gov.br/conab)"),
    ("95.993", "o mesmo por ano", "7999.44 * 12", "× 12"),
    ("2.399.832", "capital para viver de renda com retirada real de 4% ao ano", "7999.44 * 12 / 0.04", "÷ 0,04"),
    ("2.667", "poupança mensal para juntar 2.399.832 em 35 anos a 4% real", "2399832 * (1.04 ** (1 / 12) - 1) / ((1.04 ** (1 / 12)) ** 420 - 1)", "série uniforme mensal, 420 meses"),
    ("1.621", "salário mínimo de 2026, R$", "1621", "decreto do salário mínimo de 2026 (dado do pedido)"),
    ("0,71%", "taxa geométrica da armadura de flexão na seção composta", "88.36 / 12408 * 100", "88,36 cm² (p. 62) ÷ 12.408 cm² (p. 59)"),
    ("1.343,2", "barras Ø 25 de flexão, kg", "882.337 + 153.349 + 137.937 + 103.260 + 66.272", "linhas de Ø 25 da Tabela 16 (p. 83)"),
    ("794,4", "estribos N7 e N8 nas 167 posições regulares, kg", "167 * 7.71 * 0.617", "167 posições × 7,71 m (p. 74) × 0,617 kg/m (Tabela 16, p. 83); o memorial dá 794 kg (p. 86)"),
    ("282,6", "armadura de pele, kg", "282.586", "Tabela 16 (p. 83)"),
    ("144,5", "armadura superior 4 Ø 16, kg", "144.545", "Tabela 16 (p. 83)"),
    ("316,3", "peças de detalhamento, kg", "134.313 + 28.259 + 56.517 + (880.058 - 167 * 7.71 * 0.617) + 11.547", "estribos da mesa, porta-estribos, mísula, as 18 posições a mais nas emendas e montagem (Tabela 16, p. 83); o memorial arredonda para 316 kg (p. 86)"),
    ("47%", "barras de flexão, fração do aço sem folga", "1343.155 / 2880.98 * 100", "Tabela 16 (p. 83)"),
    ("10%", "armadura de pele, fração do aço sem folga", "282.586 / 2880.98 * 100", "Tabela 16 (p. 83)"),
    ("5%", "armadura superior, fração do aço sem folga", "144.545 / 2880.98 * 100", "Tabela 16 (p. 83)"),
    ("8%", "aço a mais da revisão 3 sobre a revisão 2", "(2880.98 / 2662.55 - 1) * 100", "O-QUE-MUDOU-REV3.md: +218,5 kg, +8,2%"),
    ("8,2%", "o mesmo, com uma casa", "(2880.98 / 2662.55 - 1) * 100", "O-QUE-MUDOU-REV3.md: +8,2%"),
    ("1%", "folga da fadiga dos estribos; também o custo da simetria na fala (menos de 1%)", "(1 - 84.2 / 85) * 100", "84,2 e 85 MPa (p. 65); 0,8% (p. 82)"),
    ("2,20", "altura da seção composta, m", "220 / 100", "h = 220 cm (p. 58)"),
    ("23,00 ÷ 1,95", "esbeltez da viga", "23.00 / 1.95", "vão e altura da viga (p. 4 e 8); resultado 11,8"),
    ("1.401", "Vd em P2 arredondado para a fala, kN", "1401.2", "p. 57"),
    ("3.313", "aço com folga arredondado para a fala, kg", "3313.13", "p. 83"),
    ("189", "taxa com folga arredondada para a fala, kg/m³", "3313.13 / 17.4955", "189,4 kg/m³ (p. 83)"),
    ("57", "consumo por m² arredondado para a fala, kg/m²", "6 * 3313.13 / 348.45", "57,0 kg/m² (p. 83)"),
    ("84", "Δσsw em x = 19,55 m arredondado para a fala, MPa", "84.2", "p. 65"),
    ("22", "aço a mais do arranjo simétrico, arredondado para a fala, kg", "2662.55 - 2640.58", "2.662,55 kg (p. 79) menos os 2.640,58 kg da revisão 1; o memorial dá 22,0 kg (p. 82)"),
    ("39%", "fadiga das barras, maior valor do vão", "67.4 / 175 * 100", "razão 0,39 da Tabela 19 (p. 83)"),
    ("49%", "fissuração, maior valor do vão", "0.146 / 0.3 * 100", "razão 0,49 da Tabela 19 (p. 83)"),
    ("3,05", "comprimento de cada trecho sem espelho, m", "7.65 - 4.60", "x = 4,60 a 7,65 m (p. 76)"),
    ("6,10", "soma dos dois trechos sem espelho, m", "(7.65 - 4.60) + (18.40 - 15.35)", "p. 76; mesmo valor no O-QUE-MUDOU.md da revisão 2"),
    # fórmulas e folgas do slide das verificações
    ("8%", "folga da flexão no ELU", "(1 - 0.92) * 100", "razão 0,92 da Tabela 19 (p. 83)"),
    ("48%", "folga da biela comprimida", "(1 - 0.52) * 100", "razão 0,52 da Tabela 19 (p. 83)"),
    ("26%", "folga dos estribos no ELU em P2 (também a parcela do concreto no custo)", "(1 - 11.69 / 15.70) * 100", "11,69 e 15,70 cm²/m (p. 62)"),
    ("925,8", "ΔM da combinação frequente em x = 18,00 m, kN·m", "2922.3 - 1996.5", "p. 57"),
    ("198,68", "braço de alavanca simplificado z = d − hf/2, cm", "211.18 - 25 / 2", "d = 211,18 cm (p. 61); laje de 25 cm"),
    ("67,8", "Δσs pelo cálculo simplificado da Aula 8 (maior da varredura, x = 18,00 m), MPa", "925.8 * 100 / (198.68 * 68.73) * 10", "scripts/fadiga_dois_caminhos.py, com o motor da Entrega 4; Aula 8, slides 20 a 22"),
    ("61%", "folga da fadiga das barras para 175 MPa, nos dois caminhos", "(1 - 67.8 / 175) * 100", "67,8 e 67,4 MPa"),
    ("29%", "folga da fadiga das barras para 95 MPa, nos dois caminhos", "(1 - 67.8 / 95) * 100", "67,8 e 67,4 MPa; 95 MPa (p. 63)"),
    ("68%", "folga da fadiga do concreto", "(1 - 0.32) * 100", "razão 0,32 da Tabela 19 (p. 83)"),
    ("51%", "folga da abertura de fissuras", "(1 - 0.49) * 100", "razão 0,49 da Tabela 19 (p. 83)"),
    ("6%", "folga da ancoragem no apoio", "(1 - 0.94) * 100", "razão 0,94 da Tabela 19 (p. 83)"),
    ("13 verificações", "linhas da tabela completa das verificações (slide de apoio)", "13", "contagem das linhas"),
    # custo (slide 10): quantidades do memorial × preços do PRECOS.md
    ("1,15", "fator da folga de 15%", "1 + 0.15", "p. 79"),
    ("1.544,6", "aço Ø 25 com 15%, kg", "1343.155 * 1.15", "Tabela 16 (p. 83); mesmo valor no resumo da folha 1/2"),
    ("166,2", "aço Ø 16 com 15%, kg", "144.545 * 1.15", "Tabela 16 (p. 83)"),
    ("1.434,5", "aço Ø 10 com 15%, kg", "(880.058 + 282.586 + 28.259 + 56.517) * 1.15", "Tabela 16 (p. 83); Tabela 18 (p. 85): 1.434,53"),
    ("167,7", "aço Ø 8 com 15%, kg", "(134.313 + 11.547) * 1.15", "Tabela 16 (p. 83); Tabela 18 (p. 85): 167,74"),
    ("5,105", "perímetro de fôrma da seção I (laterais e fundo), m", "(2 * (25 + (30**2 + 20**2) ** 0.5 + 103 + (21**2 + 40**2) ** 0.5 + 16) + 60) / 100", "Tabela 18 e o texto antes dela (p. 85); geometria da seção no motor"),
    ("118,73", "área de fôrma de uma longarina, com os dois topos, m²", "5.105 * 22.96 + 2 * 0.762", "texto antes da Tabela 18 (p. 85)"),
    ("13.454", "armação Ø 25, R$", "1343.155 * 1.15 * 8.71", "SINAPI 92766"),
    ("1.317", "armação Ø 16, R$", "1316.54", "Tabela 18 (p. 85): 1.316,54; SINAPI 92764"),
    ("14.489", "armação Ø 10, R$", "1247.42 * 1.15 * 10.10", "SINAPI 92762; Tabela 18 (p. 85): 14.488,75"),
    ("1.952", "armação Ø 8, R$", "145.86 * 1.15 * 11.64", "SINAPI 92761; Tabela 18 (p. 85): 1.952,49"),
    ("11.640", "concreto C40 com lançamento, R$", "17.4955 * 665.30", "SINAPI 34479 + 103673"),
    ("5.123", "fôrma, R$", "118.73 * 43.15", "Tabela 18 (p. 85): 5.123,20; SICRO 3106427"),
    ("47.974", "custo direto de uma longarina, R$", "CUSTO_VIGA", "Tabela 18 (p. 85): 47.974,47"),
    ("48 mil", "custo de uma longarina arredondado para a fala, mil R$", "CUSTO_VIGA / 1000", "soma das seis linhas"),
    ("65%", "aço no custo da longarina", "(1343.155 * 8.71 + 144.545 * 7.92 + 1247.42 * 10.10 + 145.86 * 11.64) * 1.15 / CUSTO_VIGA * 100", "linhas de armação; o memorial dá 65% (p. 85)"),
    ("11%", "fôrma no custo da longarina", "118.73 * 43.15 / CUSTO_VIGA * 100", "linha de fôrma"),
    ("826", "custo das longarinas por m² de tabuleiro, R$/m²", "6 * CUSTO_VIGA / 348.45", "depois da Tabela 18 (p. 85): 826,08"),
    ("12.515", "custo das longarinas por metro de ponte, em um tabuleiro, R$/m", "6 * CUSTO_VIGA / 23.00", "6 longarinas ÷ 23,00 m"),
    ("220", "custo do arranjo simétrico por longarina, R$", "22.0 * 1.15 * 8.71", "22,0 kg (p. 82) × 1,15 × SINAPI 92766"),
    # custo com BDI e abertura (slide 10) e degraus do aço no limite (slide 11)
    ("84%", "material no custo direto da longarina", "MATERIAL / CUSTO_VIGA * 100", "PRECOS.md: material por unidade de cada composição × quantidades da Tabela 18 da revisão 3"),
    ("16%", "mão de obra no custo direto da longarina", "MAO_DE_OBRA / CUSTO_VIGA * 100", "PRECOS.md: mão de obra por unidade × quantidades da Tabela 18 da revisão 3"),
    ("58.035", "preço de uma longarina com o BDI médio, R$", "47974.47 * 1.2097", "BDI de 20,97% (TCU, Acórdão 2622/2013); memorial: 58.034,72 (p. 85)"),
    ("58 mil", "o mesmo, arredondado para a fala, mil R$", "47974.47 * 1.2097 / 1000", ""),
    ("1,2097", "fator do BDI médio", "1 + 20.97 / 100", ""),
    ("45.219", "custo direto sem a 18ª barra, R$", "45218.91", "limite_degraus.csv, degrau b"),
    ("45.057", "idem, com 45 cm de ancoragem, R$", "45056.82", "degrau c"),
    ("44.967", "idem, com estribos mais ajustados, R$", "44967.34", "degrau d"),
    ("43.995", "idem, com CIA de 1,0, R$", "43994.54", "degrau e"),
    ("40.609", "teto teórico, R$", "40609.19", "degrau f"),
    ("62.386", "preço de uma longarina com o BDI do DNIT, R$", "47974.47 * 1.3004", "memorial: 62.386,00 (p. 85)"),
    ("62 mil", "o mesmo, arredondado para a fala, mil R$", "47974.47 * 1.3004 / 1000", ""),
    ("1.074", "longarinas por m² de tabuleiro com o BDI do DNIT, R$/m²", "826.08 * 1.3004", "memorial: 1.074,23 (p. 85)"),
    ("1,3004", "fator do BDI do DNIT", "1 + 30.04 / 100", ""),
    ("58.803", "degrau b com BDI de 30,04%, R$", "45218.91 * 1.3004", "limite_degraus.csv: 58802,67"),
    ("58.592", "degrau c com BDI, R$", "45056.82 * 1.3004", "58591,89"),
    ("58.476", "degrau d com BDI, R$", "44967.34 * 1.3004", "58475,53"),
    ("57.210", "degrau e com BDI, R$", "43994.54 * 1.3004", "57210,50"),
    ("52.808", "teto teórico com BDI, R$", "40609.19 * 1.3004", "52808,19"),
    ("4,9", "ponte com BDI de 30,04%, mínimo, milhões de R$", "2 * 1870376 * 1.3004 / 1e6", ""),
    ("6,0", "ponte com BDI de 30,04%, máximo, milhões de R$", "2 * 2310277 * 1.3004 / 1e6", ""),
    ("45 cm", "ancoragem disponível no degrau c e no item 11.1 do memorial", "45", "memorial, p. 82"),
    ("1%", "ganho dos degraus executáveis sem mexer no CIA (fala)", "(1 - 44967.34 / 45438.93) * 100", "1,0% no resumo_numeros.md"),
    # custo da ponte (slide de apoio)
    ("1,09", "longarinas de um tabuleiro, milhão de R$", "1090534 / 1e6", "resumo_numeros.md"),
    ("3,7", "dois tabuleiros, custo direto mínimo, milhões de R$", "2 * 1870376 / 1e6", ""),
    ("4,6", "dois tabuleiros, custo direto máximo, milhões de R$", "2 * 2310277 / 1e6", ""),
    ("4,5", "ponte com BDI, mínimo, milhões de R$", "2 * 1870376 * 1.2097 / 1e6", ""),
    ("5,6", "ponte com BDI, máximo, milhões de R$", "2 * 2310277 * 1.2097 / 1e6", ""),
    ("24 longarinas", "longarinas de um tabuleiro", "4 * 6", "4 tramos × 6"),
    ("48 longarinas", "longarinas da ponte, dois tabuleiros", "2 * 4 * 6", "2 tabuleiros × 4 tramos × 6"),
    ("20 utilizações", "reaproveitamento da fôrma metálica no custo", "20", "PRECOS.md: SICRO 3106427, 20 utilizações"),
    ("1,50", "altura da viga na alternativa de talão maior, m", "1.50", "ESTUDO.md, alternativas mais baratas"),
    ("1.658", "custo da ponte por m² no ponto adotado, arredondado, R$/m²", "1657.5", "ESTUDO.md: 1.657,5; é o valor desenhado na superfície e no mapa"),
    ("12,5", "estribo Ø 12,5 da alternativa", "12.5", "ESTUDO.md"),
    # complemento do neoprene (slide de apoio): método das Aulas 12 e 13, com hipóteses da aula
    ("984,8", "reação máxima da L1 em P2, kN", "507.1 + 477.7", "p. 57"),
    ("985", "o mesmo, arredondado para a fala", "507.1 + 477.7", "p. 57"),
    ("10,94", "compressão média no aparelho de 30 × 30 cm, MPa", "984.8 / 900 * 10", "aparelho de 30 × 30 cm (p. 71)"),
    ("10,9", "o mesmo, arredondado para a fala", "984.8 / 900 * 10", ""),
    ("11 MPa", "tensão admissível do neoprene", "11", "hipótese: exercício da Aula 13"),
    ("13 MPa", "tensão admissível do neoprene em outro slide da aula", "13", "hipótese: Aula 12, tipologia dos apoios"),
    ("0,5%", "folga da compressão para 11 MPa", "(1 - 10.94 / 11) * 100", ""),
    ("16%", "folga da compressão para 13 MPa", "(1 - 10.94 / 13) * 100", ""),
    ("15 °C", "variação de temperatura", "15", "hipótese: Aula 12"),
    ("0,62", "deslocamento lento em E1 (temperatura e retração), cm", "(15e-5 + 15e-5) * NEO['xce'] * 100", "hipóteses da Aula 12 e do exercício da Aula 13; centro elástico a 20,7 m de E1 (Atividade 3)"),
    ("20,7", "centro elástico do trecho E1-P2, a partir de E1, m", "NEO['xce']", "Σk·x / Σk"),
    ("1,24", "altura mínima de elastômero, cm", "2 * 0.62", "h ≥ 2·aH1 (Aula 12)"),
    ("3,6", "altura de elastômero admitida, cm", "3 * 1.2", "hipótese: 3 camadas de 12 mm dentro dos 5 cm do aparelho da folha"),
    ("66%", "folga da altura de elastômero", "(1 - 1.24 / 3.6) * 100", ""),
    ("450", "peso do veículo-tipo, kN", "450", "TB-450"),
    ("0,05", "fração da carga distribuída na frenagem", "0.05", "Aula 12"),
    ("14,35", "largura da pista, m", "15.15 - 2 * 0.40", "p. 3"),
    ("165,0", "frenagem no trecho de 46 m, kN", "max(0.3 * 450, 0.05 * 5 * 14.35 * 46)", "Aula 12; q = 5 kN/m²"),
    ("30.600", "módulo de elasticidade dos pilares, MPa", "30600", "hipótese: exercício da Aula 13"),
    ("8,9", "frenagem por aparelho em E1, kN", "NEO['fren_E1']", "distribuição pelas rigidezes (Aula 13)"),
    ("15,5", "temperatura e retração por aparelho em E1, kN", "NEO['temp']['E1'] / 6", "kn = G·A/h = 25,0 kN/cm"),
    ("24,4", "força horizontal por aparelho em E1, kN", "(NEO['temp']['E1'] + NEO['fren']['E1']) / 6", "soma"),
    ("0,27", "distorção total em E1", "(NEO['temp']['E1'] + NEO['fren']['E1']) / 6 / NEO['kn'] / 3.6", "limite 0,5"),
    ("46%", "folga da distorção", "(1 - (NEO['temp']['E1'] + NEO['fren']['E1']) / 6 / NEO['kn'] / 3.6 / 0.5) * 100", ""),
    ("53,2", "frenagem no apoio E1 (6 aparelhos), kN", "NEO['fren']['E1']", "distribuição pelas rigidezes (Aula 13, Atividade 3)"),
    ("75,1", "frenagem no apoio P1, kN", "NEO['fren']['P1']", "idem"),
    ("36,6", "frenagem no apoio P2, lado de E1, kN", "NEO['fren']['P2']", "idem"),
    ("93,1", "temperatura e retração em E1, kN", "NEO['temp']['E1']", "k·ε·|x − xce|"),
    ("14,7", "temperatura e retração em P1, kN", "NEO['temp']['P1']", "idem"),
    ("46.500", "soma das rigidezes do trecho E1-P2, kN/m (arredondada)", "sum(NEO['k'].values()) * 100", "15.000 + 21.200 + 10.300"),
    ("15.000", "rigidez de E1, kN/m", "NEO['k']['E1'] * 100", "6 × G·A/h"),
    ("21.200", "rigidez de P1, kN/m", "NEO['k']['P1'] * 100", "12 aparelhos em série com 3 pilares 3EI/L³"),
    ("10.300", "rigidez de P2 no trecho, kN/m", "NEO['k']['P2'] * 100", "6 aparelhos em série com metade dos 3 pilares"),
    ("32%", "parcela de E1", "NEO['k']['E1'] / sum(NEO['k'].values()) * 100", ""),
    ("46%", "parcela de P1", "NEO['k']['P1'] / sum(NEO['k'].values()) * 100", ""),
    ("22%", "parcela de P2", "NEO['k']['P2'] / sum(NEO['k'].values()) * 100", ""),
    ("78,4", "temperatura e retração em P2, kN", "NEO['temp']['P2']", "aparelhos em série com os pilares"),
    ("53", "frenagem em E1, kN (arredondado)", "NEO['fren']['E1']", "Atividade 3"),
    ("75", "frenagem em P1, kN (arredondado)", "NEO['fren']['P1']", "Atividade 3"),
    ("37", "frenagem em P2, kN (arredondado)", "NEO['fren']['P2']", "Atividade 3"),
    ("93", "temperatura em E1, kN (arredondado)", "NEO['temp']['E1']", "Atividade 3"),
    ("15 kN", "temperatura em P1, kN (arredondado)", "NEO['temp']['P1']", "Atividade 3"),
    ("78", "temperatura em P2, kN (arredondado)", "NEO['temp']['P2']", "Atividade 3"),
    ("90", "força longitudinal em P1, kN (arredondado)", "NEO['fren']['P1'] + NEO['temp']['P1']", "Atividade 3"),
    ("146,3", "força horizontal longitudinal em E1, kN", "NEO['fren']['E1'] + NEO['temp']['E1']", "soma"),
    ("89,8", "força horizontal longitudinal em P1, kN", "NEO['fren']['P1'] + NEO['temp']['P1']", "soma"),
    ("115,0", "força horizontal longitudinal em P2, kN", "NEO['fren']['P2'] + NEO['temp']['P2']", "soma"),
    ("4,5", "vento transversal, kN/m", "1.5 * 3.0", "1,5 kN/m² (NBR 7187, como na Atividade 3) em 3,0 m: viga 1,95 + laje 0,25 + barreira, estimativa"),
    ("103,5 kN", "vento por apoio interno, kN", "4.5 * 23", "dois meios-vãos de 11,5 m"),
    # contas só do PERGUNTAS.md, marcadas lá como "conta nossa"
    ("41,2", "ancoragem reta necessária com 8 barras no apoio, cm", "68.84 * 23.53 / (8 * 4.909)", "ℓb e As,calc (p. 70 e 71); 4,909 cm² por barra (p. 78)"),
    ("3.037,4", "aço de uma longarina com os traspasses e sem a folga, kg", "2880.98 + 156.4", "p. 83; lista de corte da folha 1/2 e O-QUE-MUDOU-REV3.md"),
    ("19,05", "peso próprio da longarina, kN/m", "0.762 * 25", "0,762 m² × 25 kN/m³; E2 Tabela 1 (p. 22): 114,30 ÷ 6"),
    ("8,29", "barreiras, capa asfáltica e recapeamento por longarina, kN/m", "(10.72 + 10.33 + 28.70) / 6", "E2 Tabela 1 (p. 22)"),
    ("15,78", "parcela da laje por longarina, kN/m", "94.69 / 6", "94,69 kN/m (p. 22) ÷ 6"),
    ("34,83", "carga na viga sozinha durante a concretagem, kN/m", "0.762 * 25 + 94.69 / 6", "soma das duas anteriores"),
    ("3.100", "Md da viga sozinha na concretagem, kN·m", "1.35 * 34.83 * 23 ** 2 / 8", "γg = 1,35; ordem de grandeza"),
    ("6.800", "momento resistente da viga isolada, kN·m", "88.36 * 43.478 * (195 - 10.25 - 88.36 * 43.478 / (0.85 * 2.8571 * 100) / 2) / 100", "18 Ø 25, mesa de 100 cm, C40; ordem de grandeza"),
    ("0,5", "razão da verificação da viga sozinha", "3109 / 6794", "ordem de grandeza"),
    ("4,3", "Md da pré-laje no vão de 1,83 m, kN·m/m", "1.4 * 7.25 * 1.83 ** 2 / 8", "q = 7,25 kN/m² (p. 75)"),
    ("2,6", "armadura da pré-laje, cm²/m", "425 / (43.478 * 0.94 * 4)", "altura útil de 4 cm; ordem de grandeza"),
    ("34", "momento de engaste da laje sobre a L1, kN·m/m", "102.3 / 3", "Mxe,d = −102,3 kN·m/m sobre L2 (p. 51) e MA = MB/3 (p. 49)"),
    ("4 cm²/m", "armadura superior da laje sobre a L1", "3410 / (43.478 * 0.9 * 21)", "ordem de grandeza"),
    ("198", "0,9h da seção composta, cm", "0.9 * 220", "h = 220 cm (p. 58); recomendação prática da Aula 9, slide 6"),
    ("6%", "aumento da armadura de fadiga com d = 0,9h", "(209.75 / 198 - 1) * 100", "d = 209,750 cm (p. 60)"),
    ("15,8", "estribo de fadiga em P2 com d = 0,9h, cm²/m", "14.89 * 209.75 / 198", "14,89 cm²/m (p. 65)"),
    ("13,2", "estribo de fadiga em x = 19,55 m com d = 0,9h, cm²/m", "12.44 * 209.75 / 198", "12,44 cm²/m (p. 65)"),
    ("14 posições", "estribos a menos por viga sem o CIA", "2 * (35 - 28)", "35 posições a c/10 em 3,43 m (folha A1) contra 28 a c/12,5"),
    ("67 kg", "aço economizado sem o CIA", "14 * 7.71 * 0.617", "7,71 m por posição e 0,617 kg/m (p. 74 e 83)"),
    ("2%", "aço economizado sem o CIA, fração", "66.6 / 2880.98 * 100", "p. 83"),
]

# custo de uma longarina, usado nas contas de DERIVADOS
CUSTO_VIGA = ((1343.155 * 8.71 + 144.545 * 7.92 + 1247.42 * 10.10 + 145.86 * 11.64) * 1.15
              + 17.4955 * 665.30 + 118.73 * 43.15)
# abertura em material e mão de obra: valores por unidade de cada composição (PRECOS.md) × quantidades da revisão 3
MATERIAL = (1343.155 * 1.15 * 8.17 + 144.545 * 1.15 * 7.01 + 1247.42 * 1.15 * 8.07 + 145.86 * 1.15 * 8.58
            + 17.4955 * 605.30 + 118.73 * 23.93)
MAO_DE_OBRA = (1343.155 * 1.15 * 0.54 + 144.545 * 1.15 * 0.91 + 1247.42 * 1.15 * 2.03 + 145.86 * 1.15 * 3.06
               + 17.4955 * 59.80 + 118.73 * 18.54)


def _neoprene():
    """Rigidezes do complemento do neoprene (Aula 13): aparelho, pilar e conjunto em série; frenagem por aparelho em E1."""
    import math
    kn = 0.1 * 900 / 3.6                          # kN/cm
    inercia = math.pi * 100 ** 4 / 64
    kp1 = 3 * 3 * 3060 * inercia / 573 ** 3       # três pilares do eixo P1
    kp2 = 3 * 3 * 3060 * inercia / 589 ** 3
    k_e1 = 6 * kn
    k_p1 = 1 / (1 / (12 * kn) + 1 / kp1)
    k_p2 = 1 / (1 / (6 * kn) + 1 / (kp2 / 2))
    d = 165.0 / (k_e1 + k_p1 + k_p2)              # cm
    k = {'E1': k_e1, 'P1': k_p1, 'P2': k_p2}
    xs = {'E1': 0.0, 'P1': 23.0, 'P2': 46.0}
    xce = sum(k[a] * xs[a] for a in k) / sum(k.values())
    temp = {a: k[a] * 3e-4 * abs(xs[a] - xce) * 100 for a in k}
    return dict(kn=kn, d=d, fren_E1=k_e1 * d / 6, kP2=k_p2, k=k, xce=xce, temp=temp, fren={'E1': k_e1 * d, 'P1': k_p1 * d, 'P2': k_p2 * d})


NEO = _neoprene()

# Preços unitários (valor, código): conferidos na linha do código em ../custos/PRECOS.md, coluna sem desoneração
PRECOS = [
    ("8,71", "SINAPI 92766"), ("7,92", "SINAPI 92764"), ("10,10", "SINAPI 92762"), ("11,64", "SINAPI 92761"),
    ("605,30", "SINAPI insumo 34479"), ("60,00", "SINAPI 103673"), ("665,30", "665,30"), ("43,15", "SICRO 3106427"),
    # BDI do Acórdão 2622/2013 do TCU, construção de rodovias e ferrovias: 1º quartil, médio e 3º quartil
    ("19,60", "rodovias e ferrovias"), ("20,97", "rodovias e ferrovias"), ("24,23", "rodovias e ferrovias"),
    # BDI de referência do DNIT (SICRO) para construção de obras de arte especiais, médio porte
    ("30,04", "Obras de Arte Especiais, médio porte"),
    # abertura do custo direto de uma longarina
    ("84,1", "Custo direto de uma longarina"), ("15,7", "Custo direto de uma longarina"),
]

# Valores do estudo paramétrico (slide de apoio): conferidos no texto de ../estudo-parametrico/ESTUDO.md
ESTUDO = ["8,1%", "18,40", "1.657,5",
          # custo total no ponto adotado (resumo_numeros.md, item 1)
          "46.711", "39.143", "1,7%", "117.403", "10.140", "174.508", "199.927", "13,8%", "49.542", "363.817", "15,33",
          "1.090.534", "362.584", "221.139", "196.118", "636.019", "1.870.376", "2.310.277",
          # aço no limite (resumo_numeros.md, item 10)
          "173,6", "172,5", "172,0", "166,3", "146,0", "0,5%", "0,8%", "1,0%", "3,2%", "10,6%"]

# Valores da revisão 1, citados de propósito só no BRIEFING.md ("o que mudou"). Conferidos no O-QUE-MUDOU.md da revisão 2.
REV1 = [
    ("6 + 6 + 5", "camadas da revisão 1"),
    ("11", "barras no apoio na revisão 1"),
    ("173,6", "taxa de aço da revisão 1, kg/m³"),
    ("52,3", "consumo por m² de tabuleiro da revisão 1, kg/m²"),
    ("40%", "barras emendadas na mesma seção na revisão 1"),
]

# Valores da revisão 2 que ficam no deck com rótulo ("revisão 2", "rev2", "estudo"): o estudo paramétrico e a cascata do aço
# foram feitos com o detalhamento da revisão 2. Conferidos no O-QUE-MUDOU-REV3.md (valor procurado, valor como aparece).
REV2 = [
    ("45.438,93", "45.439"), ("59.089", "59.089"), ("2.662,5", "2.662,55"), ("175,0", "175,0"), ("52,7", "52,7"),
]

# Notas das entregas, citadas no BRIEFING.md e no PERGUNTAS.md: conferidas em _revisao-final/REVISAO-FINAL.md
NOTAS = ["9,85/10", "100", "80/100"]

# trechos que são referência, e não número de projeto
REFERENCIAS = [
    r"\[[^\]\n]*acumulado[^\]\n]*\]",
    r"\*\*Quem fala:[^\n]*",
    r"\b\d{1,2}:\d\d\b",
    r"\b\d{1,2} ?h\b",
    r"\bemenda E\d",
    r"\b(?:SINAPI|SICRO)(?: insumo)? \d+(?: (?:e|\+) \d+)?",
    r"(?<![\d/])\d{2}/\d{4}\b",
    r"\bAulas? \d+(?: e \d+)?",
    r"\bestádio 2\b",
    r"Apoio · \d+ · ",
    r"Acórdão \d+/\d{4}",
    r"\bslides \d+ a \d+",
    r"\bAula \d+, slides? \d+(?: a \d+)?",
    r"\bslides? \d+(?: a \d+)?",
    r"^\| \*\*[^|]*\| \d+ a \d+ \|",
    r"^\d+\. ",
    r"^- \*\*\d+\. ",
    r"\brevisão \d",
    r"\bAs \d perguntas",
    r"\bseção E\d",
    r"\d{2}/\d{2}/\d{4}",
    r"2026/2",
    r"\bp\. \d+(?:, \d+)*(?: (?:a|e) \d+)?",
    r"\bpacote \d+(?:, \d+)*(?: (?:a|e) \d+)?",
    r"\bpáginas? \d+(?: (?:a|e) \d+)?",
    r"\bna \d+(?=[ ,.])",
    r"\b(?:a|e) folha A1 de detalhamento, a \d+",
    r"\bE[1-4] (?:item )?\d+(?:\.\d+)*(?: e \d+\.\d+)?",
    r"\biten?s? \d+(?:\.\d+)+",
    r"\bitem \d+",
    r"\b\d+\.\d+\.\d+(?:\.\d+)*",
    r"\b(?:Tabela|Figura|Aula|Entrega|Atividade|Viaduto|Perfil|nota|slide|Slide|classe|SET) \d+",
    r"\bFig\. \d+\.\d+",
    r"\b19[5-9]\d\b",
    r"\bNBR \d+(?::\d+)?",
    r"\bnorma de \d{4}",
    r"\b(?:P[123]|E[012]|L[1-6]|C40|CA-50|TB-450|A[01]|JJ3550VV|Q[12]|q[12])\b",
    r"\(\d de \d\)",
    r"^#+ \d+\.",
    r"^\d+ · ",
    r"\b[37] minutos",
    r"\b0,9h",
    r"\b0,8x",
    r"\b0,9·d",
    r"(?<=[;,e] )\d\.\d(?=,)",
    r"\bφ = ",
    r"\bN\d+\b",
    r"\b(?:19[89]\d|20[0-3]\d)\b",
    r"\bh/L de 1/1[0-9] a 1/1[0-9]",
    r"\b[2-3] a [2-3] famílias",
    r"\b100\s+150\s+200\s+250\s+300\b",            # marcas do eixo da régua de taxas (kg/m³)
    r"\b\d+ª\b",
]


def normaliza(t):
    t = t.replace("−", "-").replace("‑", "-").replace(" ", " ").replace(" ", " ").replace(" ", " ")
    return re.sub(r"\s+", " ", t)


def normaliza_linhas(t):
    return [normaliza(ln) for ln in t.splitlines()]


def tokens(t):
    return [x.rstrip(".") for x in re.findall(r"\d[\d.]*(?:,\d+)?", t)]


def acha(valor, texto):
    return re.search(r"(?<![\d.,])" + re.escape(valor) + r"(?!\d)", texto) is not None


def texto_dos_slides():
    partes = re.split(r"^---[ \t]*$", (RAIZ / "slides.md").read_text(encoding="utf8"), flags=re.M)[1:]
    saida = []
    for i in range(0, len(partes) - 1, 2):
        fm, corpo = partes[i], partes[i + 1]
        for linha in fm.splitlines():
            m = re.match(r"^(titulo|title|olho|mostrar):\s*(.*)$", linha)
            if m and not (i == 0 and m.group(1) == "title"):
                saida.append(m.group(2).strip().strip('"'))
        corpo = corpo.replace("<!--", "\n").replace("-->", "\n")
        corpo = re.sub(r'<K f="([^"]*)" ?/>', lambda m: " " + latex_para_texto(m.group(1)) + " ", corpo)
        saida.append(re.sub(r"<[^>]+>", " ", corpo))
    return "\n".join(saida)


def latex_para_texto(f):
    """Fórmula do componente K em texto simples, só para a varredura dos números."""
    f = f.replace("{,}", ",")
    f = re.sub(r"_\{[^}]*\}|_[A-Za-z0-9]", " ", f)      # índices (0t, b,nec) não são números de projeto
    f = re.sub(r"\\text\{([^}]*)\}", r"\1", f)
    f = re.sub(r"\\[A-Za-z]+|\\[,; ]|[{}^]", " ", f)
    return f


def confere_barras(erros):
    """Largura das barrinhas dos slides contra o número escrito ao lado (o resto do script ignora as tags)."""
    bruto = (RAIZ / "slides.md").read_text(encoding="utf8")
    n = 0
    for m in re.finditer(r'<td class="d">(\d,\d\d)</td><td><div class="barra"><i style="width:([\d.]+)%">', bruto):
        n += 1
        if abs(float(m.group(1).replace(",", ".")) * 100 - float(m.group(2))) > 0.51:
            erros.append(f"barra da tabela de verificacoes: razao {m.group(1)} com largura {m.group(2)}%")
    for m in re.finditer(r'<td class="d">(\d+)%</td><td><div class="barra"><i style="width:(\d+)%">', bruto):
        n += 1
        if int(m.group(1)) + int(m.group(2)) != 100:
            erros.append(f"barra da tabela de formulas: folga {m.group(1)}% com largura {m.group(2)}%")
    for bloco in re.findall(r'<div class="comp">(.*?)</div>\s*</div>', bruto, flags=re.S):
        itens = re.findall(r'width:([\d.]+)%"></i></div><div class="q">([\d.,]+)', bloco)
        maior = max(float(v.replace(".", "").replace(",", ".")) for _, v in itens)
        for larg, v in itens:
            n += 1
            if abs(float(v.replace(".", "").replace(",", ".")) / maior * 100 - float(larg)) > 0.51:
                erros.append(f"barra de composicao: {v} com largura {larg}%")
    return n


def _valor(tok):
    return float(tok.replace(".", "").replace(",", "."))


# Números que um componente desenha no próprio slide (texto dentro do SVG ou do 3D, que o slides.md não mostra).
# Conferidos nos relatórios e nos prints dos componentes; valem para a regra "número falado está no slide".
DESENHADOS = {
    "<Abertura": ["15,15", "30,40", "4,65", "8,87", "82", "0", "92", "100", "23"],
    "<Superficie": ["1.658", "23,00", "1,95"],
    "<MetodoConstrutivo": ["437", "48", "30", "5", "22", "2", "10"],
    "s-e4-estribos-soltos.png": ["10", "209", "33", "17", "90", "53", "20,4", "59,5", "146", "135", "93", "9", "8", "15", "269", "233", "17,5"],
    "s-horiz.png": ["165", "146", "90", "115", "53", "93", "75", "15", "37", "78", "20,7"],
}


def falados_fora_do_slide():
    """Número citado na fala (nota) de um slide falado tem de estar escrito no próprio slide, igual ou arredondado
    (a fala diz 7.282 e o slide traz 7.281,9; a fala diz 45 mil e o slide traz R$ 45.439)."""
    partes = re.split(r"^---[ \t]*$", (RAIZ / "slides.md").read_text(encoding="utf8"), flags=re.M)[1:]
    faltas = []
    for n, i in enumerate(range(0, len(partes) - 1, 2), 1):
        fm, corpo = partes[i], partes[i + 1]
        visivel = []
        for linha in fm.splitlines():
            m = re.match(r"^(titulo|title|olho):\s*(.*)$", linha)
            if m and not (i == 0 and m.group(1) == "title"):
                visivel.append(m.group(2))
        notas = re.findall(r"<!--(.*?)-->", corpo, flags=re.S)
        sem_nota = re.sub(r"<!--.*?-->", " ", corpo, flags=re.S)
        sem_nota = re.sub(r'<K f="([^"]*)" ?/>', lambda m: " " + latex_para_texto(m.group(1)) + " ", sem_nota)
        visivel.append(re.sub(r"<[^>]+>", " ", sem_nota))
        no_slide = []
        for mv in re.finditer(r"(\d[\d.]*(?:,\d+)?)(\s*(?:mil|milhões|milhão|mi)\b)?", " ".join(visivel)):
            base = _valor(mv.group(1).rstrip("."))
            no_slide.append(base)
            if mv.group(2):
                no_slide.append(base * (1e3 if "mil" == mv.group(2).strip() else 1e6))
        for marca, nums in DESENHADOS.items():
            if marca in corpo:
                no_slide += [_valor(x) for x in nums]
        fala = notas[-1] if notas else ""
        fala = re.sub(r"\*\*Deixa:\*\*.*", " ", fala, flags=re.S)
        fala = sem_referencias(fala)
        for m in re.finditer(r"(\d[\d.]*(?:,\d+)?)( mil\b)?", fala):
            tok = m.group(1).rstrip(".")
            v = _valor(tok) * (1000 if m.group(2) else 1)
            casas = len(tok.split(",")[1]) if "," in tok else 0
            ok = False
            for s in no_slide:
                if abs(s - v) < 1e-9 or abs(round(s, casas) - v) < 1e-9:
                    ok = True
                elif m.group(2) and abs(s - v) <= 500:
                    ok = True
                elif casas == 0 and v >= 100 and v % 10 == 0 and abs(s - v) < 5:
                    ok = True
            if not ok:
                faltas.append(f"slide {n}: a fala cita {m.group(0).strip()} e o slide não traz esse número")
    return faltas


def sem_referencias(t):
    for r in REFERENCIAS:
        t = re.sub(r, " ", t, flags=re.M)
    return t


def main():
    doc = pymupdf.open(PACOTE)
    paginas = [normaliza(p.get_text()) for p in doc]
    sha = hashlib.sha256(PACOTE.read_bytes()).hexdigest()
    quando = time.strftime("%d/%m/%Y %H:%M", time.localtime(PACOTE.stat().st_mtime))
    erros = []

    linhas_m = []
    for item in MEMORIAL:
        valor, oque, pag = item[0], item[1], item[2]
        busca = normaliza(item[3] if len(item) > 3 else valor)
        ok = acha(busca, paginas[pag - 1])
        if not ok:
            erros.append(f"nao achei '{busca}' na pagina {pag} do pacote ({oque})")
        ent = "E1" if pag <= 18 else "E2" if pag <= 34 else "E3" if pag <= 52 else "E4" if pag <= 88 else "folha"
        local = pag if pag <= 18 else pag - 18 if pag <= 34 else pag - 34 if pag <= 52 else pag - 52
        linhas_m.append(f"| {valor} | {oque} | {ent}, p. {local} | {pag} | {'confere' if ok else 'NÃO ACHADO'} |")

    linhas_d = []
    for valor, oque, conta, origem in DERIVADOS:
        res = eval(conta)
        alvo = tokens(valor)
        escrito = float(alvo[-1].replace(".", "").replace(",", ".")) if alvo else None
        if "÷" in valor:
            escrito = None
        if valor in ("3.100", "6.800"):
            ok = abs(res - escrito) / escrito < 0.02
        elif escrito is None:
            ok = True
        else:
            casas = len(alvo[-1].split(",")[1]) if "," in alvo[-1] else 0
            ok = abs(res - escrito) <= 0.5 * 10 ** (-casas) + 1e-9 or abs(res - escrito) / max(abs(escrito), 1e-9) < 0.03
        if not ok:
            erros.append(f"derivado '{valor}' nao bate: {conta} = {res:.4f}")
        linhas_d.append(f"| {valor} | {oque} | `{conta}` = {res:.4g} | {origem} | {'confere' if ok else 'NÃO BATE'} |")

    conhecidos = set()
    for item in MEMORIAL:
        conhecidos.update(tokens(item[0]))
    for item in DERIVADOS:
        conhecidos.update(tokens(item[0]))

    soltos = []
    fontes = {"slides.md (slides e notas)": texto_dos_slides(), "PERGUNTAS.md": (RAIZ / "PERGUNTAS.md").read_text(encoding="utf8")}
    import json as _json
    _exp = RAIZ / "components" / "explicacoes" / "pt.json"
    if _exp.exists():
        fontes["explicacoes/pt.json (painel Notas)"] = "\n\n".join(_json.loads(_exp.read_text(encoding="utf8")).values())
    if (RAIZ / "BRIEFING.md").exists():
        fontes["BRIEFING.md"] = (RAIZ / "BRIEFING.md").read_text(encoding="utf8")
    n_barras = confere_barras(erros)
    erros.extend(falados_fora_do_slide())
    mudou = normaliza((PACOTE.parent / "O-QUE-MUDOU.md").read_text(encoding="utf8"))
    arq_precos = RAIZ.parent / "custos" / "PRECOS.md"
    linhas_precos = normaliza_linhas(arq_precos.read_text(encoding="utf8")) if arq_precos.exists() else []
    for valor, codigo in PRECOS:
        if not any(codigo in ln and acha(valor, ln) for ln in linhas_precos):
            erros.append(f"preco {valor} nao esta na linha de {codigo} em custos/PRECOS.md")
        conhecidos.update(tokens(valor))
    pasta_estudo = RAIZ.parent / "estudo-parametrico"
    texto_estudo = " ".join(normaliza((pasta_estudo / n).read_text(encoding="utf8")) for n in ("ESTUDO.md", "resumo_numeros.md") if (pasta_estudo / n).exists())
    for valor in ESTUDO:
        if not acha(valor, texto_estudo):
            erros.append(f"valor do estudo parametrico '{valor}' nao esta em estudo-parametrico (ESTUDO.md e resumo_numeros.md)")
        conhecidos.update(tokens(valor))
    mudou3 = normaliza((PACOTE.parent / "O-QUE-MUDOU-REV3.md").read_text(encoding="utf8"))
    for busca, valor in REV2:
        if not acha(busca, mudou3):
            erros.append(f"valor da revisao 2 '{busca}' nao esta no O-QUE-MUDOU-REV3.md")
        conhecidos.update(tokens(valor))
    revisao = normaliza((RAIZ / "_revisao-final" / "REVISAO-FINAL.md").read_text(encoding="utf8"))
    for valor in NOTAS:
        if not acha(valor, revisao):
            erros.append(f"nota '{valor}' nao esta no REVISAO-FINAL.md")
        conhecidos.update(tokens(valor))
    conhecidos_rev1 = set()
    for valor, oque in REV1:
        if not acha(valor, mudou):
            erros.append(f"valor da revisao 1 '{valor}' nao esta no O-QUE-MUDOU.md ({oque})")
        conhecidos_rev1.update(tokens(valor))
    valores_conhecidos = [_valor(x) for x in conhecidos if re.fullmatch(r"\d[\d.]*(?:,\d+)?", x)]

    def arredondado(tok, depois):
        """Valor escrito arredondado de um conhecido (12,4 de 12,44; R$ 48 mil de 47.974; 3,9 milhões de 3.862.434)."""
        m = re.match(r"\s*(mil|milhões|milhão|mi)\b", depois) or re.match(r"\s*a\s+[\d.,]+\s*(mil|milhões|milhão|mi)\b", depois)
        mult = 1 if not m else (1e3 if m.group(1) == "mil" else 1e6)
        casas = len(tok.split(",")[1]) if "," in tok else 0
        v = _valor(tok) * mult
        if casas == 0 and mult == 1 and v < 100 and not depois.startswith("%"):
            return False
        tol = 0.5 * 10 ** (-casas) * mult + 1e-9
        return any(abs(k - v) <= tol for k in valores_conhecidos)

    contagem = {}
    for nome, bruto in fontes.items():
        limpo = sem_referencias(bruto)
        toks = tokens(limpo)
        contagem[nome] = len(toks)
        for m in re.finditer(r"\d[\d.]*(?:,\d+)?", limpo):
            tok = m.group(0).rstrip(".")
            if tok not in conhecidos and not (nome == "BRIEFING.md" and tok in conhecidos_rev1) and not arredondado(tok, limpo[m.end():m.end() + 30]):
                ctx = limpo[max(0, m.start() - 45): m.end() + 30].replace("\n", " ")
                soltos.append((nome, tok, ctx))
    for nome, tok, ctx in soltos:
        erros.append(f"numero sem origem em {nome}: {tok}  ...{ctx}...")

    md = [
        "# Conferência dos números contra o memorial",
        "",
        "Gerado por `scripts/confere_numeros.py`. Não editar à mão.",
        "",
        f"- Memorial conferido: `entrega-4/{REV}/ENTREGA 4 - PONTES DE CONCRETO - PACOTE.pdf` (revisão 3: arranjo simétrico, estribos abertos e forma da viga), {len(doc)} páginas, salvo em {quando}, sha256 `{sha[:16]}`.",
        "- Se o pacote for gerado de novo depois dessa data, rode o script outra vez.",
        f"- Valores procurados na página citada do pacote: {len(MEMORIAL)}. Valores derivados, com a conta refeita: {len(DERIVADOS)}.",
        "- Números varridos: " + "; ".join(f"{v} em {k}" for k, v in contagem.items()) + ". Todo número fora das duas tabelas abaixo é acusado como erro.",
        f"- Barrinhas dos slides conferidas contra o número ao lado: {n_barras}.",
        "- Regra da fala: todo número citado na nota de um slide está escrito no próprio slide, igual ou arredondado (conferido slide a slide). Nos slides com componente que desenha os números (abertura narrada e superfície de custo), valem os números desenhados: " + "; ".join(f"{k[1:]}: {', '.join(v)}" for k, v in DESENHADOS.items()) + ".",
        "- Endereços dos pacotes oficiais dos preços: SINAPI 10/2026, https://www.caixa.gov.br/Downloads/sinapi-relatorios-mensais/SINAPI-2026-10-formato-xlsx.zip ; SICRO SP 07/2026, https://www.gov.br/dnit/pt-br/assuntos/planejamento-e-pesquisa/custos-referenciais/sistemas-de-custos/sicro/relatorios/relatorios-sicro/sudeste/sao-paulo/2026/julho/sp-07-2026.7z . O custo do slide é o da Tabela 18 do memorial (p. 85).",
        "- Preços do slide de custo conferidos em `../custos/PRECOS.md` (SINAPI 10/2026 e SICRO SP 07/2026, sem desoneração; lá estão o código, a descrição, a URL e o sha256 de cada pacote oficial): " + "; ".join(f"{v} ({c})" for v, c in PRECOS) + ".",
        "- Valores dos slides que usam o estudo paramétrico (curvas, custo da ponte e aço no limite), feito com o detalhamento da revisão 2 e rotulado assim nos slides, conferidos em `../estudo-parametrico/ESTUDO.md` e `resumo_numeros.md`: " + ", ".join(ESTUDO) + ".",
        "- Fora do memorial, com a origem na coluna da direita: o cálculo simplificado da fadiga (motor da Entrega 4, `scripts/fadiga_dois_caminhos.py`), o custo e o complemento do neoprene (hipóteses das Aulas 12 e 13).",
        "- Valores da revisão 2 aceitos com rótulo (estudo paramétrico, cascata e o que mudou), conferidos no `O-QUE-MUDOU-REV3.md`: " + ", ".join(v for _, v in REV2) + ".",
        "- Valores da revisão 1 aceitos só no `BRIEFING.md`, na seção do que mudou, e conferidos no `O-QUE-MUDOU.md`: " + ", ".join(v for v, _ in REV1) + ".",
        "- Limite desta conferência: ela prova que o valor está impresso na página citada, e não que ele é o valor certo para aquele uso. As páginas citadas no `PERGUNTAS.md` (\"p. X, pacote Y\") foram conferidas à mão contra o texto do pacote.",
        f"- Resultado: **{'SEM DIVERGÊNCIAS' if not erros else str(len(erros)) + ' DIVERGÊNCIA(S)'}**.",
        "",
        "Fora desta conferência, por não serem texto: os números dentro das figuras (as dos slides 7 e 8 são desenhadas pelo motor da revisão 3, `figuras-slide/figs_slide_e4.py`) e as folhas 1/2 e 2/2, que no PDF são desenho. Na folha 1/2, o resumo do aço (3.037,4, 2.881,0 e 3.313,1 kg) foi conferido a olho.",
        "",
        "## Valores do memorial",
        "",
        "| Valor no deck | O que é | Memorial | Página do pacote | Situação |",
        "|---|---|---|---|---|",
        *linhas_m,
        "",
        "## Valores derivados",
        "",
        "Não estão impressos no memorial com essa forma. A conta parte de valores do memorial.",
        "",
        "| Valor | O que é | Conta | Origem das parcelas | Situação |",
        "|---|---|---|---|---|",
        *linhas_d,
        "",
    ]
    if erros:
        md += ["## Divergências", "", *[f"- {e}" for e in erros], ""]
    (RAIZ / "CONFERENCIA-NUMEROS.md").write_text("\n".join(md), encoding="utf8", newline="\n")
    for e in erros:
        print("ERRO:", e)
    print(f"memorial: {len(MEMORIAL)} valores; derivados: {len(DERIVADOS)}; numeros varridos: {contagem}")
    print("SEM DIVERGENCIAS" if not erros else f"{len(erros)} DIVERGENCIA(S)")
    sys.exit(1 if erros else 0)


if __name__ == "__main__":
    main()
