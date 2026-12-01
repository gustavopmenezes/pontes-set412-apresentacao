# Guia do Gustavo: todas as partes

Para apresentar qualquer slide, se o Fabio ou o João Victor faltar. Para cada slide falado: a imagem, a fala completa (igual às notas do deck), três números para saber de cor, com a página do pacote (ou o estudo paramétrico), e as perguntas prováveis.

**Áudio do ensaio:** as 16 falas narradas (voz Piper, local) estão em `apresentacao-final/public/ensaio/slide-01.mp3` a `slide-16.mp3`, e no deck aberto com `pnpm dev`, pelo ensaio do Slidev. Também em `dist/ensaio/`.

## Slide 1 · Ponte rodoviária em vigas pré-moldadas de concreto armado

<img class="mini" src="_conferencia/slide-01.png" alt="slide 1">

**Quem fala no plano A:** Fabio · tempo 0:12

**Fala:** Boa tarde. Somos o Fabio, o Gustavo e o João Victor. Nosso projeto é uma ponte de 92 metros em concreto armado, sobre o Perfil 4.

**De cor:**

- **92 m**: entre os encontros E1 e E2 (E1, p. 4 do pacote)
- **4 × 23 m**: vãos iguais (E1, p. 4)
- **30,40 m**: largura total, dois tabuleiros de 15,15 m (E1, p. 3)

**Perguntas prováveis:**

- *Quem fala o quê?* Fabio de 1 a 5, João Victor de 6 a 11, Gustavo de 12 a 16; quem termina anuncia o próximo.

## Slide 2 · Da rodovia à ponte

<img class="mini" src="_conferencia/slide-02.png" alt="slide 2">

**Quem fala no plano A:** Fabio · tempo 0:46

**Fala:** Recebemos a seção E0: três faixas e dois acostamentos, com 15,15 metros por tabuleiro. [clique] São dois tabuleiros gêmeos, um por sentido: 30,40 metros. [clique] Com o Perfil 4, vimos onde a rodovia cruza o vale. [clique] Na cheia, a água sobe de 4,65 para 8,87 e cobre 82 metros. [clique] Os encontros ficam nas estacas 0 e 92, no seco. [clique] Quatro vãos iguais de 23 metros: um só comprimento de viga e os pilares no seco. [clique] A câmera gira e entra o tráfego nos dois sentidos.

**De cor:**

- **15,15 m**: por tabuleiro, seção E0 (E1, p. 3)
- **4,65 e 8,87 m**: nível normal e de cheia; a cheia cobre 82 m (E1, p. 4)
- **4 × 23 m**: vãos, com os pilares no seco no nível normal (E1, p. 4)

**Perguntas prováveis:**

- *Por que quatro vãos de 23 m e não vãos menores?* É a divisão com os três pilares no seco no nível normal e um só comprimento de viga. Vãos menores barateiam a viga, mas acrescentam pilares, e alguns caem na água.
- *O que é o terreno prolongado?* O perfil tem 100 m levantados; fora dessa janela, o terreno segue a inclinação das bordas.

## Slide 3 · Vencendo o vão

<img class="mini" src="_conferencia/slide-03.png" alt="slide 3">

**Quem fala no plano A:** Fabio · tempo 0:08

**Fala:** Slide de passagem. Em resumo: quatro vãos de 23 metros, vigas de 1,95 metro, seis por tabuleiro.

**De cor:**

- **4 × 23 = 92 m**: vãos iguais, pilares no seco (E1, p. 4)
- **L/h = 11,8**: 23 m ÷ 1,95 m; faixa de 10 a 15 para ponte rodoviária de concreto armado (Aula 1, slide 81; apostila El Debs e Takeya, Tabela 4.2, p. 80)
- **6 a cada 2,83 m**: longarinas I sob a laje de 25 cm (E1, p. 5)

**Perguntas prováveis:**

- *De onde vem a faixa de 10 a 15?* Da tabela de esbeltez da Aula 1 (slide 81), que é a Tabela 4.2 da apostila: ponte rodoviária em viga, concreto armado, l0/h de 10 a 15; protendida, 15 a 20.

## Slide 4 · As peças de um tramo

<img class="mini" src="_conferencia/slide-04.png" alt="slide 4">

**Quem fala no plano A:** Fabio · tempo 0:28

**Fala:** Num tramo, a laje de 25 centímetros fica sobre seis longarinas I a cada 2,83 metros, com 1,95 de altura. Por cima passa o TB-450. [clique] Acima dos aparelhos, a superestrutura; abaixo, travessas, pilares, blocos e estacas. A laje é contínua sobre P1 e P3, com juntas só nos encontros e em P2.

**De cor:**

- **25 cm**: laje: pré-laje de 6 + capa de concreto de 19 (E1, p. 5)
- **TB-450**: 450 kN em 6 rodas de 75 kN, 6,0 × 3,0 m, + 5 kN/m² (E2, p. 22)
- **30 × 30 cm**: aparelhos de neoprene (E4 9.8, p. 81)

**Perguntas prováveis:**

- *O que é a pré-laje e por que vocês usaram?* Placa pré-moldada de 6 cm apoiada nas mesas das longarinas, que vence 1,83 m e serve de fôrma para os 19 cm de capa de concreto moldada no local, sem escoramento sobre a água. A fase de construção foi verificada (E4 9.6).
- *O que é superestrutura e infraestrutura?* Pela apostila (El Debs e Takeya), a superestrutura vence o vão (laje, longarinas, transversinas); o aparelho de apoio fica entre ela e a infraestrutura (travessas, pilares, blocos e estacas).
- *Por que a junta em P2 e não em P1 e P3?* As vigas são biapoiadas em todos os tramos; só a laje é contínua sobre P1 e P3. Juntas Jeene de 4 cm só em E1, P2 e E2 (E1 3.4, p. 9 a 12); por isso o CIA ficou só junto delas.

## Slide 5 · Método construtivo

<img class="mini" src="_conferencia/slide-05.png" alt="slide 5">

**Quem fala no plano A:** Fabio · tempo 0:32

**Fala:** Em tom quente, o pré-moldado: as longarinas, de 437 quilonewtons, chegam prontas e a treliça de 48 metros as lança tramo a tramo. Em tom frio, o moldado no local, que cresce na fôrma. As vigas apoiam em neoprene de 30 por 30 por 5 centímetros, sobre calços. Estimamos 22 semanas, fechando com a prova de carga. O João Victor mostra as cargas.

**De cor:**

- **437 kN**: peso de cada longarina (E1, p. 12)
- **48 m**: treliça lançadeira, apoiada no aterro de E1 e nas travessas (E1, p. 12)
- **22 semanas**: prazo estimado pelo grupo, com a produção das vigas em paralelo às fundações (hipóteses no slide)

**Perguntas prováveis:**

- *Como a viga chega ao vão?* Pela treliça lançadeira de 48 m, apoiada no aterro de E1 e nas travessas: a viga chega de carreta pelo aterro, é içada pelos dois carros, levada ao tramo e arriada sobre os aparelhos (E1 4.2, p. 12).
- *De onde vêm os prazos?* São estimativas do grupo: uma fôrma metálica com desforma diária dá as 48 vigas em cerca de 10 semanas; a treliça lança 2 a 4 vigas por dia; as etapas se sobrepõem.
- *Como é a prova de carga?* Treminhões canavieiros carregados param nos dois tabuleiros, do meio do vão até junto dos apoios, e relógios comparadores medem a flecha; depois atravessam a ponte nos dois sentidos (prova dinâmica).

## Slide 6 · Cargas e esforços na L1

<img class="mini" src="_conferencia/slide-06.png" alt="slide 6">

**Quem fala no plano A:** João Victor · tempo 0:40

**Fala:** A carga permanente de uma longarina soma 43,1 quilonewtons por metro, mais 22,4 da transversina. [clique] O TB-450 encostado na barreira é o que mais carrega a L1: 68 φ por eixo. [clique] O salto em 18 metros é o CIA, de 1,23 para 1,53. No vão, o momento de cálculo é de 7.282 quilonewtons-metro; em P2, a cortante é de 1.401.

**De cor:**

- **43,1 kN/m**: permanente por longarina: viga 19,1 + laje 15,8 + barreiras, capa e recapeamento 8,3 (E2 Tabela 1, p. 22)
- **68,0 φ kN**: por eixo do TB-450 na L1: 75 × (0,504 + 0,403) × φ (E2, p. 22 a 25)
- **7.282 kN·m e 1.401 kN**: momento de cálculo no vão e cortante em P2 (E4 Tabelas 1 e 2, p. 58)

**Perguntas prováveis:**

- *Por que o salto aos 18 m?* Ali começam os 5 m junto da junta de P2, onde vale o CIA de 1,25; o impacto passa de 1,23 para 1,53 e o momento de cálculo salta de 4.917 para 5.473 kN·m (p. 41).
- *Por que o TB-450 encostado na barreira?* É a posição transversal que mais carrega a L1 pela linha de influência de Engesser-Courbon: ordenadas 0,504 e 0,403 sob as rodas (E2, p. 24).

## Slide 7 · A fadiga dos estribos tem a menor folga

<img class="mini" src="_conferencia/slide-07.png" alt="slide 7">

**Quem fala no plano A:** João Victor · tempo 0:30

**Fala:** Todas as verificações passam. Na flexão, o cálculo pede 17 barras de 25 e adotamos 18. A fadiga das barras dá 67 megapascals pelos dois caminhos da Aula 8, com 61% de folga. O ponto mais apertado é o estribo junto de P2, a 19,55 metros: 84 megapascals para um limite de 85.

**De cor:**

- **18 Ø 25**: no meio do vão; o cálculo pede 17 (81,3 de 88,4 cm²) (E4, p. 62)
- **67,4 MPa**: fadiga das barras para 175 MPa (61% de folga) (E4, p. 65)
- **84,2 de 85 MPa**: fadiga dos estribos a 19,55 m: a menor folga, 1% (E4, p. 66)

**Perguntas prováveis:**

- *Por que a fadiga governa os estribos?* Na fadiga a parcela do concreto cai à metade e o limite do estribo é 85 MPa; o estribo de P2 passou de 11,7 para 14,9 cm²/m.
- *Por que 18 barras se 17 bastavam?* Para o arranjo ficar simétrico, com três camadas de 6 e cortes aos pares; custa 22 kg por viga, 0,8%.

## Slide 8 · Forças horizontais nos apoios

<img class="mini" src="_conferencia/slide-08.png" alt="slide 8">

**Quem fala no plano A:** João Victor · tempo 0:12

**Fala:** Na horizontal, a frenagem de 165 quilonewtons se divide pela rigidez dos apoios; o neoprene fica em 0,27 de distorção, para 0,5.

**De cor:**

- **165 kN**: frenagem do TB-450 no trecho contínuo de 46 m (Aula 12; complemento no Apêndice)
- **146, 90 e 115 kN**: força longitudinal em E1, P1 e P2 (frenagem + temperatura e retração); rigidezes 15.000, 21.200 e 10.300 kN/m, parcelas de 32, 46 e 22% (rigidezes da Aula 13 e da Atividade 3)
- **20,7 m**: centro elástico do trecho E1-P2, a partir de E1; distorção do neoprene 0,27 de 0,5 (Atividade 3; Aulas 12 e 13)

**Perguntas prováveis:**

- *Como a força se divide entre os apoios?* Pela rigidez de cada apoio: o neoprene (G·A/h = 25 kN/cm por aparelho) em série com os pilares (3EI/L³). A frenagem de 165 kN se divide em 32, 46 e 22% (53 + 75 + 37). Temperatura e retração deslocam o tabuleiro a partir do centro elástico, a 20,7 m de E1: as forças se equilibram (93 = 15 + 78) e, em cada apoio, somam-se à frenagem no sentido desfavorável.
- *E o vento?* Estimativa: 1,5 kN/m² em 3,0 m de altura exposta (viga, laje e barreira), 4,5 kN/m, cerca de 104 kN por apoio interno, dividido entre os aparelhos.

## Slide 9 · A forma da longarina

<img class="mini" src="_conferencia/slide-09.png" alt="slide 9">

**Quem fala no plano A:** João Victor · tempo 0:30

**Fala:** A forma da viga: mesa de 100 por 16, alma de 20 e talão de 60 por 25. Primeiro a armadura: barras de 25 no talão, estribos, pele e mesa. [clique] A fôrma é metálica, uma só, para as 48 longarinas: 119 metros quadrados por viga. [clique] Concretagem, [clique] desforma, [clique] e a viga de 23 metros e 195 centímetros.

**De cor:**

- **23 m**: viga pré-moldada de 22,96 m para o vão de cálculo de 23,00 m entre eixos (E4 9.8, p. 81)
- **100 × 16 e 60 × 25 cm**: mesa e talão; alma de 20 cm; altura de 195 cm (E4 9.8, p. 81)
- **119 m²**: fôrma metálica por viga, 20 utilizações (SICRO) (E4, p. 85)

**Perguntas prováveis:**

- *Por que 23 m se a viga tem 22,96?* A peça pré-moldada tem 22,96 m (E4 9.8); o vão de cálculo é de 23,00 m entre eixos dos apoios. Na fala arredondamos para 23 m.
- *Por que as transversinas estão tracejadas?* São moldadas no local, como a laje; não fazem parte da peça pré-moldada.

## Slide 10 · Detalhamento: estribos

<img class="mini" src="_conferencia/slide-10.png" alt="slide 10">

**Quem fala no plano A:** João Victor · tempo 0:09

**Fala:** Os estribos: o N7 em J, o N8 pela mísula, com a dobra de 146 graus, e o N11 da mesa.

**De cor:**

- **146°**: ângulo interno da dobra do N8, entre o ramo inclinado e a ponta; a barra gira 34° (E4 9.4, p. 74; folha 1/2)
- **269 e 233 cm**: comprimentos de corte do N7 e do N8 (E4 9.4, p. 74 e 75)
- **135°**: ganchos do N11, estribo da mesa, Ø 8 c/15 (folha 1/2, nota dos ganchos)

**Perguntas prováveis:**

- *Por que 146° e não 135° ou 136°?* O ângulo acompanha a inclinação da mísula: a ponta sobe na vertical, junto do ramo do N7, e o ramo inclinado é paralelo à mísula (33 × 49,5 cm). Na referência da Aula 12, com outra mísula, dá 136°.

## Slide 11 · Detalhamento: armadura

<img class="mini" src="_conferencia/slide-11.png" alt="slide 11">

**Quem fala no plano A:** João Victor · tempo 0:27

**Fala:** Na armação corrigida, o estribo da alma é aberto: duas barras em J, com as pontas entrando 17,5 centímetros na laje. O do talão acompanha a mísula, com ganchos de 146 graus. Nos cortes, são 18 barras de 25 no meio do vão, 16 em B-B e 10 no apoio. O Gustavo mostra as taxas e o custo.

**De cor:**

- **17,5 cm**: ponta do estribo da alma (N7) dentro da laje (E4 9.4, p. 74)
- **146°**: ganchos do estribo do talão (N8), que acompanha a mísula (E4 9.4, p. 74)
- **18, 16 e 10 Ø 25**: barras no meio do vão, em B-B e no apoio (E4, p. 62)

**Perguntas prováveis:**

- *Como é o estribo?* Duas barras em J por posição na alma, com as pontas entrando 17,5 cm na laje, como na referência da Aula 12; o do talão acompanha a mísula.
- *Mudou algum cálculo?* Nenhuma verificação mudou: os dois ramos na alma continuam nas mesmas posições.

## Slide 12 · Quanto aço e concreto usamos

<img class="mini" src="_conferencia/slide-12.png" alt="slide 12">

**Quem fala no plano A:** Gustavo · tempo 0:26

**Fala:** Uma longarina leva 3.313 quilos de aço com a folga de 15%: 189 quilos por metro cúbico. A espessura média é de 63,4 centímetros, e são 57 quilos por metro quadrado. Na mesma base dos outros projetos, sem folga, a L1 fica em 174, abaixo dos 315 do Viaduto 1.

**De cor:**

- **189 kg/m³**: taxa com 15% de folga (3.313 kg ÷ 17,5 m³) (E4 item 10, p. 83)
- **63,4 cm**: espessura média: 221 m³ de um tramo ÷ 15,15 × 23 m (E4 item 10, p. 83)
- **57 kg/m²**: aço das longarinas por m² de tabuleiro (E4 item 10, p. 83)

**Perguntas prováveis:**

- *Isso é muito ou pouco?* Na mesma base (sem folga, com traspasses), a L1 tem 174 kg/m³: acima das equipes de 2019 (136) e 2020 (129, contínua), abaixo do Viaduto 1 (315), Tabela 17. Protendidas de 20 m têm 80 a 130 kg/m³ de passiva (Coelho, 2023). Para espessura média e kg/m² não há índice nas aulas.
- *Quanto daria sem a folga?* 165 kg/m³ sem folga nem traspasses; 174 sem folga e com traspasses (p. 86).

## Slide 13 · Quanto custa uma longarina

<img class="mini" src="_conferencia/slide-13.png" alt="slide 13">

**Quem fala no plano A:** Gustavo · tempo 0:26

**Fala:** Pelo SINAPI de outubro, uma longarina custa cerca de 48 mil reais de custo direto, e 65% disso é aço. São 826 reais por metro quadrado. [clique] Com o BDI do DNIT, de 30%, chega a 62 mil; com o do TCU, 58 mil.

**De cor:**

- **R$ 48 mil**: custo direto de uma longarina, SINAPI de 10/2026 (E4 Tabela 18, p. 85)
- **65%**: parcela do aço no custo (E4, p. 85)
- **R$ 62 mil**: com o BDI do DNIT de 30% (R$ 58 mil com o do TCU, 21%) (E4, p. 85)

**Perguntas prováveis:**

- *O que entra no custo?* A fabricação da longarina no canteiro: aço, concreto e fôrma. Transporte, içamento, laje e infraestrutura estão no custo da ponte, slide 16.
- *De onde vem o BDI?* DNIT (SICRO), obras de arte especiais de médio porte, 30,04%; a média do TCU, 20,97%, vem do Acórdão 2622/2013.

## Slide 14 · O que muda com outro vão ou outra altura

<img class="mini" src="_conferencia/slide-14.png" alt="slide 14">

**Quem fala no plano A:** Gustavo · tempo 0:30

**Fala:** A solução poderia ser melhor? Na concepção, não. Cada altura de viga dá uma curva: vão maior deixa a viga mais cara, mas tira pilares, blocos e estacas, e o custo por metro quadrado cai até 23 metros. [clique] Na superfície, acima disso a viga não passa. O ponto viável mais baixo é o nosso, 1.658 reais por metro quadrado.

**De cor:**

- **R$ 1.658 por m²**: custo direto da ponte no adotado, com a infraestrutura estimada (estudo paramétrico, ESTUDO.md)
- **23 m e 1,95 m**: vão e altura do ponto viável mais barato (estudo paramétrico)
- **8,1%**: o que a superestrutura economizaria com 5 vãos, com dois pilares na água (ESTUDO.md)

**Perguntas prováveis:**

- *Por que o custo por m² cai quando o vão aumenta?* A viga fica mais cara, mas há menos pilares, blocos e estacas, que pesam mais; a soma cai até 23 m, e com vãos maiores nenhuma viga da seção passa.
- *Por que só esses vãos?* São as divisões inteiras dos 92 m, de 2 a 8 vãos; com 46 m nada passa.

## Slide 15 · Quanto dá para economizar em aço

<img class="mini" src="_conferencia/slide-15.png" alt="slide 15">

**Quem fala no plano A:** Gustavo · tempo 0:26

**Fala:** São duas conclusões. Na concepção, o adotado é o ponto viável mais barato. No detalhamento, com a mesma geometria, tiramos 1% do aço; 3,2% se o CIA da viga fosse 1,0. O teto teórico, de 10,6%, usa a armadura igual à necessária.

**De cor:**

- **1,0%**: economia sem a 18ª barra, com 45 cm de ancoragem e estribos ajustados (ESTUDO.md)
- **3,2%**: com CIA 1,0 na viga; no projeto a junta de P2 mantém o CIA (ESTUDO.md)
- **174 contra 315 kg/m³**: L1 contra o Viaduto 1, na mesma base (sem folga, com traspasses) (E4, p. 86)

**Perguntas prováveis:**

- *As duas conclusões se contradizem?* Não: na concepção (vão, altura, número de vigas) o adotado é o ponto viável mais barato; no detalhamento, com a mesma geometria, ainda dá para tirar cerca de 1% do aço. O teto de 10,6% usa a armadura exatamente igual à necessária, sem barras comerciais.
- *Os 3,2% valem para a viga apresentada?* Exigem recalcular com CIA de 1,0 na viga e refazer as emendas; no projeto mantivemos 1,25 junto da junta.

## Slide 16 · Quanto custa a ponte

<img class="mini" src="_conferencia/slide-16.png" alt="slide 16">

**Quem fala no plano A:** Gustavo · tempo 0:22

**Fala:** Somando as longarinas calculadas e o resto estimado, a ponte custa de 5 a 6 milhões de reais com o BDI do DNIT, entre 1,8 e 2,2 mil reais por metro quadrado, em cerca de 5 meses de obra. Para dar escala: é o capital para duas a três famílias viverem de renda no padrão do DIEESE. Obrigado.

**De cor:**

- **R$ 5,0 a 6,2 milhões**: a ponte com BDI de 30% (DNIT); R$ 3,9 a 4,7 milhões de custo direto (longarinas calculadas + estimados do estudo)
- **R$ 1,8 a 2,2 mil**: por m² de tabuleiro, com BDI (2 × 92 × 15,15 m²)
- **2 a 3 famílias**: capital para viver de renda no padrão DIEESE, cerca de R$ 2,4 milhões por família (DIEESE, maio de 2026; retirada real de 4% ao ano)

**Perguntas prováveis:**

- *O que é calculado e o que é estimado?* Calculadas: as 48 longarinas (R$ 48 mil cada). Estimados pelo estudo paramétrico, com volumes da Entrega 1 e preços SINAPI e SICRO: laje e transversinas, montagem e infraestrutura (sem ou com aço). Aço da laje, barreiras, pavimento, encontros e aterros não entram na conta.
- *De onde vem a comparação com as famílias?* Salário mínimo necessário do DIEESE em maio de 2026, R$ 7.999,44 por mês para família de 4 (R$ 96 mil por ano); com retirada real de 4% ao ano, cerca de R$ 2,4 milhões por família. Só cerca de 1% dos adultos brasileiros tem patrimônio acima de R$ 2 milhões (UBS); juntar R$ 2,4 milhões em 35 anos a 4% real pede cerca de R$ 2,7 mil por mês.

## Plano B: se faltar alguém

Tempos do slides.md: slides 1 a 5 somam 2:06, 6 a 11 somam 2:28, 12 a 16 somam 2:10; 1 a 7 somam 3:16 e 8 a 16 somam 3:28.

| Situação | Divisão | Tempos | Troca |
|---|---|---|---|
| Falta o João Victor | Fabio 1 a 7; Gustavo 8 a 16 | 3:16 e 3:28 | no fim do slide 7, o Fabio diz "o Gustavo mostra as forças horizontais e os desenhos"; no slide 11, cortar "O Gustavo mostra as taxas e o custo" |
| Falta o Fabio | Gustavo 1 a 7; João Victor 8 a 16 | 3:16 e 3:28 | no slide 5, cortar "O João Victor mostra as cargas"; no fim do slide 7, "o João Victor mostra as forças horizontais"; no slide 11, o João Victor corta "O Gustavo mostra as taxas e o custo" |
| Faltam os dois | Gustavo 1 a 16 | 6:44 | sem trocas; cortar as frases de passagem dos slides 5 e 11 |

Quem assume mais slides lê antes a página daquele slide neste guia e ouve o áudio do ensaio.
