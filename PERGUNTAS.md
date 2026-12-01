# Perguntas prováveis nos 3 minutos (não entregar)

Roteiro de respostas do grupo para a arguição de 01/12/2026. Fica só nesta pasta. Números da revisão 3 da Entrega 4 (`entrega-4/rev3-desenhos`: arranjo simétrico com 18 Ø 25, estribos abertos e forma da viga). O estudo paramétrico e a cascata do aço foram feitos com a revisão 2, e isso está dito onde aparecem.

Como ler as referências: "E4 6.3, p. 13 (pacote 65)" quer dizer item 6.3 do memorial da Entrega 4, página 12 desse memorial, página 64 do arquivo `ENTREGA 4 - PONTES DE CONCRETO - PACOTE.pdf`. No pacote, a Entrega 1 começa na página 1, a Entrega 2 na 19, a Entrega 3 na 35 e a Entrega 4 na 53. A folha A0 é a página 85 e a folha A1 de detalhamento, a 86. As páginas valem para o pacote regerado em 19/11/2026, que ganhou a comparação com outros projetos e a estimativa de custo no item das taxas.

O que está marcado como **conta nossa** foi feito só para a arguição e não está no memorial. Vale como ordem de grandeza.

## Simulação de 3 minutos

O ensaio do Slidev usa as perguntas de `dados/perguntas-ensaio.json`. Para treinar em grupo, sorteiem três perguntas, com uma para cada pessoa, e cronometrem os três minutos juntos. Quem responde começa pela decisão ou pelo resultado, explica a conta ou a escolha e aponta o slide de apoio quando houver. Abram a resposta sugerida depois de tentar em voz alta.

## Cola de uma página

| Pergunta | Resposta em uma frase | Número que sustenta | Onde |
|---|---|---|---|
| Por que 18 barras, se o cálculo pede 17? | Para o arranjo ficar simétrico em relação ao eixo vertical da viga: número par em toda seção e cortes sempre aos pares. | 81,32 cm² necessários, 88,36 adotados; 22,0 kg a mais, 0,8% do aço | E4 4.2, p. 10 (pacote 62) |
| Se é simétrico, por que a seção de 17,25 m não é espelhada? | Ela cai numa emenda das barras corridas. As emendas alternam entre barras vizinhas para não passar de 50% por seção, e só nesses trechos a posição difere de um lado para o outro. | 36% das barras na seção mais carregada; 6,10 m dos 22,90 m | E4 9.7, p. 26 (pacote 78) |
| Por que CIA 1,25 na longarina? | A norma de 2024 daria 1,0 para a viga. Mantivemos 1,25 nos 5 m junto da junta de P2, como na E2 e na E3, a favor da segurança. | Vd em P2: 1.401,2 kN com CIA; 1.257,8 kN em P1, sem CIA | E4 2.1, p. 4 (pacote 56) |
| Por que juntas só em E1, P2 e E2? | Correção da E1: laje contínua sobre P1 e P3, em dois trechos de 46 m, com as longarinas ainda biapoiadas. | 2 trechos de 46 m; usual até cerca de 60 m | E1 3.4, p. 9 (pacote 9) |
| Como a pré-laje entrou? | No método construtivo, no peso da laje de 25 cm, na seção composta e na verificação do balanço da mesa com concreto fresco. | 6 + 19 cm; As,mín 2,90 cm²/m, Ø 8 c/15 | E4 9.6, p. 25 (pacote 77) |
| O que faltou na pré-laje? | Dimensionar a placa, a interface com a capa de concreto e a armadura da laje. A costura mesa-alma ficou como requisito. | 4,69 cm²/m junto de P2 | E4 8.1, p. 16 (pacote 68) |
| Por que a fadiga governa os estribos? | Na fadiga a parcela do concreto cai à metade e o limite do estribo é de 85 MPa. Com a armadura do ELU a variação seria de 108,2 MPa. | de 11,69 para 14,89 cm²/m em P2; 84,2 MPa em x = 19,55 m | E4 6.3, p. 13 (pacote 65) |
| Por que 10 Ø 25 retas no apoio? | O gancho não reduz a ancoragem, porque o cobrimento lateral é menor que 3 Ø. Com 10 barras, a ancoragem reta de 33,0 cm cabe nos 35 cm. | As,calc 23,53 cm²; As,ef 49,09 cm² | E4 9.3, p. 21 (pacote 73) |
| A taxa de aço está boa? | Na mesma base do Viaduto 1 (sem a folga de 15% e com os traspasses), a L1 tem 173,6 kg/m³, contra cerca de 315 dele. Nossa viga é mais alta. | 189,4 kg/m³ com a folga de 15%; 173,6 sem folga e com traspasses; 164,7 sem folga e sem traspasses | E4 11, p. 33 e 34 (pacote 85 e 86) |
| Onde melhorar? | No apoio (4 das 10 barras só pela ancoragem), nos estribos (só como hipótese: com CIA de 1,0 na viga, P2 pediria o mesmo que P1; no projeto a junta de P2 mantém o CIA) e na altura da viga. | 794 kg de estribos, 28% do aço; de 14,89 para 11,91 cm²/m | E4 11, p. 33 e 34 (pacote 85 e 86) |

## 1. Por que 18 Ø 25, se o cálculo pede 17? E por que a seção de 17,25 m não é espelhada?

**Resposta para falar.** O cálculo pede 81,32 cm² no meio do vão, e 17 barras já dariam 83,45. Adotamos 18, em três camadas de 6, por uma decisão de detalhamento: com número par, o arranjo é simétrico em relação ao eixo vertical da viga em todas as seções, e as barras são cortadas sempre aos pares, uma de cada lado. Com 17, a terceira camada ficaria com uma barra de um lado só. Também não há barra no eixo, que fecharia a passagem do vibrador. O custo é pequeno: no saldo do arranjo, com 18 barras no vão e 10 no apoio, são 22,0 kg a mais por viga, 0,8% do aço.

A posição das barras só deixa de ser espelhada nas emendas das 10 barras corridas. Ali as emendas alternam entre barras vizinhas, para respeitar o limite de 50% das barras emendadas na mesma seção. Ficaram em no máximo 36%. Por isso as duas barras de um par simétrico emendam em seções diferentes. A seção de 17,25 m cai num desses trechos, e é por isso que o desenho dela mostra barras de traspasse só de um lado.

**Números.**
- 18 Ø 25 = 88,36 cm², em camadas de 6 + 6 + 6; bastariam 17 (83,45 cm²). E4 4.2, p. 10 (pacote 62).
- Barras a ±4,75, ±14,75 e ±24,75 cm do eixo, sem barra no eixo; vão central de 7,0 cm para o vibrador, com mínimo adotado de 5 cm. E4 4.1, p. 9 (pacote 61).
- Custo da simetria: 22,0 kg, 0,8% do aço sem folga. E4 11, p. 33 e 34 (pacote 85 e 86).
- Razão da flexão no ELU: 0,92. E4 Tabela 19, p. 35 (pacote 87).
- Trechos sem espelho: x = 4,60 a 7,65 m e 15,35 a 18,40 m, nas emendas das corridas. E4 9.7, p. 26 (pacote 78). São 6,10 m dos 22,90 m da barra (conta nossa: 2 × 3,05 m).
- A seção x = 17,25 m cai na emenda E6 (17,15 a 18,40 m), com 5 barras de traspasse. E4 9.1, p. 18 (pacote 70), e Figura 10, p. 27 (pacote 79).
- Traspasse de 125 cm: 1,8 × 68,84 + 1,0 = 124,9 cm, com o coeficiente 1,8 da faixa de mais de 33% até 50% de barras emendadas e o comprimento de ancoragem básico inteiro, de 68,84 cm, a favor da segurança. Não confundir com os 33,0 cm da ancoragem no apoio. E4 9.7, p. 27 (pacote 79).
- Seção de emenda mais carregada: E1, x = 4,60 a 5,85 m, com 5 das 14 barras, 36%. E4 Tabela 14, p. 28 (pacote 80).

**Ponto fraco se apertarem.** A armadura de flexão ficou 9% acima da necessária, e a 18ª barra não é exigida por nenhuma verificação. É uma escolha de execução, e o memorial diz isso. Para tirar também a diferença nas emendas, seria preciso espelhar as famílias de emenda, o que poria barras vizinhas da mesma camada emendando na mesma seção. Preferimos manter as emendas alternadas.

## 2. Por que o CIA de 1,25 foi mantido na longarina, se a NBR 7188:2024 daria 1,0?

**Resposta para falar.** O item 5.1.3.3 da NBR 7188:2024 aplica o CIA de 1,25 às lajes e às transversinas ligadas à laje, a menos de 5 m da junta. Para os demais elementos vale 1,0. Na Entrega 2 e na Entrega 3 a longarina já tinha recebido 1,25 nos 5 m junto da junta de P2, e o professor corrigiu só a posição: com laje de continuidade, nada de CIA em P1 e P3. Na Entrega 4 usamos os mesmos esforços, então o 1,25 ficou. O efeito é a favor da segurança e aparece só do lado de P2.

**Números.**
- φ = 1,2259 sem CIA e 1,5324 com CIA, a partir de x = 18,00 m. E4 2.1, p. 4 (pacote 56).
- Vd em P2 = 1.401,2 kN; em P1, sem CIA, 1.257,8 kN. E4 Tabela 2, p. 6 (pacote 58).
- No meio do vão nada muda: Md = 7.281,9 kN·m, porque o CIA só entra para x ≥ 18,00 m. E4 Tabela 1, p. 6 (pacote 58).
- Em x = 18,00 m o momento salta de 4.917,1 para 5.472,6 kN·m. E4 Tabela 1, p. 6 (pacote 58).
- Estribo necessário no apoio: 14,89 cm²/m em P2 e 11,91 cm²/m em P1. E4 Tabela 6, p. 14 (pacote 66).
- O comentário do professor está transcrito na nota de revisão da E2, p. 2 (pacote 20).

**Ponto fraco se apertarem.** É conservador e custa aço. Sem o CIA, a metade junto de P2 ficaria igual à de P1. **Conta nossa:** o apoio pediria 11,91 cm²/m, e o estribo Ø 10 c/12,5 (12,56 cm²/m) já atenderia no lugar do c/10. Seriam cerca de 14 posições de estribo a menos por viga, perto de 67 kg, ou 2% do aço. A flexão não mudaria.

## 3. Por que laje de continuidade, com juntas só em E1, P2 e E2?

**Resposta para falar.** Foi a correção do professor na Entrega 1. Junta demais reduz a vida útil do tabuleiro e dos aparelhos de apoio, e o usual é manter a laje contínua em trechos de até cerca de 60 m. Por isso a laje passa contínua sobre P1 e P3, e as juntas Jeene ficam nos encontros e em P2. São dois trechos de 46 m. As longarinas continuam biapoiadas: entre as pontas das vigas há uma fresta de 4 cm com isopor, e a laje é armada para acompanhar a rotação das extremidades.

**Números.**
- Dois trechos contínuos de 46 m, juntas Jeene JJ3550VV com abertura de 4 cm. E1 3.4, p. 9 (pacote 9).
- Modelo das longarinas sem mudança: tramos biapoiados de 23,00 m. E1 2.1, p. 5 (pacote 5) e E3 2.1, p. 3 (pacote 37).
- Detalhe dos apoios P1/P3 e P2: E1 Figura 7, p. 12 (pacote 12), e folha A0 (pacote 85).
- Consequência nas ações: CIA só junto de E1, P2 e E2. E1 3.4, p. 10 (pacote 10) e E2 item 4, p. 13 (pacote 31).

**Ponto fraco se apertarem.** A laje de continuidade não foi dimensionada como elemento. Falta a verificação dela para a rotação imposta pelas vigas e para a fissuração. O roteiro pedia a longarina. Na Entrega 3 a laje foi calculada pelas tabelas de Rüsch como painel de 25 cm, e junto da junta de P2 manteve-se o engaste pleno na transversina, a favor da segurança (E3 4.4, p. 15, pacote 49).

## 4. Pré-laje de 6 cm com capa de 19 cm: como entrou no projeto e o que não foi feito?

**Resposta para falar.** A pré-laje é a fôrma da capa de concreto. Ela entrou em quatro lugares. No método construtivo, as placas são içadas sobre as longarinas antes da concretagem. Nas cargas, a laje pesa com os 25 cm inteiros. Na seção resistente, a laje colabora com os 25 cm e largura de 191,5 cm. E na fase de construção verificamos o balanço da mesa da viga, que recebe a placa e o concreto fresco. O que ficou fora foi o dimensionamento da própria placa e da armadura da laje, que o roteiro da Entrega 4 não pede.

**O que foi feito.**
- Método construtivo: placas pré-moldadas de 6 cm apoiadas nas longarinas, com capa de concreto moldada no local. E1 3.1, p. 7; 4.4, p. 14; 4.7, p. 16 (pacote 7, 14 e 16).
- Cargas: laje de 25 cm × 15,15 m = 94,69 kN/m, dentro dos 43,12 kN/m por longarina. E2 Tabela 1, p. 4 (pacote 22). Na laje, g = 8,97 kN/m² com os 25 cm. E3 4.3, p. 14 (pacote 48).
- Seção composta: laje com toda a espessura, bf = 191,5 cm, h = 220 cm. E4 3.1 e 3.2, p. 7 (pacote 59).
- Balanço da mesa na construção: balanço de 0,40 m, placa com vão livre de 1,83 m, q = 7,25 kN/m² (placa, capa de concreto fresca e 1,0 kN/m² de construção), reação de 6,63 kN/m na ponta, Md = 5,17 kN·m/m. A armadura calculada é de 0,95 cm²/m e governa a mínima, de 2,90 cm²/m. Adotado estribo da mesa Ø 8 c/15, com 3,35 cm²/m. E4 9.6, p. 25 e 26 (pacote 77 e 78).
- Costura mesa-alma: até 4,69 cm²/m junto de P2, acima do mínimo de 1,5 cm²/m só para x ≤ 2,90 m e x ≥ 18,95 m. Ficou como requisito para quem detalhar a laje. E4 8.1, p. 16, com a Tabela 9 (pacote 68).

**O que não foi feito.**
- Dimensionamento da pré-laje como elemento: flexão no vão livre de 1,83 m sob o concreto fresco, armadura ou treliça da placa, apoio sobre a mesa e içamento.
- Verificação da interface entre a pré-laje e a capa de concreto, e entre a viga pré-moldada e a laje, como junta de concretagem.
- Verificação da longarina sozinha, com 1,95 m, na fase em que ela carrega o próprio peso e a laje fresca. Todas as verificações do memorial usam a seção composta.
- Armadura da laje. A Entrega 3 deu os esforços da laje, calculada como maciça de 25 cm, sem separar placa e capa de concreto (E3 item 4, p. 12 a 17, pacote 46 a 51). Por isso a costura mesa-alma ficou como requisito.

**Ponto fraco se apertarem, com contas nossas.**
- Longarina sozinha na concretagem: peso da viga de 19,05 kN/m mais a parcela da laje de 15,78 kN/m dão 34,83 kN/m e Md perto de 3.100 kN·m. Com as 18 Ø 25 e a mesa de 100 cm, a viga isolada resiste a cerca de 6.800 kN·m. Passa com folga (razão perto de 0,5).
- Placa de 6 cm no vão de 1,83 m: Md perto de 4,3 kN·m/m, o que pede algo como 2,6 cm²/m com altura útil de 4 cm. É viável, mas a flecha precisa ser conferida. A solução usual é a pré-laje treliçada.
- Costura sobre a L1: o engaste da laje sobre a viga externa é um terço do de L2 (E3 4.4, p. 15, pacote 49), perto de 34 kN·m/m, o que dá cerca de 4 cm²/m de armadura superior. Fica na mesma ordem dos 4,69 cm²/m, então junto de P2 esse ponto precisa ser conferido no detalhamento da laje.

**Compensaria ter feito?** O dimensionamento da placa e a verificação da viga sozinha são contas curtas e não mudam nenhum resultado da longarina. Valem como um parágrafo de memorial ou como resposta pronta. A costura só se resolve com o detalhamento da laje, que está fora do roteiro.

## 5. Por que a fadiga governa os estribos junto de P2?

**Resposta para falar.** Na verificação de fadiga dos estribos pelo modelo I, a parcela resistida pelo concreto cai à metade, e o limite de variação de tensão para estribo de 10 mm é de 85 MPa. Em P2, com a armadura do estado-limite último, a variação seria de 108,2 MPa. Aumentamos a armadura na proporção do excesso, de 11,69 para 14,89 cm²/m, e adotamos Ø 10 c/10. Isso acontece nos dois apoios, com ou sem CIA: em P1 a armadura sobe de 9,95 para 11,91 cm²/m.

**Números.**
- Combinação frequente com ψ1 = 0,5. E4 2.2, p. 4 (pacote 56).
- Em P2: V entre 507,10 e 745,96 kN em módulo; Vc de fadiga = 220,79 kN; Δσsw = 108,2 MPa com a armadura do ELU. E4 6.3, p. 13 (pacote 65). Com Ø 10 c/10 (15,70 cm²/m), 80,6 MPa. E4 6.3, p. 14 (pacote 66).
- Seção mais apertada: x = 19,55 m, no trecho c/12,5, com 84,2 MPa para 85 e 12,44 cm²/m necessários para 12,56 adotados. E4 Tabela 6, p. 14 (pacote 66) e 9.4, p. 20 (pacote 72).
- Em x = 17,25 m a armadura passa de 3,39 para 9,22 cm²/m. E4 11, p. 33 e 34 (pacote 85 e 86).
- Trechos adotados: c/10 até 3,45 m de cada apoio, depois c/12,5, c/15 e c/20 no meio. E4 Tabela 11, p. 22 (pacote 74).
- Na flexão a fadiga tem folga: 62,3 MPa no meio do vão e no máximo 67,4 MPa em x = 18,00 m, para um limite de 175. Nas barras desviadas das emendas vale o limite das barras dobradas, de 95 MPa, e ainda sobram 29%. E4 6.1, p. 12 e 13 (pacote 64 e 65).
- Pelo cálculo simplificado da Aula 8 (slides 20 a 22), com o braço de alavanca igual à altura útil menos metade da laje, a mesma seção dá 67,8 MPa (conta nossa, com os dados do motor: 925,8 kN·m de variação de momento, 198,68 cm de braço e 68,73 cm² de aço). Os dois caminhos passam com 61% de folga. Está no slide de apoio da fadiga.

**Ponto fraco se apertarem.** A folga é de 1%, e o trecho c/10 não pode ser encurtado. Usamos a altura útil real do arranjo, d = 209,75 cm, calculada pelo centro de gravidade das 18 barras do meio do vão e aplicada em todas as seções (E4 5.1, p. 10, pacote 62). A Aula 9 traz como recomendação prática d = 0,9h, que daria 198 cm. **Conta nossa:** com 198 cm a armadura de fadiga subiria 6%, para cerca de 15,8 cm²/m em P2 e 13,2 cm²/m em x = 19,55 m, e os estribos adotados (15,70 e 12,56 cm²/m) deixariam de atender por pouco. A defesa é que 0,9h serve quando o arranjo ainda não existe, e aqui a altura útil saiu do arranjo detalhado. Junto do apoio, com 10 barras em duas camadas, a altura útil real é até um pouco maior que a usada.

**Se sugerirem alargar a alma.** Na fadiga isso não reduz o estribo. A variação de tensão é a diferença entre os dois extremos de V dividida por 0,9·d·Asw/s, e a parcela do concreto sai da conta enquanto o menor |V| for maior que ela. Em P2 o menor |V| é 507,10 kN e a parcela do concreto é 220,79 kN (E4 6.3, p. 13, pacote 65). O que reduz o estribo junto de P2 é o CIA de 1,0 na longarina, ou mais altura útil.

## 6. Por que chegam 10 Ø 25 retas ao apoio?

**Resposta para falar.** A armadura do apoio ancora a força da diagonal da treliça, de 1.023,0 kN, que pede 23,53 cm². Isso seriam cinco barras, e a regra do terço da armadura do vão pede seis. O que manda é o comprimento. Depois da face do aparelho sobram 35 cm, e o gancho não ajuda, porque o cobrimento lateral das barras de canto é de 4,0 cm, menor que 3 Ø = 7,5 cm. Com ancoragem reta, o comprimento necessário cai com a área que chega ao apoio. Só cabe nos 35 cm com pelo menos 10 barras. Como os cortes são aos pares a partir de 18, chegam exatamente 10, e a ancoragem necessária é de 33,0 cm.

**Números.**
- Rst = 1.023,0 kN e As,calc = 23,53 cm². E4 9.3, p. 19 e 20 (pacote 71 e 72).
- ℓb = 68,84 cm. E4 9.2, p. 19 (pacote 71).
- ℓb,nec = 1,0 × 68,84 × 23,53 ÷ 49,09 = 33,0 cm ≤ 35,0 cm; mínimo de 25,0 cm; aparelho de 30 × 30 cm com a face interna a 38 cm da ponta. E4 9.3, p. 21 (pacote 73), Figura 7.
- Cobrimento lateral de 4,0 cm < 3 Ø = 7,5 cm (item 9.4.2.5 da NBR 6118). E4 9.3, p. 21 (pacote 73).
- Razão da ancoragem: 0,94. E4 Tabela 19, p. 35 (pacote 87).
- Com a altura útil das 10 barras do apoio (212,75 cm) no lugar da do meio do vão, o comprimento necessário passa a 33,2 cm, ainda abaixo dos 35,0 cm. E4 9.3, p. 21 (pacote 73).

**Ponto fraco se apertarem.** São dois. Primeiro, a folga é pequena: 33,0 cm para 35, e 10 barras é o mínimo. **Conta nossa:** com 8 barras a ancoragem pediria 41,2 cm e não caberia. Segundo, é o ponto mais claro de economia, e o memorial diz isso: das 10 barras, 4 estão ali só pela ancoragem reta (E4 11, p. 34, pacote 86). Com o aparelho mais afastado da ponta, ou a ponta da viga mais longa, essas barras seriam cortadas antes. Outra saída seria aumentar o cobrimento lateral para o gancho valer.

## 7. Outras perguntas prováveis

**Por que quatro vãos de 23 m e concreto armado?** Com quatro vãos iguais, os três pilares caem em terreno seco no nível normal, a viga tem um comprimento só e os fustes ficam quase iguais (4,73, 4,89 e 4,73 m). A esbeltez da viga é 11,8, dentro da faixa de 10 a 15 para ponte rodoviária em concreto armado. E1 2.1, p. 4, e 3.2, p. 7 (pacote 4 e 7). Ponto fraco: 11,8 está no lado robusto da faixa, e uma viga mais baixa caberia.

**Por que C40, se a Entrega 1 dizia fck ≥ 30 MPa?** A Entrega 4 adotou C40 na viga e na laje, acima do mínimo da Entrega 1, com CA-50, classe de agressividade II e cobrimento de 3,0 cm. E4 1.1, p. 3 (pacote 55). Ponto fraco: a nota 7 da folha A0 ainda traz fck ≥ 30 MPa (pacote 85). As duas informações são compatíveis, mas a folha A0 não foi atualizada.

**Por que a L1, e por que Engesser-Courbon?** As seis longarinas são iguais e igualmente espaçadas. Com transversinas rígidas, a viga externa recebe a maior parcela: ordenada de 0,549 na borda, com as rodas em 0,504 e 0,403. E2 p. 3 e 2.2, p. 6 (pacote 21 e 24). O procedimento das linhas de influência foi validado com o exemplo da disciplina, com diferença menor que 0,1%. E3 item 1, p. 2 (pacote 36).

**Como foi montado o trem-tipo?** Q1 = 67,97·φ kN por eixo, q1 = 13,85·φ e q2 = 7,05·φ kN/m. No simplificado, q1 em toda a extensão e Q2 = 54,37·φ kN. E2 2.2, p. 7 e 8 (pacote 25 e 26). CIV = 1,290, CNF = 0,95 e CIA = 1,25. E2 item 4, p. 13 (pacote 31).

**Por que a laje inteira de 25 cm na seção composta?** A largura colaborante segue o item 14.6.2.2 da NBR 6118: bf = 20 + 131,5 + 40,0 = 191,5 cm. No ELU o bloco comprimido fica dentro da laje (0,8x de no máximo 7,6 cm). E4 3.1, p. 7, e 3.4, p. 8 (pacote 59 e 60). Ponto fraco: os 6 cm de baixo são da pré-laje, e a interface com a capa não foi verificada.

**Por que modelo I na força cortante?** Bielas a 45° e estribos verticais, com a alma de 20 cm. A biela tem folga: Vd ÷ VRd2 = 0,515 em P2. E4 5.1 e 5.2, p. 10 e 11 (pacote 62 e 63).

**Por que o detalhamento é igual nas duas metades da viga, se só P2 tem CIA?** Cada tramo da obra tem uma ponta com junta e outra sem, e as vigas pré-moldadas têm um comprimento só. Em cada distância ao apoio vale o maior valor das duas metades. E4 1.2, p. 3 (pacote 55). Ponto fraco: do lado de P1 sobra armadura. E4 9.4, p. 21 e 22 (pacote 73 e 74).

**Por que vão de cálculo de 23,00 m, se os aparelhos estão a 22,50 m?** O vão entre eixos de apoio é maior que a distância entre aparelhos, e os esforços ficam a favor da segurança. E4 item 1, p. 2 e 3 (pacote 54 e 55).

**A fissuração passa com quanto?** wk = 0,134 mm no meio do vão e no máximo 0,146 mm em x = 18,00 m, para o limite de 0,3 mm da classe II. Na pele, 0,057 mm. E4 item 7, p. 14 e 15 (pacote 66 e 67), e 9.5, p. 22 (pacote 74).

**Como ficaram as emendas?** Barras de 12 m, traspasse de 125 cm, famílias alternadas por coluna e no máximo 36% das barras emendadas na mesma seção, para o limite de 50%. As duas barras de cada par cortado emendam juntas; as corridas, em seções alternadas. E4 9.7, p. 26 a 28 (pacote 78 a 80).

**Como foi feito o escalonamento?** Pelo diagrama decalado da meia-viga governante, com a decalagem de 153,14 cm do lado de P2 e 161,61 cm do lado de P1. São 10 barras corridas de 22,90 m e quatro pares cortados, de 19,90, 17,90, 13,40 e 8,60 m. A menor folga entre a armadura disponível e o diagrama é de 2,18 cm², a 7,20 m do apoio (76,36 cm² necessários para 78,54, razão 0,97). E4 9.2, p. 18 e 19 (pacote 70 e 71), e Tabela 19, p. 31 (pacote 83).

**O que entra na taxa de aço e na espessura média?** Taxa: 3.313,13 kg (2.880,98 kg mais 15% de folga) ÷ 17,4955 m³ = 189,4 kg/m³. Espessura média: seis longarinas (104,97 m³), laje (87,11 m³) e três transversinas (28,87 m³) ÷ 348,45 m² = 0,634 m. Consumo: 57,0 kg/m². E4 item 10, p. 30 e 31 (pacote 82 e 83). Ponto fraco: as transversinas entram com o volume bruto, e barreiras e pavimento ficam fora.

**189,4 kg/m³ é alto ou baixo?** O material da disciplina que temos não traz faixa usual de taxa de aço nem de espessura média. A referência é o Viaduto 1 das atividades: vão de 24 m, cinco vigas de seção composta com 1,63 m, Md = 6.971 kN·m, 28 Ø 25 e 22.615 kg para 71,85 m³, cerca de 315 kg/m³ sem folga e já com os traspasses. A L1, na mesma base, tem 18 Ø 25 e 173,6 kg/m³; sem os traspasses seriam 164,7. A diferença vem da altura: a nossa viga tem 0,762 m² e a do viaduto, 0,548 m² no vão. E4 Tabela 17, p. 32 (pacote 84), e 11, p. 34 (pacote 86). O memorial agora traz também a Tabela 17, com equipes anteriores da disciplina, e a L1 fica em 174 kg/m³ na mesma base delas. Pontos fracos: a comparação com o Viaduto 1 é com um exemplo só, e as bases não são iguais, porque o quadro do Viaduto 1 já inclui os traspasses e os nossos 164,7 kg/m³ não. Na mesma base, com os 156,4 kg de traspasses (2.880,98 + 156,4 = 3.037,4 kg), a L1 tem 173,6 kg/m³, e o memorial já diz isso. A conclusão não muda.

**E se a viga fosse mais baixa?** A flexão em serviço tem folga no meio do vão: a fadiga das barras usa 36% do limite e a fissuração, 45%. A armadura de flexão aguentaria uma altura menor. O custo aparece nos estribos, que já estão com razão 0,99 e cuja armadura de fadiga cresce com o inverso da altura útil. E4 11, p. 33 e 34, e Tabela 19, p. 35 (pacote 85 a 87).

**Por que treliça lançadeira?** Boa parte do vão fica em área inundável. A treliça de 48 m apoia no aterro de E1 e nas travessas, sem guindaste nem balsa sob o vão. Cada viga pesa cerca de 437 kN. E1 4.2, p. 12 (pacote 12).

**E a transversina e a laje?** Foram até os esforços, na Entrega 3: transversina com Md = 1.464,8 kN·m no vão central, em modelo sobre molas (E3 3.3, p. 12, pacote 46); laje pelas tabelas de Rüsch. O dimensionamento pedido na Entrega 4 é o da longarina.

## 8. Perguntas sobre o que entrou na segunda rodada (custo, fórmulas, apoio, terreno)

**Quanto custa a longarina, e de onde saíram os preços?** Cerca de R$ 47.974 de custo direto por viga: R$ 13.454 de armação Ø 25, R$ 1.317 de Ø 16, R$ 14.489 de Ø 10, R$ 1.952 de Ø 8, R$ 11.640 de concreto e R$ 5.123 de fôrma. São 65% de aço, 24% de concreto e 11% de fôrma. Dá R$ 826 por m² de tabuleiro e R$ 12.515 por metro de ponte, em um tabuleiro, só de longarinas. É a Tabela 18 do memorial, p. 33 (pacote 85). Os preços são de São Paulo, sem desoneração: armação pelas composições SINAPI 92761, SINAPI 92762, SINAPI 92764 e SINAPI 92766, de 10/2026 (R$ 11,64, 10,10, 7,92 e 8,71 por kg, já com o vergalhão, corte, dobra e montagem); concreto pelo SINAPI insumo 34479 mais o lançamento SINAPI 103673 (R$ 605,30 + 60,00 = 665,30 por m³); fôrma pela composição SICRO 3106427, de 07/2026 (R$ 43,15 por m²). A lista completa, com descrição e endereço de cada arquivo oficial, está em `Puentes/custos/PRECOS.md`. Pontos fracos: é custo direto, sem BDI, sem transporte nem lançamento das vigas, sem laje, transversinas e infraestrutura; as composições de armação do SINAPI são de estrutura convencional de edifício; a fôrma do SICRO é de viga protendida, a mais próxima que existe; a área de fôrma (118,73 m²) é o perímetro das laterais e do fundo da seção (5,105 m) vezes os 22,96 m, mais os dois topos da viga.

**Quanto custou a simetria?** O arranjo simétrico leva 22,0 kg de aço a mais por viga. Com a folga de 15% e o preço do Ø 25, são R$ 220 por longarina (22,0 × 1,15 × 8,71).

**Quais são os dois caminhos da fadiga?** Os da Aula 8. O simplificado (slides 20 a 22, pelo livro do Pfeil) calcula a tensão na barra com o braço de alavanca aproximado, altura útil menos metade da mesa. O completo, do exercício resolvido, calcula a linha neutra e a inércia no estádio II. Na nossa viga dão 67,8 e 67,4 MPa na seção de 18,00 m, e 62,3 MPa no meio do vão nos dois. O memorial usa o completo. Ponto fraco: a aula também cita a regra de Palmgren-Miner, que não aplicamos porque pede o espectro de cargas.

**E o aparelho de apoio? Verificaram a força horizontal?** As entregas não pediam ações horizontais. Para a apresentação fizemos um complemento pelo método das Aulas 12 e 13, e ele está num slide de apoio. O aparelho de 30 × 30 cm recebe 984,8 kN da viga mais carregada (507,1 + 477,7), o que dá 10,94 MPa, no limite dos 11 MPa do exercício da Aula 13 (outro slide da aula indica 13 MPa, e a folga seria de 16%). Na horizontal, pelo método da Atividade 3: rigidez de cada apoio com o neoprene (G·A/h = 25,0 kN/cm por aparelho) em série com os pilares (3EI/L³): E1 15.000, P1 21.200 e P2 10.300 kN/m; centro elástico a 20,7 m de E1. A frenagem de 165,0 kN no trecho de 46 m se divide em 53, 75 e 37 kN (32, 46 e 22%). Temperatura e retração dão 93, 15 e 78 kN, que se equilibram entre si; em cada apoio somam-se à frenagem no sentido desfavorável: 146, 90 e 115 kN. Em E1, 15,5 kN por aparelho de temperatura e 8,9 de frenagem, e a distorção fica em 0,27 para um limite de 0,5. Pontos fracos: a espessura de elastômero (3,6 cm dentro dos 5 cm do aparelho) e as propriedades do neoprene são hipóteses, porque as entregas não fixam; a compressão está no limite, e um aparelho um pouco maior resolveria; faltam as verificações completas do aparelho fretado.

**O que é o terreno prolongado do slide 2?** O perfil fornecido tem 100 m. Fora dessa janela, admitimos que o terreno mantém as inclinações dos extremos, 0,31 m/m à esquerda e 0,50 m/m à direita. Com o greide na cota 14,10, a rodovia encontra esse terreno perto das estacas −12 e +106, e entre esses pontos e os encontros ficam os aterros de aproximação. O memorial chama isso de terreno natural extrapolado. E1 2.1, p. 5 e 6 (pacote 5 e 6), e 4.6, p. 16 (pacote 16).

**Por que transversina no meio do vão?** A apostila recomenda, com mais de duas longarinas, uma transversina no meio do vão além das de apoio: ela trava as vigas e distribui a carga entre elas. São de 40 × 170 cm, moldadas no local nos ferros de espera. E1 3.3, p. 8 e 9 (pacote 8 e 9).

**Qual é a ordem da obra?** As nove etapas da sequência de construção do memorial: fundações na estiagem; fustes, travessas e cortinas; aterro de E1 e pré-moldagem; lançamento das longarinas com a treliça; transversinas; pré-lajes e capa de concreto; lajes de transição, aterro de E2 e alas; capa asfáltica, barreiras e juntas; prova de carga. E1 4.7, p. 16 (pacote 16).

## 9. Perguntas da terceira rodada (tipo de viga, BDI, mão de obra, custo da ponte, aço no limite)

**A longarina é protendida? Não seria melhor protender, ou usar viga de aço?** É pré-moldada de concreto armado, de seção I com 1,95 m, com laje de 25 cm moldada no local sobre pré-laje. Pré-moldada porque boa parte do vão fica em área inundável, e a viga é lançada por treliça, sem escoramento nem guindaste sob o vão, com um só comprimento para os quatro tramos. Concreto armado porque é o que o trabalho pede, e o vão de 23,00 m cabe na faixa de esbeltez de 10 a 15 da tabela usada na Entrega 1. Seção I para economizar concreto numa viga alta e alojar as barras no talão; a mesa de 100 cm recebe a pré-laje. E1 2.1, p. 4 e 5, 3.2, p. 7, e 4.2, p. 12 (pacote 4, 5, 7 e 12). Protensão e viga mista de aço e concreto não foram calculadas. O que sabemos: a mesma tabela dá esbeltez de 15 a 20 para ponte rodoviária protendida, ou seja, viga mais baixa; e o memorial cita, para longarinas protendidas de 20 m, taxas de armadura passiva de 80 a 130 kg/m³, contra 174 kg/m³ da L1 armada (E4, p. 32, pacote 84). Para viga de aço não temos número nenhum.

**De onde vem o BDI?** O principal é o BDI de referência do DNIT (SICRO) para construção de obras de arte especiais, médio porte: 30,04% sobre o custo direto. Com ele, a longarina vai de R$ 47.974 para R$ 62.386, e o custo por m² de tabuleiro, de R$ 826 para R$ 1.074. Ao lado mostramos a faixa com o Acórdão 2622/2013 do Plenário do TCU, que para construção de rodovias e ferrovias dá 19,60% no 1º quartil, 20,97% na média e 24,23% no 3º quartil: com a média, R$ 58.035 por longarina. Os endereços das duas fontes estão em `Puentes/custos/PRECOS.md`. Pontos fracos: a tabela do DNIT não traz o critério de porte, e o médio porte foi escolha nossa; o acórdão foi lido numa cópia do dispositivo, e não confirmamos na fonte que ponte se enquadra em rodovias e ferrovias.

**Quanto do custo é mão de obra?** Pela abertura das composições no relatório analítico do SINAPI, 84% é material e 16% é mão de obra, com menos de 1% de equipamento. A armação Ø 25 quase não tem mão de obra, e o lançamento do concreto é quase só mão de obra. Está em `Puentes/custos/PRECOS.md`.

**Quanto custa a ponte inteira?** Só as longarinas foram dimensionadas: no estudo, feito com a longarina da revisão 2 (R$ 45.439 cada; na revisão 3, R$ 47.974), cerca de 1,09 milhão de reais por tabuleiro (24 longarinas, R$ 1.090.534). O resto é estimativa do estudo paramétrico, pelos volumes da Entrega 1: laje e transversinas (R$ 362.584), montagem (R$ 221.139) e infraestrutura (de R$ 196.118 a 636.019, conforme entre só o concreto ou também fôrma e aço). Um tabuleiro fica entre R$ 1.870.376 e 2.310.277; os dois, entre 3,7 e 4,6 milhões; com o BDI de 30,04%, entre 4,9 e 6,0 milhões, como ordem de grandeza (entre 4,5 e 5,6 com os 20,97% do TCU). Ficam fora o aço da laje e das transversinas, barreiras, pavimento, encontros, estacas e aterros.

**Dá para tirar mais aço da longarina?** Pouco. O estudo, feito com o detalhamento da revisão 2, tirou em degraus: sem a 18ª barra, o custo cai 0,5%; com 45 cm de ancoragem no apoio, 0,8%; com estribos mais ajustados, 1,0%. Na hipótese de CIA de 1,0 na viga, com a junta de P2 mantendo o CIA no projeto, chega a 3,2%, mas o plano de emendas teria de ser refeito. O teto teórico, com a armadura igual à necessária em cada seção, é de 10,6%, e não é executável. A taxa do estudo iria de 175,0 (o adotado na revisão 2) para 173,6, 172,5, 172,0, 166,3 e 146,0 kg/m³. O memorial trata do mesmo ponto no item de como melhorar (E4, p. 34, pacote 86): com 45 cm de ancoragem chegariam 8 barras ao apoio.

**O que mudou nos desenhos da revisão 3?** O professor apontou erros no detalhamento dos estribos e a falta da forma da viga. O estribo da alma (N7) era fechado, de 13 × 209 cm, com o ramo de cima dentro da laje, e não podia ser executado: as barras da laje teriam de passar por dentro de estribos já concretados. Agora são duas barras em J por posição, com os pés envolvendo o talão e as pontas saindo 17,5 cm para a laje (corte de 269 cm). O estribo do talão (N8) acompanha a mísula, com ganchos de 146° (corte de 233 cm). A forma ganhou folha própria. Nenhuma verificação mudou. O aço sem folga passou de 2.662,55 para 2.880,98 kg, a taxa de 175,0 para 189,4 kg/m³ e o custo direto de R$ 45.439 para R$ 47.974. E4 nota de revisão, p. 2 (pacote 54), 9.4, p. 21 e 22 (pacote 73 e 74), e 9.8, p. 29 (pacote 81). Ponto fraco: o estudo paramétrico e a cascata do aço continuam na base da revisão 2.

## 10. Perguntas sobre a abertura e a otimização

**De onde vem a seção E0?** Do roteiro do trabalho: seção E, classe 0 de projeto, com três faixas de 3,75 m, acostamento externo de 2,50 m, acostamento interno de 0,60 m e barreiras de 0,40 m, 15,15 m por tabuleiro. A rodovia é de pista dupla, então são dois tabuleiros gêmeos, um por sentido, com junta longitudinal: 30,40 m de travessia. E1, p. 3 e 6 (pacote 3 e 6).

**Por que quatro vãos iguais de 23 m?** É a divisão que deixa os três pilares em terreno seco no nível normal (P1 na estaca 23, P2 na 46, P3 na 69), com um só comprimento de viga e fustes quase iguais. E1 2.1, p. 4 (pacote 4). O estudo paramétrico confirma que, com a infraestrutura na conta, é também a de menor custo, e a única com todos os pilares no seco.

**O que é a superfície do slide 14?** O custo da ponte por m² de tabuleiro, com montagem e infraestrutura por hipótese, para cada vão (divisões inteiras de 92 m) e cada altura de longarina que o estudo calculou com as verificações da Entrega 4, com 6 longarinas e a seção da entrega. Onde não há superfície (chão hachurado), a combinação não passa; em bege, passa mas fura o gabarito de 3,00 m. O ponto mais baixo viável é o adotado, R$ 1.658 por m² (R$ 1.657,5 no estudo). Pontos fracos: a infraestrutura não foi dimensionada, e o eixo do vão é categórico (os 6 vãos em espaçamento igual).

**A capa é o projeto?** A ponte da capa é a geometria do projeto (vãos, longarinas, pilares, terreno). Os veículos, a iluminação e o céu são artísticos.

## 11. O que o professor comentou nas entregas

Notas: E1 9,85 de 10, E2 100, E3 100, E4 80. Fonte dos comentários: `_revisao-final/REVISAO-FINAL.md`.

**Entrega 4 (80).** "Os desenhos apresentados contém erros tanto de detalhamento das armaduras (por exemplos, estribos) e não foi apresentado a forma da viga. Ver anexos da aula 12 para referência."

**O que estava errado no estribo?** O estribo da alma (N7) era fechado, de 13 × 209 cm, com o ramo de cima dentro da laje moldada depois: as barras da laje teriam de passar por dentro de estribos já concretados. O do talão (N8) era retangular e não acompanhava a mísula, e as barras da mísula ficavam soltas. E4 nota de revisão, p. 2 (pacote 54), e 9.4, p. 21 e 22 (pacote 73 e 74).

**Como ficou na revisão 3?** O N7 virou duas barras em J por posição, com os pés envolvendo o talão e as pontas saindo 17,5 cm para a laje. O N8 acompanha a mísula, com ganchos de 146°, e amarra as barras da mísula. Seguimos os desenhos de referência da Aula 12 (slide 8). E4 9.4 e Figura 9, p. 21 a 23 (pacote 73 a 75).

**E a forma da viga?** Ganhou folha própria, a 2/2: elevação e corte A-A cotados, com 22,96 m, 195 cm, mesa de 100 × 16, talão de 60 × 25 e neoprene de 30 × 30 a 23 cm da ponta, mais volume e peso (slide 9). E4 9.8 e Figura 11, p. 29 e 30 (pacote 81 e 82).

**Mudou algum cálculo?** Nenhuma verificação mudou. Os estribos ficaram mais longos: o aço subiu 8,2%, a taxa foi de 175,0 para 189,4 kg/m³ e o custo direto, de R$ 45.439 para R$ 47.974. E4 nota de revisão, p. 2 (pacote 54), e Tabela 16, p. 31 (pacote 83).

**Entrega 2 (100).** "Única correção seria o desconsiderar o CIA nos trechos que vocês iriam fazer lajes de continuidade (sem juntas), as vigas continuam separadas logo bipoiadas. Mas, os cálculos estão corretos conforme a concepção original."

**Onde ficou o CIA depois do comentário da E2?** Só nos 5 m de cada lado das juntas de E1, P2 e E2. Sobre P1 e P3, onde a laje é contínua, não há CIA. A E1 e a E2 foram revisadas assim, e a E3 e a E4 seguiram: na L1 o CIA entra só a partir de x = 18,00 m, junto de P2. E1 nota de revisão, p. 2 (pacote 2); E2 nota de revisão, p. 2 (pacote 20); E4 1.2, p. 3 (pacote 55).

**E os 3,2% do slide 15, com CIA de 1,0?** São só uma hipótese do estudo, para a viga. No projeto, a junta de P2 mantém o CIA de 1,25, e as vigas seguem biapoiadas. E4 2.1, p. 4 (pacote 56).

**Entrega 1 (9,85 de 10).** "Não são necessárias correções para a etapa 2." Nada a corrigir.

## 12. Pré-laje, juntas e transversinas

**O que é a pré-laje e por que vocês usaram?** A laje de 25 cm é a pré-laje de 6 cm, placa pré-moldada apoiada nas mesas das longarinas que vence o vão livre de 1,83 m entre elas, mais 19 cm de capa de concreto moldada no local por cima. A pré-laje é a fôrma da capa: dá para concretar a laje sem escoramento sobre a várzea e a água. A fase de construção foi verificada: a mesa da viga com a pré-laje, o concreto fresco de 19 cm e 1,0 kN/m² de carga de construção. E1 item 4.7, sequência construtiva, etapa 6, p. 16; E4 9.6, p. 25 (pacote 77).

**Por que a junta em P2 e não em P1 e P3? As vigas são biapoiadas?** Sim: as longarinas são biapoiadas, isostáticas, em todos os tramos, com vão teórico de 23,00 m. Só a laje é contínua sobre P1 e P3, laje de continuidade com fresta de 4 cm preenchida com isopor entre as longarinas, porque o excesso de juntas reduz a vida útil e o usual é laje contínua em trechos de até cerca de 60 m. As juntas de dilatação tipo Jeene (JJ3550VV ou similar, abertura de 4 cm) ficam só em E1, P2 e E2, em dois trechos contínuos de 46 m, e absorvem a variação de comprimento do tabuleiro (temperatura, retração, fluência) e vedam. Entre os tabuleiros gêmeos há a junta longitudinal de 0,10 m. É o que o comentário da E2 pediu: o CIA ficou só nos 5 m de cada lado das juntas de E1, P2 e E2. E1 item 3.4, p. 9 a 12; E1 item 2.1, p. 5.

**As transversinas são moldadas no local? Vocês não armaram as transversinas, só as longarinas? Por quê?** Sim: são de concreto armado moldadas no local, ligadas às longarinas pelos ferros de espera deixados na pré-moldagem, com o fundo 25 cm acima do fundo das vigas; 40 × 170 cm, 3 por tramo. Os esforços foram calculados na E3: no meio do vão central, Md,máx = 1,35 · 84,9 + 1,5 · 900,1 = 1.464,8 kN·m. O roteiro da E4 pede o dimensionamento e o detalhamento de uma longarina, então a armadura da transversina não foi dimensionada; a ligação aparece como esperas na folha da longarina. Resposta curta: calculamos os esforços na E3; o roteiro pedia o detalhamento da longarina; a próxima etapa seria dimensionar a transversina com esse momento. E1, p. 5 e 9; E3 item 3, p. 46 (pacote 46).

## 13. Taxas de referência, prazos, custo da ponte e arredondamentos

**Isso é muito ou pouco? (taxa, espessura média e kg/m²)** Na mesma base (sem folga, com traspasses), a L1 tem 174 kg/m³: acima das equipes de 2019 (136 kg/m³, 21,35 m) e de 2020 (129 kg/m³, viga contínua de 20 m) e abaixo do Viaduto 1 da disciplina (315 kg/m³, 24 m). Tabela 17, E4 item 10.1, p. 32 (pacote 84). Na régua do slide 12 entra também a equipe de 2018, com cerca de 238 kg/m³ (conta nossa pela lista de ferros da folha de detalhamento: 7.985 kg de Ø 40 e 3.235 kg de estribos, sem pele, sobre 1,073 m² × 44 m de viga; viga I pré-moldada de 44 m com balanços, outro sistema; lendo um estribo por posição, seriam 203 kg/m³). As equipes de 2017, 2023 e 2024 e as de 2025 não têm lista de barras legível e ficaram de fora. Na literatura, o memorial cita armadura passiva de 80 a 130 kg/m³ em protendidas de 20 m (Coelho, 2023) e h/L de 1/12 a 1/14 para vigas de concreto armado (DNER, 1996, p. 123). A L1 tem L/h = 10,5 com a laje e 11,8 só com a viga, dentro da faixa de 10 a 15 da Aula 1 (slide 81; Tabela 4.2 da apostila de El Debs e Takeya, p. 80) para ponte rodoviária de concreto armado. Para espessura média (63,4 cm) e kg/m² (57) o material da disciplina não traz valor de referência: o roteiro só pede o cálculo.

**Por que dizemos viga de 23 m se a peça tem 22,96 m?** A peça pré-moldada tem 22,96 m (E4 9.8, p. 29, pacote 81); o vão de cálculo é de 23,00 m entre eixos dos apoios. Na fala arredondamos para 23 m.

**De onde vêm os prazos do método construtivo?** São estimativas do grupo, porque o projeto não fixa cronograma: uma fôrma metálica com desforma diária (cura acelerada) dá as 48 vigas em cerca de 10 semanas, em paralelo às fundações; a treliça lança 2 a 4 vigas por dia; as etapas se sobrepõem; total de cerca de 22 semanas, 5 meses. Não usamos produtividade de composição SINAPI ou SICRO.

**Como é a prova de carga?** Etapa 9 da sequência construtiva (E1 item 4.7, p. 16): treminhões canavieiros carregados de cana param nos dois tabuleiros, do meio do vão até junto dos apoios, relógios comparadores sob as vigas medem a flecha (prova estática), depois os caminhões atravessam a ponte (prova dinâmica). A animação é esquemática.

**O custo da ponte é calculado?** As 48 longarinas, sim: R$ 47.974 cada, R$ 2,30 milhões. Laje e transversinas (R$ 725 mil), montagem (R$ 442 mil) e infraestrutura (R$ 392 mil a 1,27 milhão, sem ou com fôrma e aço) são estimativas do estudo paramétrico, com volumes da Entrega 1 e preços SINAPI e SICRO, para dois tabuleiros. Total: R$ 3,9 a 4,7 milhões de custo direto; R$ 5,0 a 6,2 milhões com o BDI de 30,04% do DNIT; R$ 4,7 a 5,7 milhões com o de 20,97% do TCU; R$ 1,8 a 2,2 mil por m² de tabuleiro com BDI. Ficam fora o aço da laje e das transversinas, barreiras, pavimento, encontros e aterros. O estudo paramétrico foi feito com o detalhamento da revisão 2 (longarina de R$ 45.439); aqui usamos a longarina atual.

**De onde vem a comparação com as famílias?** Salário mínimo necessário do DIEESE em maio de 2026: R$ 7.999,44 por mês para uma família de 4 (R$ 96 mil por ano; DIEESE e Conab, análise da cesta básica de maio de 2026). Vivendo de renda com retirada real de 4% ao ano, são cerca de R$ 2,4 milhões por família; R$ 5,0 a 6,2 milhões dão para 2 a 3 famílias. Só cerca de 1% dos adultos brasileiros tem patrimônio acima de R$ 2 milhões (UBS, limiar do 1% mais rico). Juntar R$ 2,4 milhões em 35 anos a 4% real pede poupar cerca de R$ 2,7 mil por mês, mais de 1,5 salário mínimo (R$ 1.621 em 2026).

**Por que os números aparecem arredondados?** Nos slides e nas falas usamos no máximo 3 algarismos significativos ou 1 casa decimal (por exemplo 17,5 m³ em vez de 17,4955 m³); as medidas de projeto (2,83 m, 15,15 m) e as cotas dos desenhos ficam como estão. Os valores completos estão no memorial e neste arquivo.

**Dá para fazer mais rápido?** O prazo estimado é de 22 semanas, cerca de 5 meses (cronograma do slide do método construtivo, com hipóteses do grupo). O caminho crítico é a fundação na estiagem, seguida de pilares e travessas, que liberam o lançamento; a produção das 48 longarinas, com uma fôrma metálica e desforma diária, leva cerca de 10 semanas e corre em paralelo. A Entrega 1 prevê uma treliça só, lançando a partir de E1. Com duas fôrmas, duas frentes de fundação e pilares, uma em cada tabuleiro, e uma segunda treliça lançando a partir de E2, apoiada no aterro de E2 (hipótese de cronograma otimizado), as fundações cairiam de 8 para cerca de 5 semanas e o resto acompanharia; pelo mesmo cronograma, a obra cairia para cerca de 18 semanas, uns 4 meses. É estimativa: o projeto não fixa produtividades.

**De onde vêm os critérios de concepção (vão, altura, espaçamento das vigas)?** Da apostila de El Debs e Takeya, que cita Leonhardt (1979): a laje maciça só chega a 20 m em tramo único (p. 72), por isso viga para 23 m; em vigas pré-moldadas com mesas largas, 2 a 3,5 m entre vigas e alma de 16 a 20 cm, com laje moldada no local de pelo menos 20 cm (Fig. 4.11, p. 79): a L1 tem 2,83 m, alma de 20 cm e laje de 25 cm. A altura sai da tabela de esbeltez da Aula 1 (slide 81) e da Tabela 4.2 da apostila: L/h de 10 a 15 para ponte rodoviária de concreto armado, ou seja, h de 1,53 a 2,30 m para 23 m; adotamos 1,95 m. Leonhardt também registra vigas pré-moldadas de 53 m e 2.000 kN montadas por treliça (apostila, Anexo 8, p. 6), bem acima dos 437 kN das nossas.

**O que aconteceria se um critério justo fosse ultrapassado?** Fadiga dos estribos (84 de 85 MPa, NBR 6118, item 23.5): fissuras inclinadas de cortante junto de P2 crescendo a cada passagem de caminhão, até a fratura por fadiga do estribo nas dobras e ganchos, uma ruptura sem aviso, seguida de abertura das fissuras e corrosão. Compressão do neoprene (10,9 de 11 MPa, Aulas 12 e 13): esmagamento e abaulamento do aparelho, deslizamento sobre o calço, rotação travada e fissuras no apoio e na ponta da viga. Ancoragem no apoio (razão 0,94, item 9.4): escorregamento das barras na ponta da viga, com fissuras sobre o aparelho. Flexão (0,92) e cobertura do diagrama decalado (0,97): fissuras de flexão abertas e flecha maior no meio do vão. Abertura de fissuras (0,49) e fadiga do concreto (0,32) têm folga e não governam.
