# Conferência dos números contra o memorial

Gerado por `scripts/confere_numeros.py`. Não editar à mão.

- Memorial conferido: `entrega-4/rev3-desenhos/ENTREGA 4 - PONTES DE CONCRETO - PACOTE.pdf` (revisão 3: arranjo simétrico, estribos abertos e forma da viga), 91 páginas, salvo em 30/11/2026 22:32, sha256 `8500d555ef6d3fda`.
- Se o pacote for gerado de novo depois dessa data, rode o script outra vez.
- Valores procurados na página citada do pacote: 320. Valores derivados, com a conta refeita: 193.
- Números varridos: 634 em slides.md (slides e notas); 768 em PERGUNTAS.md; 324 em explicacoes/pt.json (painel Notas); 153 em BRIEFING.md. Todo número fora das duas tabelas abaixo é acusado como erro.
- Barrinhas dos slides conferidas contra o número ao lado: 29.
- Regra da fala: todo número citado na nota de um slide está escrito no próprio slide, igual ou arredondado (conferido slide a slide). Nos slides com componente que desenha os números (abertura narrada e superfície de custo), valem os números desenhados: Abertura: 15,15, 30,40, 4,65, 8,87, 82, 0, 92, 100, 23; Superficie: 1.658, 23,00, 1,95; MetodoConstrutivo: 437, 48, 30, 5, 22, 2, 10; -e4-estribos-soltos.png: 10, 209, 33, 17, 90, 53, 20,4, 59,5, 146, 135, 93, 9, 8, 15, 269, 233, 17,5; -horiz.png: 165, 146, 90, 115, 53, 93, 75, 15, 37, 78, 20,7.
- Endereços dos pacotes oficiais dos preços: SINAPI 10/2026, https://www.caixa.gov.br/Downloads/sinapi-relatorios-mensais/SINAPI-2026-10-formato-xlsx.zip ; SICRO SP 07/2026, https://www.gov.br/dnit/pt-br/assuntos/planejamento-e-pesquisa/custos-referenciais/sistemas-de-custos/sicro/relatorios/relatorios-sicro/sudeste/sao-paulo/2026/julho/sp-07-2026.7z . O custo do slide é o da Tabela 18 do memorial (p. 85).
- Preços do slide de custo conferidos em `../custos/PRECOS.md` (SINAPI 10/2026 e SICRO SP 07/2026, sem desoneração; lá estão o código, a descrição, a URL e o sha256 de cada pacote oficial): 8,71 (SINAPI 92766); 7,92 (SINAPI 92764); 10,10 (SINAPI 92762); 11,64 (SINAPI 92761); 605,30 (SINAPI insumo 34479); 60,00 (SINAPI 103673); 665,30 (665,30); 43,15 (SICRO 3106427); 19,60 (rodovias e ferrovias); 20,97 (rodovias e ferrovias); 24,23 (rodovias e ferrovias); 30,04 (Obras de Arte Especiais, médio porte); 84,1 (Custo direto de uma longarina); 15,7 (Custo direto de uma longarina).
- Valores dos slides que usam o estudo paramétrico (curvas, custo da ponte e aço no limite), feito com o detalhamento da revisão 2 e rotulado assim nos slides, conferidos em `../estudo-parametrico/ESTUDO.md` e `resumo_numeros.md`: 8,1%, 18,40, 1.657,5, 46.711, 39.143, 1,7%, 117.403, 10.140, 174.508, 199.927, 13,8%, 49.542, 363.817, 15,33, 1.090.534, 362.584, 221.139, 196.118, 636.019, 1.870.376, 2.310.277, 173,6, 172,5, 172,0, 166,3, 146,0, 0,5%, 0,8%, 1,0%, 3,2%, 10,6%.
- Fora do memorial, com a origem na coluna da direita: o cálculo simplificado da fadiga (motor da Entrega 4, `scripts/fadiga_dois_caminhos.py`), o custo e o complemento do neoprene (hipóteses das Aulas 12 e 13).
- Valores da revisão 2 aceitos com rótulo (estudo paramétrico, cascata e o que mudou), conferidos no `O-QUE-MUDOU-REV3.md`: 45.439, 59.089, 2.662,55, 175,0, 52,7.
- Valores da revisão 1 aceitos só no `BRIEFING.md`, na seção do que mudou, e conferidos no `O-QUE-MUDOU.md`: 6 + 6 + 5, 11, 173,6, 52,3, 40%.
- Limite desta conferência: ela prova que o valor está impresso na página citada, e não que ele é o valor certo para aquele uso. As páginas citadas no `PERGUNTAS.md` ("p. X, pacote Y") foram conferidas à mão contra o texto do pacote.
- Resultado: **SEM DIVERGÊNCIAS**.

Fora desta conferência, por não serem texto: os números dentro das figuras (as dos slides 7 e 8 são desenhadas pelo motor da revisão 3, `figuras-slide/figs_slide_e4.py`) e as folhas 1/2 e 2/2, que no PDF são desenho. Na folha 1/2, o resumo do aço (3.037,4, 2.881,0 e 3.313,1 kg) foi conferido a olho.

## Valores do memorial

| Valor no deck | O que é | Memorial | Página do pacote | Situação |
|---|---|---|---|---|
| 0,40 | largura de cada barreira New Jersey, m | E1, p. 3 | 3 | confere |
| 2,50 | acostamento externo, m | E1, p. 3 | 3 | confere |
| 3,75 | faixa de rolamento, m | E1, p. 3 | 3 | confere |
| 0,60 | acostamento interno, m | E1, p. 3 | 3 | confere |
| 15,15 | largura de cada tabuleiro, m | E1, p. 3 | 3 | confere |
| 30,40 | largura total da travessia, m | E1, p. 3 | 3 | confere |
| 0,10 | junta longitudinal entre os tabuleiros, m | E1, p. 3 | 3 | confere |
| 4,65 | cota do nível normal (C.M.N.), m | E1, p. 4 | 4 | confere |
| 8,87 | cota do nível de cheia (C.M.C.), m | E1, p. 4 | 4 | confere |
| 5 à 87 | estacas entre as quais a cheia cobre o vale | E1, p. 4 | 4 | confere |
| 82 | extensão sujeita a inundação, m | E1, p. 4 | 4 | confere |
| 0 e 92 | estacas dos encontros | E1, p. 4 | 4 | confere |
| 23,00 | vão de cada tramo, m | E1, p. 4 | 4 | confere |
| 23 | vão de cada tramo, m (fala) | E1, p. 4 | 4 | confere |
| 4 × 23,00 | quatro vãos de 23,00 m | E1, p. 4 | 4 | confere |
| 92 | distância entre encontros, m | E1, p. 4 | 4 | confere |
| 11,8 | esbeltez vão/altura da viga | E1, p. 4 | 4 | confere |
| 4,73, 4,89 e 4,73 | alturas dos fustes, m | E1, p. 4 | 4 | confere |
| 14,10 | cota do greide, m | E1, p. 5 | 5 | confere |
| 0,31 | inclinação do terreno prolongado à esquerda, m/m | E1, p. 5 | 5 | confere |
| 0,50 m/m | inclinação do terreno prolongado à direita | E1, p. 5 | 5 | confere |
| 100 m levantados | janela levantada do perfil, m | E1, p. 5 | 5 | confere |
| −12 | estaca em que o greide encontra o terreno prolongado, à esquerda | E1, p. 6 | 6 | confere |
| 106 | estaca em que o greide encontra o terreno prolongado, à direita | E1, p. 6 | 6 | confere |
| 69 | estaca do pilar P3 | E1, p. 4 | 4 | confere |
| 2 e 3 m | faixa usual de espaçamento entre longarinas | E1, p. 6 | 6 | confere |
| 20 a 25 cm | espessura de laje compatível com esse espaçamento | E1, p. 7 | 7 | confere |
| 3,00 | gabarito acima da cheia, m | E1, p. 5 | 5 | confere |
| 3 metros | gabarito acima da cheia, m (fala) | E1, p. 5 | 5 | confere |
| 22,50 | distância entre aparelhos de apoio, m | E1, p. 5 | 5 | confere |
| 2,83 | distância entre eixos de longarinas, m | E1, p. 6 | 6 | confere |
| 6 longarinas | longarinas por tabuleiro | E1, p. 6 | 6 | confere |
| 10 a 15 | faixa de esbeltez, ponte rodoviária em concreto armado | E1, p. 7 | 7 | confere |
| 25 | espessura da laje, cm | E1, p. 7 | 7 | confere |
| 6 + 19 | pré-laje + capa, cm | E1, p. 8 | 8 | confere |
| 6 cm | pré-laje, cm | E1, p. 7 | 7 | confere |
| 1,95 | altura da longarina, m | E1, p. 8 | 8 | confere |
| 195 | altura da longarina, cm | E1, p. 8 | 8 | confere |
| 22,96 | comprimento da longarina pré-moldada, m | E1, p. 8 | 8 | confere |
| 100, 20 e 60 | mesa, alma e talão da longarina, cm | E1, p. 8 | 8 | confere |
| 40 × 170 | seção da transversina, cm | E1, p. 8 | 8 | confere |
| 40 por 170 | seção da transversina, cm (fala) | E1, p. 8 | 8 | confere |
| 3 Ø 100 | pilares por eixo, diâmetro em cm | E1, p. 8 | 8 | confere |
| 100 × 160 | travessa, cm | E1, p. 8 | 8 | confere |
| 2 estacas Ø 80 | estacas por bloco | E1, p. 8 | 8 | confere |
| 2 de apoio + 1 | transversinas por tramo | E1, p. 9 | 9 | confere |
| 2 × 46 | trechos de laje contínua, m | E1, p. 9 | 9 | confere |
| 60 | trecho usual de laje contínua, m | E1, p. 9 | 9 | confere |
| 4 cm | abertura da junta e da fresta, cm | E1, p. 9 | 9 | confere |
| 437 | peso de cada longarina, kN | E1, p. 12 | 12 | confere |
| 48 | comprimento da treliça lançadeira, m | E1, p. 12 | 12 | confere |
| 94,69 | peso da laje de 25 cm no tabuleiro, kN/m | E2, p. 4 | 22 | confere |
| 43,12 | ação permanente por longarina, kN/m | E2, p. 4 | 22 | confere |
| 258,74 | ação permanente do tabuleiro, kN/m | E2, p. 4 | 22 | confere |
| 10,72 | barreiras New Jersey do tabuleiro, kN/m | E2, p. 4 | 22 | confere |
| 10,33 | pavimentação asfáltica do tabuleiro, kN/m | E2, p. 4 | 22 | confere |
| 28,70 | recapeamento do tabuleiro, kN/m | E2, p. 4 | 22 | confere |
| 3 cm | capa asfáltica | E2, p. 4 | 22 | confere |
| 2,63 | painel de transversina entre almas, m | E2, p. 4 | 22 | confere |
| 1,70 | altura da transversina, m | E2, p. 4 | 22 | confere |
| 22,36 | meia transversina de meio de vão sobre a L1, kN | E2, p. 4 | 22 | confere |
| 75 | carga estática de roda do TB-450, kN | E2, p. 4 | 22 | confere |
| 2,770 | área da linha de influência sob a multidão | E2, p. 8 | 26 | confere |
| 0,549 | ordenada da LI transversal na borda | E2, p. 6 | 24 | confere |
| 0,504 | ordenada sob a primeira roda | E2, p. 6 | 24 | confere |
| 0,403 | ordenada sob a segunda roda | E2, p. 6 | 24 | confere |
| 67,97 | Q1 do trem-tipo completo, kN por eixo | E2, p. 7 | 25 | confere |
| 13,85 | q1 do trem-tipo, kN/m | E2, p. 8 | 26 | confere |
| 7,05 | q2 do trem-tipo, kN/m | E2, p. 8 | 26 | confere |
| 54,37 | Q2 do trem-tipo simplificado, kN | E2, p. 8 | 26 | confere |
| 1,290 | CIV | E2, p. 13 | 31 | confere |
| 0,95 | CNF | E2, p. 13 | 31 | confere |
| 1,25 | CIA | E2, p. 13 | 31 | confere |
| 1,53 | φ com CIA | E2, p. 13 | 31 | confere |
| 1,23 | φ sem CIA | E2, p. 13 | 31 | confere |
| 5 m | faixa de aplicação do CIA junto da junta, m | E2, p. 13 | 31 | confere |
| 0,1% | diferença na validação com o exemplo da disciplina | E3, p. 2 | 36 | confere |
| 1,2259 | φ sem CIA | E3, p. 4 | 38 | confere |
| 1,5324 | φ com CIA | E3, p. 4 | 38 | confere |
| 18,00 | abscissa em que começa o CIA, m | E3, p. 4 | 38 | confere |
| 18 metros | abscissa em que começa o CIA, m (fala) | E3, p. 4 | 38 | confere |
| 1.464,8 | Md da transversina no vão central, kN·m | E3, p. 12 | 46 | confere |
| 84,9 | momento permanente da transversina no vão central, kN·m | E3, p. 12 | 46 | confere |
| 900,1 | momento da carga móvel da transversina no vão central, kN·m | E3, p. 12 | 46 | confere |
| 8,97 | carga permanente da laje, kN/m² | E3, p. 14 | 48 | confere |
| 3,0 | cobrimento nominal, cm | E4, p. 3 | 55 | confere |
| 0,3 | limite de abertura de fissuras, mm | E4, p. 3 | 55 | confere |
| 1,35 | γg | E4, p. 4 | 56 | confere |
| 1,5 | γq | E4, p. 4 | 56 | confere |
| 0,5 | ψ1 da combinação frequente | E4, p. 4 | 56 | confere |
| 17,25 | seção intermediária, m | E4, p. 3 | 55 | confere |
| 11,50 | meio do vão, m | E4, p. 3 | 55 | confere |
| 7.281,9 | Md no meio do vão, kN·m | E4, p. 6 | 58 | confere |
| 1.401,2 | Vd em P2, kN | E4, p. 6 | 58 | confere |
| 1.257,8 | Vd em P1, kN | E4, p. 6 | 58 | confere |
| 2.922,3 | Mfad,máx em x = 18,00 m (dir.), kN·m | E4, p. 6 | 58 | confere |
| 1.996,5 | Mfad,mín em x = 18,00 m, kN·m | E4, p. 6 | 58 | confere |
| 507,1 | Vg no apoio, kN | E4, p. 6 | 58 | confere |
| 477,7 | φ·Vq no apoio P2, kN | E4, p. 6 | 58 | confere |
| 4.917,1 | Md em x = 18,00 m sem CIA, kN·m | E4, p. 6 | 58 | confere |
| 5.472,6 | Md em x = 18,00 m com CIA, kN·m | E4, p. 6 | 58 | confere |
| 191,5 | largura colaborante bf, cm | E4, p. 7 | 59 | confere |
| 220 | altura da seção composta, cm | E4, p. 7 | 59 | confere |
| 12.408 | área da seção composta, cm² | E4, p. 7 | 59 | confere |
| 20 + 131,5 + 40,0 | parcelas de bf, cm | E4, p. 7 | 59 | confere |
| 18,91 | armadura mínima de flexão, cm² | E4, p. 8 | 60 | confere |
| 496 | armadura máxima, cm² | E4, p. 8 | 60 | confere |
| 7,6 | 0,8x máximo no ELU, cm | E4, p. 8 | 60 | confere |
| 6 + 6 + 6 | barras por camada no meio do vão | E4, p. 9 | 61 | confere |
| 4,75 | posição das barras de dentro, cm do eixo | E4, p. 9 | 61 | confere |
| 14,75 | posição das barras do meio, cm do eixo | E4, p. 9 | 61 | confere |
| 24,75 | posição das barras de canto, cm do eixo | E4, p. 9 | 61 | confere |
| 209,75 | altura útil no meio do vão, cm | E4, p. 9 | 61 | confere |
| 7,0 | vão livre para o vibrador, cm | E4, p. 9 | 61 | confere |
| 5 cm | vão mínimo adotado para o vibrador | E4, p. 9 | 61 | confere |
| 45° | inclinação das bielas no modelo I | E4, p. 10 | 62 | confere |
| 81,32 | As necessária no meio do vão, cm² | E4, p. 10 | 62 | confere |
| 88,36 | As adotada no meio do vão, cm² | E4, p. 10 | 62 | confere |
| 83,45 | As das 17 barras que o cálculo pede, cm² | E4, p. 10 | 62 | confere |
| 17 | barras que bastariam no meio do vão | E4, p. 10 | 62 | confere |
| 49,09 | As que chega ao apoio, cm² | E4, p. 10 | 62 | confere |
| 68,73 | As das 14 barras inteiramente ancoradas em x = 18,00 m, cm² | E4, p. 10 | 62 | confere |
| 211,18 | altura útil com 14 barras, cm | E4, p. 10 | 62 | confere |
| 0,4 | braço de alavanca z = d − 0,4x | E4, p. 10 | 62 | confere |
| 0,27 | coeficiente de VRd2 | E4, p. 11 | 63 | confere |
| 0,9 | braço 0,9·d dos estribos | E4, p. 11 | 63 | confere |
| 0,45 | fcd,fad = 0,45·fcd | E4, p. 13 | 65 | confere |
| 95 | limite de fadiga das barras desviadas (dobradas com pino de 8ϕ), MPa | E4, p. 12 | 64 | confere |
| 212,7 | σs,máx em x = 18,00 m (dir.), MPa | E4, p. 13 | 65 | confere |
| 145,3 | σs,mín em x = 18,00 m, MPa | E4, p. 13 | 65 | confere |
| 36,28 | linha neutra no estádio II com 14 barras, cm | E4, p. 13 | 65 | confere |
| 0,25 m | grade da varredura do vão | E4, p. 15 | 67 | confere |
| 18 Ø 25 | barras no meio do vão | E4, p. 10 | 62 | confere |
| 16 Ø 25 | barras em x = 17,25 m | E4, p. 10 | 62 | confere |
| 14 Ø 25 | barras inteiramente ancoradas em x = 18,00 m | E4, p. 10 | 62 | confere |
| 10 Ø 25 | barras no apoio | E4, p. 10 | 62 | confere |
| 2.718 | VRd2, kN | E4, p. 11 | 63 | confere |
| 0,515 | Vd/VRd2 em P2 | E4, p. 11 | 63 | confere |
| 11,69 | estribo pelo ELU em P2, cm²/m | E4, p. 11 | 63 | confere |
| 2,81 | estribo mínimo, cm²/m | E4, p. 11 | 63 | confere |
| 15,70 | Ø 10 c/10, cm²/m | E4, p. 11 | 63 | confere |
| 153,14 | decalagem do lado de P2, cm | E4, p. 12 | 64 | confere |
| 161,61 | decalagem do lado de P1, cm | E4, p. 12 | 64 | confere |
| 62,3 | Δσs no meio do vão, MPa | E4, p. 12 | 64 | confere |
| 175 | limite de fadiga das barras, MPa | E4, p. 12 | 64 | confere |
| 4,14 | tensão de fadiga do concreto, MPa | E4, p. 13 | 65 | confere |
| 12,86 | limite de fadiga do concreto, MPa | E4, p. 13 | 65 | confere |
| 67,4 | maior Δσs do vão, MPa | E4, p. 13 | 65 | confere |
| 85 | limite de fadiga dos estribos, MPa | E4, p. 13 | 65 | confere |
| 507,10 | |V| mínimo de fadiga em P2, kN | E4, p. 13 | 65 | confere |
| 745,96 | |V| máximo de fadiga em P2, kN | E4, p. 13 | 65 | confere |
| 220,79 | Vc de fadiga, kN | E4, p. 13 | 65 | confere |
| 108,2 | Δσsw com a armadura do ELU, MPa | E4, p. 13 | 65 | confere |
| 80,6 | Δσsw em P2 com Ø 10 c/10, MPa | E4, p. 14 | 66 | confere |
| 14,89 | estribo necessário em P2 com a fadiga, cm²/m | E4, p. 14 | 66 | confere |
| 12,44 | estribo necessário em x = 19,55 m, cm²/m | E4, p. 14 | 66 | confere |
| 12,56 | Ø 10 c/12,5, cm²/m | E4, p. 14 | 66 | confere |
| 84,2 | Δσsw em x = 19,55 m, MPa | E4, p. 14 | 66 | confere |
| 19,55 | seção mais apertada, m | E4, p. 14 | 66 | confere |
| 9,95 | estribo pelo ELU em P1, cm²/m | E4, p. 14 | 66 | confere |
| 11,91 | estribo necessário em P1 com a fadiga, cm²/m | E4, p. 14 | 66 | confere |
| 3,39 | estribo pelo ELU em x = 17,25 m, cm²/m | E4, p. 14 | 66 | confere |
| 9,22 | estribo necessário em x = 17,25 m, cm²/m | E4, p. 14 | 66 | confere |
| 7,85 | Ø 10 c/20, cm²/m | E4, p. 14 | 66 | confere |
| 0,134 | wk no meio do vão, mm | E4, p. 15 | 67 | confere |
| 0,146 | maior wk do vão, em x = 18,00 m, mm | E4, p. 15 | 67 | confere |
| 1,869 | τd na ligação mesa-alma, MPa | E4, p. 16 | 68 | confere |
| 6,48 | limite da biela na ligação mesa-alma, MPa | E4, p. 16 | 68 | confere |
| 4,69 | costura mesa-alma junto de P2, cm²/m | E4, p. 16 | 68 | confere |
| 1,5 cm²/m | costura mínima | E4, p. 16 | 68 | confere |
| 2,90 m | costura acima do mínimo para x ≤ 2,90 m | E4, p. 16 | 68 | confere |
| 18,95 | costura acima do mínimo para x ≥ 18,95 m | E4, p. 16 | 68 | confere |
| 17,15 a 18,40 | seção de emenda E6, onde cai x = 17,25 m | E4, p. 18 | 70 | confere |
| 5 barras de traspasse | barras de traspasse do Ø 25 em x = 17,25 m | E4, p. 18 | 70 | confere |
| 68,84 | comprimento de ancoragem básico, cm | E4, p. 19 | 71 | confere |
| 1.023,0 | força a ancorar no apoio, kN | E4, p. 20 | 72 | confere |
| 23,53 | As,calc no apoio, cm² | E4, p. 20 | 72 | confere |
| 22,90 | comprimento das barras corridas, m | E4, p. 20 | 72 | confere |
| 19,90 | comprimento do par cortado, m | E4, p. 20 | 72 | confere |
| 17,90 | comprimento do par cortado, m | E4, p. 20 | 72 | confere |
| 13,40 | comprimento do par cortado, m | E4, p. 20 | 72 | confere |
| 8,60 | comprimento do par cortado, m | E4, p. 20 | 72 | confere |
| 2,18 | menor folga do diagrama decalado, cm² | E4, p. 20 | 72 | confere |
| 7,20 | distância ao apoio da menor folga do decalado, m | E4, p. 19 | 71 | confere |
| 30 × 30 | aparelho de apoio, cm | E4, p. 21 | 73 | confere |
| 38 | face interna do aparelho à ponta da viga, cm | E4, p. 21 | 73 | confere |
| 35 | comprimento disponível para ancorar, cm | E4, p. 21 | 73 | confere |
| 4,0 | cobrimento lateral das barras de canto, cm | E4, p. 21 | 73 | confere |
| 7,5 | 3 Ø, cm | E4, p. 21 | 73 | confere |
| 33,0 | ancoragem reta necessária, cm | E4, p. 21 | 73 | confere |
| 33 centímetros | ancoragem reta necessária, cm (fala) | E4, p. 21 | 73 | confere |
| 35,0 | ancoragem disponível, cm | E4, p. 21 | 73 | confere |
| 25,0 | ancoragem mínima, cm | E4, p. 21 | 73 | confere |
| 10 barras | mínimo de barras para a ancoragem reta caber | E4, p. 21 | 73 | confere |
| 3,45 | fim do trecho c/10, m | E4, p. 22 | 74 | confere |
| c/10 | espaçamento de estribos | E4, p. 22 | 74 | confere |
| c/12,5 | espaçamento de estribos | E4, p. 22 | 74 | confere |
| c/15 | espaçamento de estribos | E4, p. 22 | 74 | confere |
| c/20 | espaçamento de estribos | E4, p. 22 | 74 | confere |
| 10 Ø 10 | barras de pele por face | E4, p. 23 | 75 | confere |
| Ø 10 | diâmetro dos estribos e da pele | E4, p. 22 | 74 | confere |
| 10 milímetros | diâmetro dos estribos (fala) | E4, p. 22 | 74 | confere |
| 0,057 | wk na pele, mm | E4, p. 24 | 76 | confere |
| 40 cm | balanço da mesa, cm | E4, p. 25 | 77 | confere |
| 4 Ø 16 | armadura superior da mesa | E4, p. 25 | 77 | confere |
| Ø 8 c/15 | estribo da mesa | E4, p. 25 | 77 | confere |
| 0,40 m | balanço da mesa, m | E4, p. 25 | 77 | confere |
| 1,83 | vão livre da pré-laje, m | E4, p. 25 | 77 | confere |
| 19 | capa moldada no local, cm | E4, p. 25 | 77 | confere |
| 7,25 | carga na fase de construção, kN/m² | E4, p. 25 | 77 | confere |
| 1,0 kN/m² | carga de construção | E4, p. 25 | 77 | confere |
| 6,63 | reação da pré-laje na ponta da mesa, kN/m | E4, p. 25 | 77 | confere |
| 5,17 | Md do balanço da mesa, kN·m/m | E4, p. 25 | 77 | confere |
| 0,95 cm²/m | As calculada no balanço da mesa | E4, p. 25 | 77 | confere |
| 2,90 | As mínima do balanço da mesa, cm²/m | E4, p. 25 | 77 | confere |
| 3,35 | Ø 8 c/15, cm²/m | E4, p. 26 | 78 | confere |
| 12 m | comprimento das barras comerciais | E4, p. 26 | 78 | confere |
| 4,60 a 7,65 | trecho sem espelho, emendas das corridas, m | E4, p. 27 | 79 | confere |
| 15,35 a 18,40 | trecho sem espelho, emendas das corridas, m (a frase vira a página; os dois extremos estão na Tabela 13) | E4, p. 28 | 80 | confere |
| 212,75 | altura útil das 10 barras do apoio, cm | E4, p. 21 | 73 | confere |
| 33,2 | ancoragem necessária com a altura útil do apoio, cm | E4, p. 21 | 73 | confere |
| 173,6 | taxa de aço da L1 sem folga e com os traspasses, kg/m³ | E4, p. 34 | 86 | confere |
| 174 | o mesmo, na Tabela 17 de comparação, kg/m³ | E4, p. 32 | 84 | confere |
| 80 a 130 | armadura passiva de longarinas protendidas de 20 m (Coelho, 2023), kg/m³ | E4, p. 32 | 84 | confere |
| 20 m | vão das longarinas protendidas de Coelho (2023) | E4, p. 32 | 84 | confere |
| 15 a 20 | esbeltez de ponte rodoviária protendida na tabela da Entrega 1 | E1, p. 7 | 7 | confere |
| 47.974,47 | custo direto de uma longarina na Tabela 18, R$ | E4, p. 33 | 85 | confere |
| 826,08 | custo das longarinas por m² de tabuleiro, R$/m² | E4, p. 33 | 85 | confere |
| 62.386,00 | preço de uma longarina com o BDI do DNIT, R$ | E4, p. 33 | 85 | confere |
| 1.074,23 | longarinas por m² de tabuleiro com o BDI do DNIT, R$/m² | E4, p. 33 | 85 | confere |
| 58.034,72 | preço de uma longarina com o BDI do TCU, R$ | E4, p. 33 | 85 | confere |
| 65% | aço no custo direto da longarina | E4, p. 33 | 85 | confere |
| 24% | concreto no custo direto da longarina | E4, p. 33 | 85 | confere |
| 125 | traspasse das barras de Ø 25, cm | E4, p. 27 | 79 | confere |
| 1,8 | α0t do traspasse | E4, p. 27 | 79 | confere |
| 124,9 | traspasse calculado, cm | E4, p. 27 | 79 | confere |
| 33% | limite inferior da faixa de α0t = 1,8 | E4, p. 27 | 79 | confere |
| 36% | barras emendadas na seção mais carregada | E4, p. 28 | 80 | confere |
| 50% | limite de barras emendadas na mesma seção | E4, p. 28 | 80 | confere |
| 4,60 a 5,85 | seção de emenda E1, m | E4, p. 28 | 80 | confere |
| 5 das 14 | barras emendadas e presentes na seção E1 | E4, p. 28 | 80 | confere |
| 2.880,98 | aço de uma longarina sem folga, kg | E4, p. 31 | 83 | confere |
| 880,058 | estribos N7 e N8 na Tabela 16, kg | E4, p. 31 | 83 | confere |
| 3.313,13 | aço de uma longarina com 15% de folga, kg | E4, p. 31 | 83 | confere |
| 15% | folga do roteiro | E4, p. 30 | 82 | confere |
| 17,4955 | volume de uma longarina, m³ | E4, p. 31 | 83 | confere |
| 0,762 | área da seção da longarina, m² | E4, p. 29 | 81 | confere |
| 432,1 | folga de 15%, kg | E4, p. 35 | 87 | confere |
| 156,4 | aço dos traspasses, kg | E4, p. 29 | 81 | confere |
| 189,4 | taxa de aço da longarina, kg/m³ | E4, p. 31 | 83 | confere |
| 175,0 | taxa da revisão 2, citada na nota de revisão | E4, p. 2 | 54 | confere |
| 104,97 | volume das seis longarinas, m³ | E4, p. 31 | 83 | confere |
| 87,11 | volume da laje de um tramo, m³ | E4, p. 31 | 83 | confere |
| 28,87 | volume das três transversinas, m³ | E4, p. 31 | 83 | confere |
| 220,95 | volume de concreto de um tramo, m³ | E4, p. 31 | 83 | confere |
| 348,45 | área de tabuleiro de um tramo, m² | E4, p. 31 | 83 | confere |
| 0,634 | espessura média da superestrutura, m | E4, p. 31 | 83 | confere |
| 57,0 | aço das longarinas por m² de tabuleiro, kg/m² | E4, p. 31 | 83 | confere |
| 9% | folga da armadura de flexão no meio do vão | E4, p. 33 | 85 | confere |
| 36% | fadiga das barras no meio do vão, fração do limite | E4, p. 33 | 85 | confere |
| 45% | fissuração no meio do vão, fração do limite | E4, p. 33 | 85 | confere |
| 22,0 | aço a mais do arranjo simétrico, kg | E4, p. 33 | 85 | confere |
| 0,8% | aço a mais do arranjo simétrico, fração do aço sem folga | E4, p. 33 | 85 | confere |
| 24 m | vão do Viaduto 1 | E4, p. 34 | 86 | confere |
| 1,63 | altura da seção composta do Viaduto 1, m | E4, p. 32 | 84 | confere |
| 6.971 | Md do Viaduto 1, kN·m | E4, p. 34 | 86 | confere |
| 7.282 | Md da L1 arredondado, kN·m | E4, p. 34 | 86 | confere |
| 28 Ø 25 | armadura de flexão do Viaduto 1 | E4, p. 32 | 84 | confere |
| 22.615 | aço das vigas do Viaduto 1, kg | E4, p. 34 | 86 | confere |
| 71,85 | concreto das vigas do Viaduto 1, m³ | E4, p. 34 | 86 | confere |
| 315 | taxa de aço do Viaduto 1 sem folga, kg/m³ | E4, p. 34 | 86 | confere |
| 129 | taxa da equipe de 2020, Tabela 17, kg/m³ | E4, p. 32 | 84 | confere |
| 136 | ângulo do gancho do N8 na referência da Aula 12, graus | E4, p. 22 | 74 | confere |
| 21,35 | vão da equipe de 2019, Tabela 17, m | E4, p. 32 | 84 | confere |
| 1,55 | início do par de 19,90 m, a partir do eixo do apoio (Tabela 10) | E4, p. 20 | 72 | confere |
| 2,55 | início do par de 17,90 m (Tabela 10) | E4, p. 20 | 72 | confere |
| 4,80 | início do par de 13,40 m (Tabela 10) | E4, p. 20 | 72 | confere |
| 136 | taxa da equipe de 2019, Tabela 17, kg/m³ | E4, p. 32 | 84 | confere |
| 10,5 | L/h da L1 com a laje, Tabela 17 | E4, p. 32 | 84 | confere |
| 4.917,1 | Md,máx em x = 18 m com φ = 1,2259, kN·m | E3, p. 7 | 41 | confere |
| 5.472,6 | Md,máx em x = 18 m com φ = 1,5324, kN·m | E3, p. 7 | 41 | confere |
| 164,7 | taxa de aço da L1 sem folga, kg/m³ | E4, p. 34 | 86 | confere |
| 0,548 | área da viga do Viaduto 1 no vão, m² | E4, p. 34 | 86 | confere |
| 100 × 16 | mesa da viga, cm | E4, p. 29 | 81 | confere |
| 60 × 25 | talão da viga, cm | E4, p. 29 | 81 | confere |
| 21 | mísula superior, cm | E4, p. 29 | 81 | confere |
| 30 | mísula inferior, cm | E4, p. 29 | 81 | confere |
| 20 cm | alma da viga | E4, p. 29 | 81 | confere |
| 30 × 30 × 5 | aparelho de neoprene, cm | E4, p. 29 | 81 | confere |
| 23 cm | centro do aparelho até a ponta da viga | E4, p. 29 | 81 | confere |
| 17,50 | volume de uma longarina, m³ | E4, p. 29 | 81 | confere |
| 437,4 | peso de uma longarina, kN | E4, p. 29 | 81 | confere |
| 17,5 | ponta do N7 dentro da laje, cm | E4, p. 22 | 74 | confere |
| 146° | gancho do N8 | E4, p. 22 | 74 | confere |
| 269 | corte do N7, cm | E4, p. 22 | 74 | confere |
| 233 | corte do N8, cm | E4, p. 22 | 74 | confere |
| 7,71 | aço de estribo por posição, m | E4, p. 22 | 74 | confere |
| 167 | posições de estribo na viga | E4, p. 22 | 74 | confere |
| 13 × 209 | estribo da alma fechado da revisão 2, cm | E4, p. 22 | 74 | confere |
| 90° | gancho da ponta do N7 | E4, p. 22 | 74 | confere |
| 4 das 10 | barras que chegam a P2 só pela ancoragem | E4, p. 34 | 86 | confere |
| 794 | estribos da alma e do talão, kg | E4, p. 34 | 86 | confere |
| 28% | estribos da alma e do talão, fração do aço sem folga | E4, p. 34 | 86 | confere |
| 18 posições | posições de estribo a mais nas emendas | E4, p. 34 | 86 | confere |
| 11% | peças de detalhamento, fração do aço sem folga | E4, p. 34 | 86 | confere |
| 316 | peças de detalhamento, kg | E4, p. 34 | 86 | confere |
| 0,92 | razão da flexão no ELU | E4, p. 35 | 87 | confere |
| 76,36 | As exigida pelo diagrama decalado a 7,20 m do apoio, cm² | E4, p. 35 | 87 | confere |
| 78,54 | As disponível a 7,20 m do apoio (16 Ø 25), cm² | E4, p. 35 | 87 | confere |
| 0,97 | razão da cobertura do diagrama decalado | E4, p. 35 | 87 | confere |
| 0,52 | razão da biela comprimida | E4, p. 35 | 87 | confere |
| 0,99 | razão dos estribos e da fadiga dos estribos | E4, p. 35 | 87 | confere |
| 0,39 | razão da fadiga da armadura longitudinal | E4, p. 35 | 87 | confere |
| 0,32 | razão da fadiga do concreto | E4, p. 35 | 87 | confere |
| 0,49 | razão da abertura de fissuras | E4, p. 35 | 87 | confere |
| 0,19 | razão da abertura de fissuras na pele | E4, p. 35 | 87 | confere |
| 0,29 | razão da ligação mesa-alma | E4, p. 35 | 87 | confere |
| 0,94 | razão da ancoragem no apoio | E4, p. 35 | 87 | confere |
| 0,71 | razão das emendas na mesma seção | E4, p. 35 | 87 | confere |
| 0,87 | razão da armadura transversal da mesa | E4, p. 35 | 87 | confere |

## Valores derivados

Não estão impressos no memorial com essa forma. A conta parte de valores do memorial.

| Valor | O que é | Conta | Origem das parcelas | Situação |
|---|---|---|---|---|
| 7.985 | Ø 40 da longarina da equipe de 2018, kg (conta nossa) | `809.5 * 9.865` = 7986 | 809,5 m × 9,865 kg/m, folhas do detalhamento de 2018 | confere |
| 3.235 | estribos da longarina da equipe de 2018, kg (conta nossa) | `292 * 2 * 5.75 * 0.963` = 3234 | 292 posições × 2 peças × 5,75 m × 0,963 kg/m | confere |
| 1,073 | área da seção da longarina de 2018, m² | `1.073` = 1.073 | relatório da equipe de 2018, p. 11 | confere |
| 44 | comprimento da longarina de 2018, m | `8 + 28 + 8` = 44 | balanços de 8 m e vão central de 28 m | confere |
| 203 | taxa de 2018 lendo um estribo por posição, kg/m³ | `(7985 + 3235 / 2) / (1.073 * 44)` = 203.4 | conta nossa | confere |
| 238 | taxa da longarina da equipe de 2018, sem folga, com traspasses, kg/m³ (conta nossa) | `11220 / (1.073 * 44)` = 237.7 | folhas 01 e 02 do detalhamento da longarina da equipe de 2018 (drive-civil-pontes/Projetos antigos/2018); 7.985 kg de Ø 40 + 3.235 kg de estribos; seção de 1,073 m² × 44 m | confere |
| 43 | calço mais alto, cm (arredondado) | `43.3` = 43.3 | calços de 15,0 a 43,3 cm, E1 p. 6 | confere |
| 135 | gancho do N11, graus | `135` = 135 | folha 1/2, nota dos ganchos: N11 a 135° | confere |
| 3,5 | espaçamento máximo entre vigas pré-moldadas com mesas largas, m (Leonhardt, apud El Debs e Takeya, Fig. 4.11, p. 79) | `3.5` = 3.5 | apostila El Debs e Takeya, p. 79 | confere |
| 16 | espessura mínima de alma de viga pré-moldada, cm (Leonhardt, apud El Debs e Takeya, Fig. 4.11, p. 79) | `16` = 16 | apostila, p. 79 | confere |
| 20 m | vão máximo de laje maciça em tramo único (Leonhardt, apud El Debs e Takeya, p. 72) | `20` = 20 | apostila, p. 72 | confere |
| 2,30 | altura máxima pela esbeltez 10 para 23 m, m | `23 / 10` = 2.3 | Aula 1, slide 81 | confere |
| 2.000 | peso de vigas pré-moldadas de 53 m montadas por treliça, kN (Leonhardt, apud El Debs e Takeya, Anexo 8, p. 6) | `2000` = 2000 | apostila, Anexo 8 | confere |
| 63,4 | espessura média em cm: concreto de um tramo ÷ área do tabuleiro | `220.95 / 348.45 * 100` = 63.41 | 220,95 m³ e 348,45 m² (E4, Tabela 16) | confere |
| 1,62 | aℓ junto de P1, m | `161.61 / 100` = 1.616 | 161,61 cm (E4 9.2, p. 70) | confere |
| 34 | giro da dobra do N8 (180° menos o ângulo interno), graus | `180 - math.degrees(math.acos(-49.5 / 59.5))` = 33.7 | ramo inclinado 33 × 49,5 cm (59,5), ponta vertical (E4 9.4) | confere |
| 2.302.752 | 48 longarinas a R$ 47.974 | `48 * 47974` = 2.303e+06 | custo direto de uma longarina × 48 | confere |
| 725.168 | laje e transversinas, dois tabuleiros | `2 * 362584` = 7.252e+05 | estudo paramétrico, um tabuleiro × 2 | confere |
| 442.278 | montagem, dois tabuleiros | `2 * 221139` = 4.423e+05 | estudo paramétrico, um tabuleiro × 2 | confere |
| 392.236 | infraestrutura só com concreto, dois tabuleiros | `2 * 196118` = 3.922e+05 | estudo paramétrico, um tabuleiro × 2 | confere |
| 1.272.038 | infraestrutura com fôrma e aço, dois tabuleiros | `2 * 636019` = 1.272e+06 | estudo paramétrico, um tabuleiro × 2 | confere |
| 3.862.434 | ponte, custo direto, mínimo | `2 * (24 * 47974 + 362584 + 221139 + 196118)` = 3.862e+06 | longarinas calculadas + estimados | confere |
| 4.742.236 | ponte, custo direto, máximo | `2 * (24 * 47974 + 362584 + 221139 + 636019)` = 4.742e+06 | longarinas calculadas + estimados | confere |
| 5.022.709 | ponte com BDI de 30,04%, mínimo | `3862434 * 1.3004` = 5.023e+06 | BDI DNIT | confere |
| 6.166.804 | ponte com BDI de 30,04%, máximo | `4742236 * 1.3004` = 6.167e+06 | BDI DNIT | confere |
| 4.672.386 | ponte com BDI de 20,97%, mínimo | `3862434 * 1.2097` = 4.672e+06 | BDI TCU | confere |
| 5.736.683 | ponte com BDI de 20,97%, máximo | `4742236 * 1.2097` = 5.737e+06 | BDI TCU | confere |
| 1.802 | ponte com BDI, mínimo, por m² de tabuleiro | `5022709 / (2 * 92 * 15.15)` = 1802 | 2 × 92 × 15,15 m² | confere |
| 2.212 | ponte com BDI, máximo, por m² de tabuleiro | `6166804 / (2 * 92 * 15.15)` = 2212 | 2 × 92 × 15,15 m² | confere |
| 7.999,44 | salário mínimo necessário DIEESE, maio de 2026, R$/mês | `7999.44` = 7999 | DIEESE e Conab, análise mensal da cesta básica, maio de 2026 (gov.br/conab) | confere |
| 95.993 | o mesmo por ano | `7999.44 * 12` = 9.599e+04 | × 12 | confere |
| 2.399.832 | capital para viver de renda com retirada real de 4% ao ano | `7999.44 * 12 / 0.04` = 2.4e+06 | ÷ 0,04 | confere |
| 2.667 | poupança mensal para juntar 2.399.832 em 35 anos a 4% real | `2399832 * (1.04 ** (1 / 12) - 1) / ((1.04 ** (1 / 12)) ** 420 - 1)` = 2667 | série uniforme mensal, 420 meses | confere |
| 1.621 | salário mínimo de 2026, R$ | `1621` = 1621 | decreto do salário mínimo de 2026 (dado do pedido) | confere |
| 0,71% | taxa geométrica da armadura de flexão na seção composta | `88.36 / 12408 * 100` = 0.7121 | 88,36 cm² (p. 62) ÷ 12.408 cm² (p. 59) | confere |
| 1.343,2 | barras Ø 25 de flexão, kg | `882.337 + 153.349 + 137.937 + 103.260 + 66.272` = 1343 | linhas de Ø 25 da Tabela 16 (p. 83) | confere |
| 794,4 | estribos N7 e N8 nas 167 posições regulares, kg | `167 * 7.71 * 0.617` = 794.4 | 167 posições × 7,71 m (p. 74) × 0,617 kg/m (Tabela 16, p. 83); o memorial dá 794 kg (p. 86) | confere |
| 282,6 | armadura de pele, kg | `282.586` = 282.6 | Tabela 16 (p. 83) | confere |
| 144,5 | armadura superior 4 Ø 16, kg | `144.545` = 144.5 | Tabela 16 (p. 83) | confere |
| 316,3 | peças de detalhamento, kg | `134.313 + 28.259 + 56.517 + (880.058 - 167 * 7.71 * 0.617) + 11.547` = 316.3 | estribos da mesa, porta-estribos, mísula, as 18 posições a mais nas emendas e montagem (Tabela 16, p. 83); o memorial arredonda para 316 kg (p. 86) | confere |
| 47% | barras de flexão, fração do aço sem folga | `1343.155 / 2880.98 * 100` = 46.62 | Tabela 16 (p. 83) | confere |
| 10% | armadura de pele, fração do aço sem folga | `282.586 / 2880.98 * 100` = 9.809 | Tabela 16 (p. 83) | confere |
| 5% | armadura superior, fração do aço sem folga | `144.545 / 2880.98 * 100` = 5.017 | Tabela 16 (p. 83) | confere |
| 8% | aço a mais da revisão 3 sobre a revisão 2 | `(2880.98 / 2662.55 - 1) * 100` = 8.204 | O-QUE-MUDOU-REV3.md: +218,5 kg, +8,2% | confere |
| 8,2% | o mesmo, com uma casa | `(2880.98 / 2662.55 - 1) * 100` = 8.204 | O-QUE-MUDOU-REV3.md: +8,2% | confere |
| 1% | folga da fadiga dos estribos; também o custo da simetria na fala (menos de 1%) | `(1 - 84.2 / 85) * 100` = 0.9412 | 84,2 e 85 MPa (p. 65); 0,8% (p. 82) | confere |
| 2,20 | altura da seção composta, m | `220 / 100` = 2.2 | h = 220 cm (p. 58) | confere |
| 23,00 ÷ 1,95 | esbeltez da viga | `23.00 / 1.95` = 11.79 | vão e altura da viga (p. 4 e 8); resultado 11,8 | confere |
| 1.401 | Vd em P2 arredondado para a fala, kN | `1401.2` = 1401 | p. 57 | confere |
| 3.313 | aço com folga arredondado para a fala, kg | `3313.13` = 3313 | p. 83 | confere |
| 189 | taxa com folga arredondada para a fala, kg/m³ | `3313.13 / 17.4955` = 189.4 | 189,4 kg/m³ (p. 83) | confere |
| 57 | consumo por m² arredondado para a fala, kg/m² | `6 * 3313.13 / 348.45` = 57.05 | 57,0 kg/m² (p. 83) | confere |
| 84 | Δσsw em x = 19,55 m arredondado para a fala, MPa | `84.2` = 84.2 | p. 65 | confere |
| 22 | aço a mais do arranjo simétrico, arredondado para a fala, kg | `2662.55 - 2640.58` = 21.97 | 2.662,55 kg (p. 79) menos os 2.640,58 kg da revisão 1; o memorial dá 22,0 kg (p. 82) | confere |
| 39% | fadiga das barras, maior valor do vão | `67.4 / 175 * 100` = 38.51 | razão 0,39 da Tabela 19 (p. 83) | confere |
| 49% | fissuração, maior valor do vão | `0.146 / 0.3 * 100` = 48.67 | razão 0,49 da Tabela 19 (p. 83) | confere |
| 3,05 | comprimento de cada trecho sem espelho, m | `7.65 - 4.60` = 3.05 | x = 4,60 a 7,65 m (p. 76) | confere |
| 6,10 | soma dos dois trechos sem espelho, m | `(7.65 - 4.60) + (18.40 - 15.35)` = 6.1 | p. 76; mesmo valor no O-QUE-MUDOU.md da revisão 2 | confere |
| 8% | folga da flexão no ELU | `(1 - 0.92) * 100` = 8 | razão 0,92 da Tabela 19 (p. 83) | confere |
| 48% | folga da biela comprimida | `(1 - 0.52) * 100` = 48 | razão 0,52 da Tabela 19 (p. 83) | confere |
| 26% | folga dos estribos no ELU em P2 (também a parcela do concreto no custo) | `(1 - 11.69 / 15.70) * 100` = 25.54 | 11,69 e 15,70 cm²/m (p. 62) | confere |
| 925,8 | ΔM da combinação frequente em x = 18,00 m, kN·m | `2922.3 - 1996.5` = 925.8 | p. 57 | confere |
| 198,68 | braço de alavanca simplificado z = d − hf/2, cm | `211.18 - 25 / 2` = 198.7 | d = 211,18 cm (p. 61); laje de 25 cm | confere |
| 67,8 | Δσs pelo cálculo simplificado da Aula 8 (maior da varredura, x = 18,00 m), MPa | `925.8 * 100 / (198.68 * 68.73) * 10` = 67.8 | scripts/fadiga_dois_caminhos.py, com o motor da Entrega 4; Aula 8, slides 20 a 22 | confere |
| 61% | folga da fadiga das barras para 175 MPa, nos dois caminhos | `(1 - 67.8 / 175) * 100` = 61.26 | 67,8 e 67,4 MPa | confere |
| 29% | folga da fadiga das barras para 95 MPa, nos dois caminhos | `(1 - 67.8 / 95) * 100` = 28.63 | 67,8 e 67,4 MPa; 95 MPa (p. 63) | confere |
| 68% | folga da fadiga do concreto | `(1 - 0.32) * 100` = 68 | razão 0,32 da Tabela 19 (p. 83) | confere |
| 51% | folga da abertura de fissuras | `(1 - 0.49) * 100` = 51 | razão 0,49 da Tabela 19 (p. 83) | confere |
| 6% | folga da ancoragem no apoio | `(1 - 0.94) * 100` = 6 | razão 0,94 da Tabela 19 (p. 83) | confere |
| 13 verificações | linhas da tabela completa das verificações (slide de apoio) | `13` = 13 | contagem das linhas | confere |
| 1,15 | fator da folga de 15% | `1 + 0.15` = 1.15 | p. 79 | confere |
| 1.544,6 | aço Ø 25 com 15%, kg | `1343.155 * 1.15` = 1545 | Tabela 16 (p. 83); mesmo valor no resumo da folha 1/2 | confere |
| 166,2 | aço Ø 16 com 15%, kg | `144.545 * 1.15` = 166.2 | Tabela 16 (p. 83) | confere |
| 1.434,5 | aço Ø 10 com 15%, kg | `(880.058 + 282.586 + 28.259 + 56.517) * 1.15` = 1435 | Tabela 16 (p. 83); Tabela 18 (p. 85): 1.434,53 | confere |
| 167,7 | aço Ø 8 com 15%, kg | `(134.313 + 11.547) * 1.15` = 167.7 | Tabela 16 (p. 83); Tabela 18 (p. 85): 167,74 | confere |
| 5,105 | perímetro de fôrma da seção I (laterais e fundo), m | `(2 * (25 + (30**2 + 20**2) ** 0.5 + 103 + (21**2 + 40**2) ** 0.5 + 16) + 60) / 100` = 5.105 | Tabela 18 e o texto antes dela (p. 85); geometria da seção no motor | confere |
| 118,73 | área de fôrma de uma longarina, com os dois topos, m² | `5.105 * 22.96 + 2 * 0.762` = 118.7 | texto antes da Tabela 18 (p. 85) | confere |
| 13.454 | armação Ø 25, R$ | `1343.155 * 1.15 * 8.71` = 1.345e+04 | SINAPI 92766 | confere |
| 1.317 | armação Ø 16, R$ | `1316.54` = 1317 | Tabela 18 (p. 85): 1.316,54; SINAPI 92764 | confere |
| 14.489 | armação Ø 10, R$ | `1247.42 * 1.15 * 10.10` = 1.449e+04 | SINAPI 92762; Tabela 18 (p. 85): 14.488,75 | confere |
| 1.952 | armação Ø 8, R$ | `145.86 * 1.15 * 11.64` = 1952 | SINAPI 92761; Tabela 18 (p. 85): 1.952,49 | confere |
| 11.640 | concreto C40 com lançamento, R$ | `17.4955 * 665.30` = 1.164e+04 | SINAPI 34479 + 103673 | confere |
| 5.123 | fôrma, R$ | `118.73 * 43.15` = 5123 | Tabela 18 (p. 85): 5.123,20; SICRO 3106427 | confere |
| 47.974 | custo direto de uma longarina, R$ | `CUSTO_VIGA` = 4.797e+04 | Tabela 18 (p. 85): 47.974,47 | confere |
| 48 mil | custo de uma longarina arredondado para a fala, mil R$ | `CUSTO_VIGA / 1000` = 47.97 | soma das seis linhas | confere |
| 65% | aço no custo da longarina | `(1343.155 * 8.71 + 144.545 * 7.92 + 1247.42 * 10.10 + 145.86 * 11.64) * 1.15 / CUSTO_VIGA * 100` = 65.06 | linhas de armação; o memorial dá 65% (p. 85) | confere |
| 11% | fôrma no custo da longarina | `118.73 * 43.15 / CUSTO_VIGA * 100` = 10.68 | linha de fôrma | confere |
| 826 | custo das longarinas por m² de tabuleiro, R$/m² | `6 * CUSTO_VIGA / 348.45` = 826.1 | depois da Tabela 18 (p. 85): 826,08 | confere |
| 12.515 | custo das longarinas por metro de ponte, em um tabuleiro, R$/m | `6 * CUSTO_VIGA / 23.00` = 1.252e+04 | 6 longarinas ÷ 23,00 m | confere |
| 220 | custo do arranjo simétrico por longarina, R$ | `22.0 * 1.15 * 8.71` = 220.4 | 22,0 kg (p. 82) × 1,15 × SINAPI 92766 | confere |
| 84% | material no custo direto da longarina | `MATERIAL / CUSTO_VIGA * 100` = 83.86 | PRECOS.md: material por unidade de cada composição × quantidades da Tabela 18 da revisão 3 | confere |
| 16% | mão de obra no custo direto da longarina | `MAO_DE_OBRA / CUSTO_VIGA * 100` = 15.96 | PRECOS.md: mão de obra por unidade × quantidades da Tabela 18 da revisão 3 | confere |
| 58.035 | preço de uma longarina com o BDI médio, R$ | `47974.47 * 1.2097` = 5.803e+04 | BDI de 20,97% (TCU, Acórdão 2622/2013); memorial: 58.034,72 (p. 85) | confere |
| 58 mil | o mesmo, arredondado para a fala, mil R$ | `47974.47 * 1.2097 / 1000` = 58.03 |  | confere |
| 1,2097 | fator do BDI médio | `1 + 20.97 / 100` = 1.21 |  | confere |
| 45.219 | custo direto sem a 18ª barra, R$ | `45218.91` = 4.522e+04 | limite_degraus.csv, degrau b | confere |
| 45.057 | idem, com 45 cm de ancoragem, R$ | `45056.82` = 4.506e+04 | degrau c | confere |
| 44.967 | idem, com estribos mais ajustados, R$ | `44967.34` = 4.497e+04 | degrau d | confere |
| 43.995 | idem, com CIA de 1,0, R$ | `43994.54` = 4.399e+04 | degrau e | confere |
| 40.609 | teto teórico, R$ | `40609.19` = 4.061e+04 | degrau f | confere |
| 62.386 | preço de uma longarina com o BDI do DNIT, R$ | `47974.47 * 1.3004` = 6.239e+04 | memorial: 62.386,00 (p. 85) | confere |
| 62 mil | o mesmo, arredondado para a fala, mil R$ | `47974.47 * 1.3004 / 1000` = 62.39 |  | confere |
| 1.074 | longarinas por m² de tabuleiro com o BDI do DNIT, R$/m² | `826.08 * 1.3004` = 1074 | memorial: 1.074,23 (p. 85) | confere |
| 1,3004 | fator do BDI do DNIT | `1 + 30.04 / 100` = 1.3 |  | confere |
| 58.803 | degrau b com BDI de 30,04%, R$ | `45218.91 * 1.3004` = 5.88e+04 | limite_degraus.csv: 58802,67 | confere |
| 58.592 | degrau c com BDI, R$ | `45056.82 * 1.3004` = 5.859e+04 | 58591,89 | confere |
| 58.476 | degrau d com BDI, R$ | `44967.34 * 1.3004` = 5.848e+04 | 58475,53 | confere |
| 57.210 | degrau e com BDI, R$ | `43994.54 * 1.3004` = 5.721e+04 | 57210,50 | confere |
| 52.808 | teto teórico com BDI, R$ | `40609.19 * 1.3004` = 5.281e+04 | 52808,19 | confere |
| 4,9 | ponte com BDI de 30,04%, mínimo, milhões de R$ | `2 * 1870376 * 1.3004 / 1e6` = 4.864 |  | confere |
| 6,0 | ponte com BDI de 30,04%, máximo, milhões de R$ | `2 * 2310277 * 1.3004 / 1e6` = 6.009 |  | confere |
| 45 cm | ancoragem disponível no degrau c e no item 11.1 do memorial | `45` = 45 | memorial, p. 82 | confere |
| 1% | ganho dos degraus executáveis sem mexer no CIA (fala) | `(1 - 44967.34 / 45438.93) * 100` = 1.038 | 1,0% no resumo_numeros.md | confere |
| 1,09 | longarinas de um tabuleiro, milhão de R$ | `1090534 / 1e6` = 1.091 | resumo_numeros.md | confere |
| 3,7 | dois tabuleiros, custo direto mínimo, milhões de R$ | `2 * 1870376 / 1e6` = 3.741 |  | confere |
| 4,6 | dois tabuleiros, custo direto máximo, milhões de R$ | `2 * 2310277 / 1e6` = 4.621 |  | confere |
| 4,5 | ponte com BDI, mínimo, milhões de R$ | `2 * 1870376 * 1.2097 / 1e6` = 4.525 |  | confere |
| 5,6 | ponte com BDI, máximo, milhões de R$ | `2 * 2310277 * 1.2097 / 1e6` = 5.589 |  | confere |
| 24 longarinas | longarinas de um tabuleiro | `4 * 6` = 24 | 4 tramos × 6 | confere |
| 48 longarinas | longarinas da ponte, dois tabuleiros | `2 * 4 * 6` = 48 | 2 tabuleiros × 4 tramos × 6 | confere |
| 20 utilizações | reaproveitamento da fôrma metálica no custo | `20` = 20 | PRECOS.md: SICRO 3106427, 20 utilizações | confere |
| 1,50 | altura da viga na alternativa de talão maior, m | `1.50` = 1.5 | ESTUDO.md, alternativas mais baratas | confere |
| 1.658 | custo da ponte por m² no ponto adotado, arredondado, R$/m² | `1657.5` = 1658 | ESTUDO.md: 1.657,5; é o valor desenhado na superfície e no mapa | confere |
| 12,5 | estribo Ø 12,5 da alternativa | `12.5` = 12.5 | ESTUDO.md | confere |
| 984,8 | reação máxima da L1 em P2, kN | `507.1 + 477.7` = 984.8 | p. 57 | confere |
| 985 | o mesmo, arredondado para a fala | `507.1 + 477.7` = 984.8 | p. 57 | confere |
| 10,94 | compressão média no aparelho de 30 × 30 cm, MPa | `984.8 / 900 * 10` = 10.94 | aparelho de 30 × 30 cm (p. 71) | confere |
| 10,9 | o mesmo, arredondado para a fala | `984.8 / 900 * 10` = 10.94 |  | confere |
| 11 MPa | tensão admissível do neoprene | `11` = 11 | hipótese: exercício da Aula 13 | confere |
| 13 MPa | tensão admissível do neoprene em outro slide da aula | `13` = 13 | hipótese: Aula 12, tipologia dos apoios | confere |
| 0,5% | folga da compressão para 11 MPa | `(1 - 10.94 / 11) * 100` = 0.5455 |  | confere |
| 16% | folga da compressão para 13 MPa | `(1 - 10.94 / 13) * 100` = 15.85 |  | confere |
| 15 °C | variação de temperatura | `15` = 15 | hipótese: Aula 12 | confere |
| 0,62 | deslocamento lento em E1 (temperatura e retração), cm | `(15e-5 + 15e-5) * NEO['xce'] * 100` = 0.6205 | hipóteses da Aula 12 e do exercício da Aula 13; centro elástico a 20,7 m de E1 (Atividade 3) | confere |
| 20,7 | centro elástico do trecho E1-P2, a partir de E1, m | `NEO['xce']` = 20.68 | Σk·x / Σk | confere |
| 1,24 | altura mínima de elastômero, cm | `2 * 0.62` = 1.24 | h ≥ 2·aH1 (Aula 12) | confere |
| 3,6 | altura de elastômero admitida, cm | `3 * 1.2` = 3.6 | hipótese: 3 camadas de 12 mm dentro dos 5 cm do aparelho da folha | confere |
| 66% | folga da altura de elastômero | `(1 - 1.24 / 3.6) * 100` = 65.56 |  | confere |
| 450 | peso do veículo-tipo, kN | `450` = 450 | TB-450 | confere |
| 0,05 | fração da carga distribuída na frenagem | `0.05` = 0.05 | Aula 12 | confere |
| 14,35 | largura da pista, m | `15.15 - 2 * 0.40` = 14.35 | p. 3 | confere |
| 165,0 | frenagem no trecho de 46 m, kN | `max(0.3 * 450, 0.05 * 5 * 14.35 * 46)` = 165 | Aula 12; q = 5 kN/m² | confere |
| 30.600 | módulo de elasticidade dos pilares, MPa | `30600` = 3.06e+04 | hipótese: exercício da Aula 13 | confere |
| 8,9 | frenagem por aparelho em E1, kN | `NEO['fren_E1']` = 8.874 | distribuição pelas rigidezes (Aula 13) | confere |
| 15,5 | temperatura e retração por aparelho em E1, kN | `NEO['temp']['E1'] / 6` = 15.51 | kn = G·A/h = 25,0 kN/cm | confere |
| 24,4 | força horizontal por aparelho em E1, kN | `(NEO['temp']['E1'] + NEO['fren']['E1']) / 6` = 24.39 | soma | confere |
| 0,27 | distorção total em E1 | `(NEO['temp']['E1'] + NEO['fren']['E1']) / 6 / NEO['kn'] / 3.6` = 0.271 | limite 0,5 | confere |
| 46% | folga da distorção | `(1 - (NEO['temp']['E1'] + NEO['fren']['E1']) / 6 / NEO['kn'] / 3.6 / 0.5) * 100` = 45.81 |  | confere |
| 53,2 | frenagem no apoio E1 (6 aparelhos), kN | `NEO['fren']['E1']` = 53.24 | distribuição pelas rigidezes (Aula 13, Atividade 3) | confere |
| 75,1 | frenagem no apoio P1, kN | `NEO['fren']['P1']` = 75.12 | idem | confere |
| 36,6 | frenagem no apoio P2, lado de E1, kN | `NEO['fren']['P2']` = 36.63 | idem | confere |
| 93,1 | temperatura e retração em E1, kN | `NEO['temp']['E1']` = 93.08 | k·ε·|x − xce| | confere |
| 14,7 | temperatura e retração em P1, kN | `NEO['temp']['P1']` = 14.7 | idem | confere |
| 46.500 | soma das rigidezes do trecho E1-P2, kN/m (arredondada) | `sum(NEO['k'].values()) * 100` = 4.648e+04 | 15.000 + 21.200 + 10.300 | confere |
| 15.000 | rigidez de E1, kN/m | `NEO['k']['E1'] * 100` = 1.5e+04 | 6 × G·A/h | confere |
| 21.200 | rigidez de P1, kN/m | `NEO['k']['P1'] * 100` = 2.116e+04 | 12 aparelhos em série com 3 pilares 3EI/L³ | confere |
| 10.300 | rigidez de P2 no trecho, kN/m | `NEO['k']['P2'] * 100` = 1.032e+04 | 6 aparelhos em série com metade dos 3 pilares | confere |
| 32% | parcela de E1 | `NEO['k']['E1'] / sum(NEO['k'].values()) * 100` = 32.27 |  | confere |
| 46% | parcela de P1 | `NEO['k']['P1'] / sum(NEO['k'].values()) * 100` = 45.53 |  | confere |
| 22% | parcela de P2 | `NEO['k']['P2'] / sum(NEO['k'].values()) * 100` = 22.2 |  | confere |
| 78,4 | temperatura e retração em P2, kN | `NEO['temp']['P2']` = 78.38 | aparelhos em série com os pilares | confere |
| 53 | frenagem em E1, kN (arredondado) | `NEO['fren']['E1']` = 53.24 | Atividade 3 | confere |
| 75 | frenagem em P1, kN (arredondado) | `NEO['fren']['P1']` = 75.12 | Atividade 3 | confere |
| 37 | frenagem em P2, kN (arredondado) | `NEO['fren']['P2']` = 36.63 | Atividade 3 | confere |
| 93 | temperatura em E1, kN (arredondado) | `NEO['temp']['E1']` = 93.08 | Atividade 3 | confere |
| 15 kN | temperatura em P1, kN (arredondado) | `NEO['temp']['P1']` = 14.7 | Atividade 3 | confere |
| 78 | temperatura em P2, kN (arredondado) | `NEO['temp']['P2']` = 78.38 | Atividade 3 | confere |
| 90 | força longitudinal em P1, kN (arredondado) | `NEO['fren']['P1'] + NEO['temp']['P1']` = 89.83 | Atividade 3 | confere |
| 146,3 | força horizontal longitudinal em E1, kN | `NEO['fren']['E1'] + NEO['temp']['E1']` = 146.3 | soma | confere |
| 89,8 | força horizontal longitudinal em P1, kN | `NEO['fren']['P1'] + NEO['temp']['P1']` = 89.83 | soma | confere |
| 115,0 | força horizontal longitudinal em P2, kN | `NEO['fren']['P2'] + NEO['temp']['P2']` = 115 | soma | confere |
| 4,5 | vento transversal, kN/m | `1.5 * 3.0` = 4.5 | 1,5 kN/m² (NBR 7187, como na Atividade 3) em 3,0 m: viga 1,95 + laje 0,25 + barreira, estimativa | confere |
| 103,5 kN | vento por apoio interno, kN | `4.5 * 23` = 103.5 | dois meios-vãos de 11,5 m | confere |
| 41,2 | ancoragem reta necessária com 8 barras no apoio, cm | `68.84 * 23.53 / (8 * 4.909)` = 41.25 | ℓb e As,calc (p. 70 e 71); 4,909 cm² por barra (p. 78) | confere |
| 3.037,4 | aço de uma longarina com os traspasses e sem a folga, kg | `2880.98 + 156.4` = 3037 | p. 83; lista de corte da folha 1/2 e O-QUE-MUDOU-REV3.md | confere |
| 19,05 | peso próprio da longarina, kN/m | `0.762 * 25` = 19.05 | 0,762 m² × 25 kN/m³; E2 Tabela 1 (p. 22): 114,30 ÷ 6 | confere |
| 8,29 | barreiras, capa asfáltica e recapeamento por longarina, kN/m | `(10.72 + 10.33 + 28.70) / 6` = 8.292 | E2 Tabela 1 (p. 22) | confere |
| 15,78 | parcela da laje por longarina, kN/m | `94.69 / 6` = 15.78 | 94,69 kN/m (p. 22) ÷ 6 | confere |
| 34,83 | carga na viga sozinha durante a concretagem, kN/m | `0.762 * 25 + 94.69 / 6` = 34.83 | soma das duas anteriores | confere |
| 3.100 | Md da viga sozinha na concretagem, kN·m | `1.35 * 34.83 * 23 ** 2 / 8` = 3109 | γg = 1,35; ordem de grandeza | confere |
| 6.800 | momento resistente da viga isolada, kN·m | `88.36 * 43.478 * (195 - 10.25 - 88.36 * 43.478 / (0.85 * 2.8571 * 100) / 2) / 100` = 6794 | 18 Ø 25, mesa de 100 cm, C40; ordem de grandeza | confere |
| 0,5 | razão da verificação da viga sozinha | `3109 / 6794` = 0.4576 | ordem de grandeza | confere |
| 4,3 | Md da pré-laje no vão de 1,83 m, kN·m/m | `1.4 * 7.25 * 1.83 ** 2 / 8` = 4.249 | q = 7,25 kN/m² (p. 75) | confere |
| 2,6 | armadura da pré-laje, cm²/m | `425 / (43.478 * 0.94 * 4)` = 2.6 | altura útil de 4 cm; ordem de grandeza | confere |
| 34 | momento de engaste da laje sobre a L1, kN·m/m | `102.3 / 3` = 34.1 | Mxe,d = −102,3 kN·m/m sobre L2 (p. 51) e MA = MB/3 (p. 49) | confere |
| 4 cm²/m | armadura superior da laje sobre a L1 | `3410 / (43.478 * 0.9 * 21)` = 4.15 | ordem de grandeza | confere |
| 198 | 0,9h da seção composta, cm | `0.9 * 220` = 198 | h = 220 cm (p. 58); recomendação prática da Aula 9, slide 6 | confere |
| 6% | aumento da armadura de fadiga com d = 0,9h | `(209.75 / 198 - 1) * 100` = 5.934 | d = 209,750 cm (p. 60) | confere |
| 15,8 | estribo de fadiga em P2 com d = 0,9h, cm²/m | `14.89 * 209.75 / 198` = 15.77 | 14,89 cm²/m (p. 65) | confere |
| 13,2 | estribo de fadiga em x = 19,55 m com d = 0,9h, cm²/m | `12.44 * 209.75 / 198` = 13.18 | 12,44 cm²/m (p. 65) | confere |
| 14 posições | estribos a menos por viga sem o CIA | `2 * (35 - 28)` = 14 | 35 posições a c/10 em 3,43 m (folha A1) contra 28 a c/12,5 | confere |
| 67 kg | aço economizado sem o CIA | `14 * 7.71 * 0.617` = 66.6 | 7,71 m por posição e 0,617 kg/m (p. 74 e 83) | confere |
| 2% | aço economizado sem o CIA, fração | `66.6 / 2880.98 * 100` = 2.312 | p. 83 | confere |
