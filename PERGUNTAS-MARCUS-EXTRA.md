## Perguntas prováveis do professor

O estudo paramétrico usa a longarina da revisão 2 (R$ 45,4 mil); os slides 13 e 16 usam a da revisão 3 (R$ 48 mil).

### Fabio (slides 1 a 5)

**O que quer dizer "o gabarito não fecha"?** Na cheia, a água sobe até a cota 8,87 (slide 2). Embaixo da viga precisa sobrar 3,00 m livres até essa água. O topo da pista é fixo, no greide 14,10. Descendo do greide, tiramos 0,03 m de pavimento, 0,25 m de laje e a altura da viga, e o que sobra até a cheia tem de ser pelo menos 3,00 m. A conta é 14,10 − 0,03 − 0,25 − h − 8,87 ≥ 3,00, que dá h ≤ 1,95 m. Viga mais alta desce o fundo e come esse espaço livre. A nossa usa o espaço inteiro: 3,00 m para 3,00 m (ESTUDO, Viabilidade e conclusão 3; `custos.py`: greide 14,10, pavimento 0,03, cheia 8,87, gabarito 3,00).

**Por que não 2 ou 3 vãos, com menos pilares?** Com 2 vãos de 46 m, nenhuma das 264 combinações do estudo passa (ESTUDO, conclusão 1). Com 3 vãos de 30,67 m e h = 1,95 m, a flexão pede 30 Ø 25, e o talão só tem lugar para 18 (`resultados.csv`). Além disso, com 3 vãos um ou dois eixos de pilar caem dentro d'água, e a ponte fica 12,0% a 21,8% mais cara por m² (ESTUDO, conclusão 1).

**Por que 6 longarinas e não 5?** Com 5 a superestrutura cairia 9,1%, mas o espaçamento iria a 3,54 m, fora da faixa de 2,0 a 3,0 m da laje de 25 cm da E1, e a viga pediria 20 Ø 25 para 18 que cabem. Com 7 longarinas o custo sobe 9,0% (ESTUDO, conclusão 4). A economia com 5 está superestimada, porque o aço da laje não entra no custo (ESTUDO, Limitações).

**A viga de 437 kN é lançada por treliça, mas o custo usa guindaste?** Sim. A E1 prevê a treliça de 48 m, e o custo de montagem usa o lançamento com guindaste do SICRO, o preço mais próximo que existe (ESTUDO, Limitações, "Fôrma e montagem"). É ponto fraco da estimativa, não do projeto.

### João Victor (slides 6 a 11)

**A permanente é dividida igualmente pelas 6 vigas. Por que não por Engesser-Courbon, como a móvel?** É a hipótese da E2, mantida no estudo: g = 258,74 ÷ 6 = 43,1 kN/m (slide 6; ESTUDO, hipótese 2). A distribuição transversal da permanente não foi verificada; é ponto fraco assumido.

**Por que P1 pega mais frenagem que P2, se os dois têm 3 pilares?** P1 tem 12 aparelhos, porque recebe as pontas de dois tramos sob a laje contínua, e P2 tem 6, por causa da junta. Por isso P1 é mais rígido: 21.200 kN/m, contra 10.300 kN/m em P2, e leva 46% da frenagem, contra 22% (slide 8). Na temperatura é o contrário: P1 está a 23 m de E1, perto do centro elástico de 20,7 m, e recebe só 15 kN (slide 8).

**O neoprene está a 10,9 de 11 MPa. Não é apertado demais?** É, e é ponto fraco assumido. O limite de 11 MPa é o do exercício da Aula 13; outro slide da aula indica 13 MPa, e aí a folga seria de 16% (PERGUNTAS, item 8). Um aparelho um pouco maior resolveria (PERGUNTAS, item 8).

**A fôrma metálica serve às 48 vigas, mas o custo conta 20 usos. Está certo?** O preço é o do SICRO 3106427, de fôrma de viga protendida com 20 utilizações, o mais próximo que existe (slide 9; ESTUDO, Limitações). Com 48 usos, o custo da fôrma por viga ficaria menor; não recalculamos. A favor da segurança no custo.

### Gustavo (slides 12 a 16)

**Por que o kg de Ø 10 custa mais que o de Ø 25?** O preço do SINAPI é da armação montada, com corte, dobra e montagem: Ø 25 a R$ 8,71/kg e Ø 10 a R$ 10,10/kg (slide 13). Na abertura das composições, a armação Ø 25 quase não tem mão de obra (PERGUNTAS, item 9). Por isso os estribos e a pele em Ø 10 somam R$ 14,5 mil, 30% do custo, mais que as barras de flexão (R$ 13,5 mil, 28%) (slide 13).

**Vocês testaram outros formatos de viga? I com talão maior, T invertido, caixão, protendida?** O estudo testou quatro seções I: a da entrega, talão de 60 × 30 cm com 4 camadas, talão de 80 cm com 8 barras por camada e alma de 25 cm (ESTUDO, tabela de parâmetros). A melhor é a de talão maior, uma I assimétrica: h = 1,50 m, 22 Ø 25, −3,2% na superestrutura, −1,7% na ponte e 0,45 m de folga no gabarito, mas pede estribo Ø 12,5 e fica com a fadiga do estribo a 0,99 (ESTUDO, conclusão 5 e Alternativas). Talão de 80 cm e alma de 25 cm não reduzem o custo; T invertido não foi testado; caixão e protendida ficaram fora, porque as entregas não dão base (ESTUDO, conclusão 5 e Limitações). Da protendida só sabemos a esbeltez de 15 a 20, ou seja, viga mais baixa (PERGUNTAS, item 9).

**O ótimo depende da infraestrutura, que não foi dimensionada. E se ela custar outra coisa?** O adotado continua o mínimo em todos os cenários testados: preços SINAPI e SICRO, aço 30% mais caro, concreto 30% mais caro, infraestrutura só por volume, pela metade e em dobro (ESTUDO, conclusão 2). Só entre 4 e 5 vãos há quase empate, com a infraestrutura só por volume: +0,5% para 5 vãos (ESTUDO, conclusão 1).

**O teto é 10,6% e o executável 3,2%. Para onde vai o resto?** Para o arredondamento: barras inteiras, trechos de estribo e comprimentos de ancoragem. Dos 16,6% de aço do teto, cerca de 12 pontos vêm daí (ESTUDO, degrau f). O teto não é construível.

**O que ficou fora do custo da ponte?** O aço da laje e das transversinas, barreiras, pavimento, encontros e aterros (slide 16; PERGUNTAS, item 13). Na infraestrutura faltam perfuração de estacas, ensecadeira e escavação, e as estacas de 12 m e a taxa de 100 kg/m³ não têm fonte (ESTUDO, hipótese 6 e Limitações). Por isso é ordem de grandeza, R$ 5,0 a 6,2 milhões com BDI (slide 16).
