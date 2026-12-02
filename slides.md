---
theme: none
title: Pontes de Concreto · Perfil 4 / Seção E0
titleTemplate: "%s"
info: Apresentação final do trabalho prático de SET 412 Pontes de Concreto (EESC-USP, 2026/2). Grupo Fabio, Gustavo e João Victor.
author: Fabio Camargo Rodrigues, Gustavo Paixão Menezes e João Victor dos Santos Mendonça
favicon: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%231f2a37'/%3E%3Cpath d='M8 26h48M14 26v22M32 26v22M50 26v22' fill='none' stroke='%23faf9f6' stroke-width='5' stroke-linecap='round'/%3E%3C/svg%3E"
lang: pt-BR
seoMeta:
  ogTitle: Pontes de Concreto · Perfil 4 / Seção E0
  ogDescription: "Apresentação final de SET 412 (EESC-USP, 2026/2): ponte de 92 m em 4 vãos de 23 m, vigas pré-moldadas de concreto armado."
  ogImage: https://gustavopmenezes.github.io/pontes-set412-apresentacao/og.jpg
  ogUrl: https://gustavopmenezes.github.io/pontes-set412-apresentacao/
  twitterCard: summary_large_image
  twitterImage: https://gustavopmenezes.github.io/pontes-set412-apresentacao/og.jpg
htmlAttrs:
  lang: pt-BR
canvasWidth: 980
aspectRatio: 16/9
colorSchema: light
routerMode: hash
transition: fade
selectable: true
drawings:
  enabled: false
presenter: dev
record: false
download: false
fonts:
  provider: none
  sans: Source Sans 3
  mono: Consolas
defaults:
  layout: padrao
layout: capa
olho: SET 412 Pontes de Concreto · EESC-USP · 2026/2 · Perfil 4, Seção E0
titulo: Ponte rodoviária em vigas pré-moldadas de concreto armado
quem: Fabio
tempo: 12
---

<div class="capa-linha">
  <div class="capa-nums"><b>92 m</b> em 4 vãos de 23 m · 6 longarinas I por tabuleiro · concreto armado</div>
  <div class="capa-nomes">Fabio Camargo Rodrigues · Gustavo Paixão Menezes · João Victor dos Santos Mendonça</div>
</div>

<!--
[Fabio · 0:12 · acumulado 0:12]

**Quem fala: Fabio** · tempo 0:12 · acumulado 0:12

Boa tarde. Somos o Fabio, o Gustavo e o João Victor. Nosso projeto é uma ponte de 92 metros em concreto armado, sobre o Perfil 4.

**Deixa:** continua o Fabio. Ao dizer "sobre o Perfil 4", avance para a abertura.
-->

---
olho: 1 · Dados do problema
title: Da rodovia à ponte
titulos: ["Seção E0", "Seção E0", "Perfil 4"]
quem: Fabio
tempo: 46
clicks: 6
mostrar: "seção, tabuleiros, perfil, cheia, encontros e vãos; no último clique, a câmera gira e o tráfego entra"
---

<div class="g" style="grid-template-rows: minmax(0,1fr); align-items: center;">
  <div style="width:920px; height:400px;"><Abertura /></div>
</div>

<!--
[Fabio · 0:46 · acumulado 0:58]

**Quem fala: Fabio** · tempo 0:46 · acumulado 0:58

Recebemos a seção E0: três faixas e dois acostamentos, com 15,15 metros por tabuleiro. [clique] São dois tabuleiros gêmeos, um por sentido: 30,40 metros. [clique] Com o Perfil 4, vimos onde a rodovia cruza o vale. [clique] Na cheia, a água sobe de 4,65 para 8,87 e cobre 82 metros. [clique] Os encontros ficam nas estacas 0 e 92, no seco. [clique] Quatro vãos iguais de 23 metros: um só comprimento de viga e os pilares no seco. [clique] A câmera gira e entra o tráfego nos dois sentidos.

**Deixa:** continua o Fabio. São seis cliques, um a cada marca. No último passo, deixe a câmera terminar o giro e mostre os carros antes de passar para a vista explodida.
-->

---
olho: 2 · Concepção
title: Vencendo o vão
quem: Fabio
tempo: 8
mostrar: "de passagem: o corte de lado e a seção, com os quatro números da concepção"
---

<div class="g s3" style="grid-template-columns: 540px minmax(0,1fr); grid-template-rows: minmax(0,1fr) minmax(0,1fr); gap: 6px 18px;">
  <div class="fig"><img src="/img/s3-longitudinal.png" alt="Vista de lado da ponte sobre o Perfil 4, com os vãos e as juntas"></div>
  <div class="nums" style="grid-row: 1 / span 2; grid-column: 2; grid-template-columns: 1fr; align-content: space-between; gap: 7px;">
    <div class="n"><div class="v">4 × 23 = 92 m</div><div class="r">pilares no seco, uma só viga; em viga, pois laje maciça só vai a 20 m (Leonhardt, p. 72)</div></div>
    <div class="n"><div class="v">1,95 m de altura</div><div class="r">L/h = 11,8: faixa de 10 a 15 (Aula 1; apostila, Tabela 4.2)</div></div>
    <div class="n"><div class="v">6 a cada 2,83 m</div><div class="r">alma de 20 cm; Leonhardt: 2 a 3,5 m e alma de 16 a 20 cm (apud El Debs e Takeya, p. 79)</div></div>
    <div class="n"><div class="v">3 transversinas</div><div class="r">por tramo: nos apoios e no meio do vão</div></div>
    <div class="n"><div class="v">juntas em E1, P2, E2</div><div class="r">laje contínua sobre P1 e P3; vigas biapoiadas</div></div>
  </div>
  <div style="display:grid; grid-row: 2; grid-column: 1; grid-template-columns: 1fr 1fr; gap: 10px; align-items: stretch; min-height: 0; height: 100%;">
    <div class="fig"><img src="/img/s3-secao.png" alt="Corte transversal de um tabuleiro no meio do vão"></div>
    <div class="fig"><img src="/img/fig05_planta.png" alt="Planta da ponte: E1, P1, P2, P3 e E2, juntas em E1, P2 e E2, laje contínua sobre P1 e P3"></div>
  </div>
</div>

<!--
[Fabio · 0:08 · acumulado 1:06]

**Quem fala: Fabio** · tempo 0:08 · acumulado 1:06

Slide de passagem. Em resumo: quatro vãos de 23 metros, vigas de 1,95 metro, seis por tabuleiro.

**Deixa:** continua o Fabio. Slide de passagem: mostre e siga. Ao dizer "seis por tabuleiro", avance para as peças.
-->

---
olho: 2 · Seção e sistema estrutural
title: As peças de um tramo
quem: Fabio
tempo: 28
clicks: 1
anim: 12
mostrar: "os cartões das peças e o TB-450 passando; no clique, as peças se separando, com as chaves de superestrutura e infraestrutura"
---

<div class="g s3" style="grid-template-columns: 350px 34px minmax(0,1fr); gap: 8px;">
  <div class="cartoes-pecas">
    <div class="grupo">
      <div class="cp"><div class="v">25 cm</div><div class="r">laje: pré-laje 6 + capa de concreto 19</div></div>
      <div class="cp"><div class="v">6 × I</div><div class="r">L1 a L6 a cada 2,83 m; h 1,95 m</div></div>
      <div class="cp"><div class="v">3 × 40 × 170</div><div class="r">transversinas por tramo (cm)</div></div>
      <div class="cp"><div class="v">4 cm</div><div class="r">juntas em E1, P2 e E2</div></div>
    </div>
    <div class="grupo">
      <div class="cp"><div class="v">30 × 30 cm</div><div class="r">aparelhos de neoprene</div></div>
      <div class="cp"><div class="v">100 × 160</div><div class="r">travessas (cm)</div></div>
      <div class="cp"><div class="v">Ø 100 / Ø 80</div><div class="r">pilares e estacas (cm)</div></div>
      <div class="cp tb"><div class="v">TB-450</div><div class="r">6 rodas de 75 kN em 6,0 × 3,0 m, + 5 kN/m²</div></div>
    </div>
  </div>
  <div class="chaves" v-click="1">
    <div class="chave" style="flex: 0 0 41%;"><span>superestrutura</span></div>
    <div class="chave" style="flex: 0 0 52%;"><span>apoios e infraestrutura</span></div>
  </div>
  <div style="width:100%; height:100%; min-height:0;"><Ponte3D explodida /></div>
</div>

<!--
[Fabio · 0:28 · acumulado 1:34]

**Quem fala: Fabio** · tempo 0:28 · acumulado 1:34

Num tramo, a laje de 25 centímetros fica sobre seis longarinas I a cada 2,83 metros, com 1,95 de altura. Por cima passa o TB-450. [clique] Acima dos aparelhos, a superestrutura; abaixo, travessas, pilares, blocos e estacas. A laje é contínua sobre P1 e P3, com juntas só nos encontros e em P2.

**Deixa:** continua o Fabio. Há um clique, que separa as peças. Ao dizer "nos encontros e em P2", avance para o método construtivo.
-->

---
olho: 3 · Etapas da obra
title: Método construtivo
quem: Fabio
tempo: 32
anim: 33
mostrar: "a montagem em laço; os cartões acompanham a etapa; em tom quente o pré-moldado, em tom frio o moldado no local"
---

<MetodoConstrutivo />

<!--
[Fabio · 0:32 · acumulado 2:06]

**Quem fala: Fabio** · tempo 0:32 · acumulado 2:06

Em tom quente, o pré-moldado: as longarinas, de 437 quilonewtons, chegam prontas e a treliça de 48 metros as lança tramo a tramo. Em tom frio, o moldado no local, que cresce na fôrma. As vigas apoiam em neoprene de 30 por 30 por 5 centímetros, sobre calços. Estimamos 22 semanas, fechando com a prova de carga. O João Victor mostra as cargas.

**Deixa:** passa para o João Victor. Ao ouvir "mostra as cargas", o João Victor avança o slide e começa.
-->

---
olho: 4 · Trem-tipo e envoltórias
title: Cargas e esforços na L1
quem: João Victor
tempo: 40
clicks: 2
anim: 3
mostrar: "as contas da carga permanente; no 1º clique, o TB-450 na pista (planta e vista) e o trem-tipo; no 2º, as envoltórias se desenhando"
---

<div class="s5">
  <div v-click-hide="1" class="s5-a col" style="justify-content: space-evenly; align-items: center;">
    <div class="tit2">Carga permanente por longarina (o tabuleiro dividido pelas 6 vigas)</div>
    <table class="tab cargas grande">
      <tbody>
        <tr><td>viga</td><td><K f="0{,}762 \times 25" /></td><td class="d">19,1 kN/m</td></tr>
        <tr><td>laje de 25 cm</td><td><K f="0{,}25 \times 15{,}15 \times 25 \div 6" /></td><td class="d">15,8 kN/m</td></tr>
        <tr><td>barreiras, capa asfáltica e recapeamento</td><td><K f="(10{,}72 + 10{,}33 + 28{,}70) \div 6" /></td><td class="d">8,3 kN/m</td></tr>
        <tr class="gov"><td>g, carga distribuída</td><td><K f="258{,}74 \div 6" /></td><td class="d">43,1 kN/m</td></tr>
        <tr><td>transversina do meio, concentrada</td><td><K f="2{,}63 \times 1{,}70 \times 0{,}40 \times 25 \div 2" /></td><td class="d">22,4 kN</td></tr>
      </tbody>
    </table>
  </div>
  <div v-click="[1, 2]" class="s5-b g" style="grid-template-columns: 509px 380px; justify-content: space-between;">
    <div class="col" style="justify-content: center;"><img src="/img/s-tb450-planta.png" style="width: 509px;" alt="Planta do tabuleiro com as 3 faixas, os acostamentos e o TB-450 junto da barreira do lado da L1, com as cotas do veículo"></div>
    <div class="col" style="justify-content: space-between;">
      <img src="/img/s-tb450-vista.png" style="width: 380px;" alt="Vista lateral do TB-450 com os 3 eixos a 1,5 m e a multidão">
      <img src="/img/s-e2-trem-tipo.png" style="width: 380px;" alt="Trem-tipo completo e simplificado da longarina L1">
      <div class="mini">1ª roda a 0,50 m da barreira: <K f="Q = 75\,(0{,}504 + 0{,}403)\,\varphi = 68{,}0\,\varphi" /> kN por eixo</div>
    </div>
  </div>
  <div v-click="2" class="s5-env">
    <div class="g" style="grid-template-columns: 450px 450px; justify-content: space-between; align-items: center;">
      <div class="env"><img src="/img/s-e3-envM-base.png" alt="Envoltória de momento fletor da L1"><img class="linhas" src="/img/s-e3-envM-linhas.png" alt=""></div>
      <div class="env"><img src="/img/s-e3-envV-base.png" alt="Envoltória de força cortante da L1"><img class="linhas" src="/img/s-e3-envV-linhas.png" alt=""></div>
    </div>
    <div class="nums" style="grid-template-columns: repeat(4, 1fr);">
      <div class="n"><div class="v">1,23</div><div class="r">impacto <K f="\varphi" /> no vão</div></div>
      <div class="n"><div class="v">1,53</div><div class="r">com CIA*, junto de P2</div></div>
      <div class="n"><div class="v">7.282 <small>kN·m</small></div><div class="r">de cálculo, no vão</div></div>
      <div class="n"><div class="v">1.401 <small>kN</small></div><div class="r">de cálculo, em P2</div></div>
    </div>
    <p class="mini">Faixa cinza: nos 5 m junto da junta de P2 entra o CIA de 1,25*; em x = 18 m o <K f="\varphi" /> passa de 1,23 para 1,53 e o <K f="M_d" /> salta de 4.917 para 5.473 kN·m. Gráficos: envoltórias características, <K f="g + \varphi\,q" />. <b>* Pela NBR 7188:2024 (item 5.1.3.3) o CIA vale só para lajes e transversinas; na longarina seria 1,0. Mantivemos 1,25 das E2 e E3, a favor da segurança (com 1,0: −3,2% no custo da viga, slide 15).</b></p>
  </div>
</div>

<!--
[João Victor · 0:40 · acumulado 2:46]

**Quem fala: João Victor** · tempo 0:40 · acumulado 2:46

A carga permanente de uma longarina soma 43,1 quilonewtons por metro, mais 22,4 da transversina. [clique] O TB-450 encostado na barreira é o que mais carrega a L1: 68 φ por eixo. [clique] O salto em 18 metros é o CIA, de 1,23 para 1,53. No vão, o momento de cálculo é de 7.282 quilonewtons-metro; em P2, a cortante é de 1.401.

**Deixa:** continua o João Victor. Há dois cliques. Ao dizer "1.401", avance para a tabela das verificações.
-->

---
olho: 5 · Resultados das verificações
title: A fadiga dos estribos tem a menor folga
quem: João Victor
tempo: 30
mostrar: "a coluna das fórmulas e a da folga; as duas linhas da fadiga das barras; por último a linha em negrito dos estribos"
---

<div class="g" style="grid-template-rows: auto auto; align-content: center; gap: 10px;">
  <table class="tab fm">
    <thead><tr><th>Verificação da longarina L1</th><th>Fórmula usada</th><th class="d">Valor</th><th class="d">Limite</th><th class="d">Folga</th><th style="width:64px;">Uso</th></tr></thead>
    <tbody>
      <tr><td>Flexão no ELU</td><td><K f="A_s = M_d/(f_{yd}\,z)" /></td><td class="d">81,3 cm²</td><td class="d">88,4 cm²</td><td class="d">8%</td><td><div class="barra"><i style="width:92%"></i></div></td></tr>
      <tr><td>Biela comprimida</td><td><K f="V_{Rd2} = 0{,}27\,\alpha_{v2}\,f_{cd}\,b_w\,d" /></td><td class="d">1.401 kN</td><td class="d">2.718 kN</td><td class="d">48%</td><td><div class="barra"><i style="width:52%"></i></div></td></tr>
      <tr><td>Estribos no ELU, em P2</td><td><K f="A_{sw}/s = (V_d - V_{c0})/(0{,}9\,d\,f_{ywd})" /></td><td class="d">11,7 cm²/m</td><td class="d">15,7 cm²/m</td><td class="d">26%</td><td><div class="barra"><i style="width:74%"></i></div></td></tr>
      <tr><td>Fadiga das barras, Aula 8</td><td><K f="\Delta\sigma_s = \Delta M/(z\,A_s)" /> e estádio II</td><td class="d">67,8 e 67,4 MPa</td><td class="d">175 MPa</td><td class="d">61%</td><td><div class="barra"><i style="width:39%"></i></div></td></tr>
      <tr><td>Fadiga do concreto</td><td><K f="\eta_c\,\gamma_f\,\sigma_{c2} \le 0{,}45\,f_{cd}" /></td><td class="d">4,14 MPa</td><td class="d">12,9 MPa</td><td class="d">68%</td><td><div class="barra"><i style="width:32%"></i></div></td></tr>
      <tr class="gov"><td>Fadiga dos estribos, a 19,55 m</td><td><K f="\Delta\sigma_{sw} = \Delta V/(0{,}9\,d\,A_{sw}/s)" /></td><td class="d">84,2 MPa</td><td class="d">85 MPa</td><td class="d">1%</td><td><div class="barra"><i style="width:99%"></i></div></td></tr>
      <tr><td>Abertura de fissuras (ELS-W), a 18 m</td><td><K f="w_k = \min(w_1;\,w_2)" /></td><td class="d">0,146 mm</td><td class="d">0,3 mm</td><td class="d">51%</td><td><div class="barra"><i style="width:49%"></i></div></td></tr>
      <tr><td>Ancoragem no apoio</td><td><K f="\ell_{b,nec} = \alpha\,\ell_b\,A_{s,calc}/A_{s,ef}" /></td><td class="d">33,0 cm</td><td class="d">35,0 cm</td><td class="d">6%</td><td><div class="barra"><i style="width:94%"></i></div></td></tr>
    </tbody>
  </table>
  <div class="evita">
    <div class="evita-tit">O que os critérios mais justos evitam</div>
    <ul>
      <li><b>Fadiga dos estribos, 84 de 85 MPa:</b> fissuras inclinadas junto de P2 crescendo a cada caminhão até romper o estribo na dobra (NBR 6118, item 23.5).</li>
      <li><b>Ancoragem, 33 de 35 cm:</b> barras escorregando na ponta da viga, sobre o aparelho (NBR 6118, item 9.4).</li>
      <li><b>Flexão, 18 Ø 25 (o cálculo pede 17):</b> fissuras de flexão abertas e flecha maior no meio do vão.</li>
    </ul>
  </div>
</div>

<!--
[João Victor · 0:30 · acumulado 3:16]

**Quem fala: João Victor** · tempo 0:30 · acumulado 3:16

Todas as verificações passam. Na flexão, o cálculo pede 17 barras de 25 e adotamos 18. A fadiga das barras dá 67 megapascals pelos dois caminhos da Aula 8, com 61% de folga. O ponto mais apertado é o estribo junto de P2, a 19,55 metros: 84 megapascals para um limite de 85.

**Deixa:** continua o João Victor. Ao dizer "um limite de 85", avance para as forças horizontais.
-->

---
olho: 5 · Resultados das verificações
title: Forças horizontais nos apoios
quem: João Victor
tempo: 12
mostrar: "de passagem: a rigidez e a parcela de cada apoio, o centro elástico e as duas verificações do neoprene"
---

<div class="g s-horiz-g" style="grid-template-rows: 280px auto auto auto; align-content: space-between; gap: 2px;">
  <div class="fig"><img src="/img/s-horiz.png" alt="Trecho contínuo E1-P1-P2 com a frenagem de 165 kN, o centro elástico a 20,7 m de E1 e a força em cada apoio: E1 146 kN, P1 90 kN, P2 115 kN"></div>
  <table class="tab fm">
    <thead><tr><th>Apoio do trecho E1-P2</th><th class="d">Rigidez <K f="k" /></th><th class="d">Parcela</th><th class="d">Frenagem</th><th class="d">Temperatura</th><th class="d">Total</th><th class="d">Neoprene</th></tr></thead>
    <tbody>
      <tr><td>E1: 6 aparelhos</td><td class="d">15.000 kN/m</td><td class="d">32%</td><td class="d">53 kN</td><td class="d">93 kN</td><td class="d">146 kN</td><td class="d"><K f="\gamma" /> = 0,27 de 0,5</td></tr>
      <tr><td>P1: 12 aparelhos + 3 pilares</td><td class="d">21.200 kN/m</td><td class="d">46%</td><td class="d">75 kN</td><td class="d">15 kN</td><td class="d">90 kN</td><td class="d"></td></tr>
      <tr><td>P2: 6 aparelhos + 3 pilares</td><td class="d">10.300 kN/m</td><td class="d">22%</td><td class="d">37 kN</td><td class="d">78 kN</td><td class="d">115 kN</td><td class="d">σ = 10,9 de 11 MPa</td></tr>
    </tbody>
  </table>
  <div class="xce"><K f="x_{CE} = \sum k_i\,x_i \,/\, \sum k_i = (15.000 \cdot 0 + 21.200 \cdot 23 + 10.300 \cdot 46) \,/\, 46.500 = 20{,}7\ \text{m}" /></div>
  <p class="mini">Rigidez (Atividade 3): neoprene <K f="G\,A/h" /> em série com os pilares <K f="3EI/L^3" />; temperatura e retração partem do centro elástico e se equilibram (93 = 15 + 78).</p>
</div>

<!--
[João Victor · 0:12 · acumulado 3:28]

**Quem fala: João Victor** · tempo 0:12 · acumulado 3:28

Na horizontal, a frenagem de 165 quilonewtons se divide pela rigidez dos apoios; o neoprene fica em 0,27 de distorção, para 0,5.

**Deixa:** continua o João Victor. Slide de passagem. Ao dizer "para 0,5", avance para a forma da viga.
-->

---
olho: 6 · Desenhos de detalhamento (1 de 3)
title: A forma da longarina
anim: 3
quem: João Victor
tempo: 30
clicks: 4
mostrar: "o corte A-A e a elevação; embaixo, a face e a perspectiva juntas: a armadura colocada; a cada clique, fôrma, concretagem, desforma e a viga inteira"
---

<div class="g" style="grid-template-columns: 300px minmax(0,1fr); gap: 20px;">
  <div class="fig"><img src="/img/s-e4-forma-corte.png" alt="Corte A-A da longarina, cotado em centímetros"></div>
  <div class="col">
    <div class="fig" style="flex: 0 0 154px;"><img src="/img/s-e4-forma-elev.png" alt="Elevação da longarina, com aparelhos de apoio, transversinas e laje tracejadas"></div>
    <div style="flex: 1 1 0; min-height: 215px;"><VigaArmada forma /></div>
    <p class="leg">viga de <b>23 m</b> × <b>195 cm</b>; mesa 100 × 16, alma 20, talão 60 × 25, mísulas 30 e 21, neoprene 30 × 30 a 23 da ponta (cm). <b>Fôrma metálica única</b>, reaproveitada nas 48 longarinas; no custo, 20 utilizações (SICRO) e 119 m² por viga.</p>
  </div>
</div>

<!--
[João Victor · 0:30 · acumulado 3:58]

**Quem fala: João Victor** · tempo 0:30 · acumulado 3:58

A forma da viga: mesa de 100 por 16, alma de 20 e talão de 60 por 25. Primeiro a armadura: barras de 25 no talão, estribos, pele e mesa. [clique] A fôrma é metálica, uma só, para as 48 longarinas: 119 metros quadrados por viga. [clique] Concretagem, [clique] desforma, [clique] e a viga de 23 metros e 195 centímetros.

**Deixa:** continua o João Victor. São quatro cliques, um por etapa. Ao dizer "195 centímetros", avance para os estribos.
-->

---
olho: 6 · Desenhos de detalhamento (2 de 3)
title: "Detalhamento: estribos"
quem: João Victor
tempo: 9
mostrar: "de passagem: N7, N8 e N11 desenhados soltos, com os trechos e os ângulos; o detalhe da ponta do N8"
---

<div class="g" style="grid-template-rows: 310px auto auto; align-content: space-evenly; gap: 10px;">
  <div class="fig"><img src="/img/s-e4-estribos-soltos.png" alt="Estribos N7, N8 e N11 desenhados soltos, com os trechos cotados em centímetros e os ângulos dos ganchos"></div>
  <p class="leg">Medidas pelos eixos, em cm. No N8, 146° é o ângulo interno da dobra, entre o ramo inclinado e a ponta: a barra gira 34°. Na referência da Aula 12 são 136°, porque o ângulo acompanha a inclinação da mísula. Pontas de 10 cm, pino de 3 Ø.</p>
  <p class="destaque-min" style="margin:0; font-size:18px;"><b>Costura mesa-alma com armadura mínima</b> (1,5 cm²/m) em 70% do vão, de 2,90 a 18,95 m; só junto dos apoios o cálculo passa disso, até 4,69 cm²/m em P2 (<Link to="ap-bf-d">Apêndice</Link>). Na mísula superior, o N11 desce e cruza na alma, com 2 Ø 10 junto de cada face (<Link to="ap-misula">Apêndice</Link>).</p>
</div>

<!--
[João Victor · 0:09 · acumulado 4:07]

**Quem fala: João Victor** · tempo 0:09 · acumulado 4:07

Os estribos: o N7 em J, o N8 pela mísula, com a dobra de 146 graus, e o N11 da mesa.

**Deixa:** continua o João Victor. Slide de passagem. Ao dizer "o N11 da mesa", avance para os cortes.
-->

---
olho: 6 · Desenhos de detalhamento (3 de 3)
title: "Detalhamento: armadura"
quem: João Victor
tempo: 27
mostrar: "nos cortes, as barras do apoio ao meio do vão; no detalhe, o N7 em J e o N8 pela mísula"
---

<div class="g" style="grid-template-columns: 470px minmax(0,1fr); gap: 16px;">
  <div class="fig">
    <img src="/img/s-e4-secoes.png" alt="Cortes A-A, B-B e C-C da longarina, com os estribos">
    <p class="leg">18 Ø 25 no meio do vão · 16 em B-B · 10 no apoio</p>
  </div>
  <div class="fig">
    <img src="/img/s-e4-estribo.png" alt="Estribos: N7 em J, duas barras por posição, N8 acompanhando a mísula inferior e N11 pela mísula superior">
    <p class="leg">N7: 269 cm, ponta de 17,5 cm na laje · N8: 233 cm, ganchos de 146°</p>
  </div>
</div>

<!--
[João Victor · 0:27 · acumulado 4:34]

**Quem fala: João Victor** · tempo 0:27 · acumulado 4:34

Na armação, o estribo da alma é aberto: duas barras em J, com as pontas entrando 17,5 centímetros na laje. O do talão acompanha a mísula, com ganchos de 146 graus. Nos cortes, são 18 barras de 25 no meio do vão, 16 em B-B e 10 no apoio. O Gustavo mostra as taxas e o custo.

**Deixa:** passa para o Gustavo. Ao ouvir "as taxas e o custo", o Gustavo avança o slide e começa.
-->

---
olho: 7 · Taxas de consumo de aço e espessura média
title: Quanto aço e concreto usamos
quem: Gustavo
tempo: 26
mostrar: "os três números grandes; embaixo, a régua com a L1 entre os outros projetos"
---

<div class="g s9" style="grid-template-rows: auto minmax(0,1fr) auto; gap: 12px;">
  <div class="nums" style="grid-template-columns: repeat(3, 1fr); gap: 8px 22px;">
    <div class="n g3"><div class="v">194 <small>kg/m³</small></div><div class="r">3.402 kg ÷ 17,5 m³ de viga, com 15% de folga</div></div>
    <div class="n g3"><div class="v">63,4 <small>cm</small></div><div class="r">espessura média: concreto de um tramo ÷ área do tabuleiro, uma laje maciça equivalente</div></div>
    <div class="n g3"><div class="v">59 <small>kg/m²</small></div><div class="r">aço das 6 longarinas ÷ área de tabuleiro</div></div>
  </div>
  <div class="g" style="grid-template-columns: minmax(0,1.3fr) minmax(0,1fr); gap: 26px; align-content: center;">
    <div>
      <div class="tit2">Aço de uma longarina: 2.958 kg sem folga</div>
      <div class="comp">
        <div>Barras Ø 25 de flexão</div><div class="barra"><i style="width:100%"></i></div><div class="q">1.343 kg · 45%</div>
        <div>Estribos Ø 10, N7 e N8</div><div class="barra"><i style="width:59.1%"></i></div><div class="q">794 kg · 27%</div>
        <div>Peças de detalhamento</div><div class="barra"><i style="width:29.3%"></i></div><div class="q">393 kg · 13%</div>
        <div>Armadura de pele Ø 10</div><div class="barra"><i style="width:21.0%"></i></div><div class="q">283 kg · 10%</div>
        <div>Armadura superior 4 Ø 16</div><div class="barra"><i style="width:10.8%"></i></div><div class="q">145 kg · 5%</div>
      </div>
    </div>
    <div>
      <div class="tit2">Concreto de um tramo: 221 m³</div>
      <div class="comp">
        <div>6 longarinas</div><div class="barra"><i style="width:100%"></i></div><div class="q">105 m³</div>
        <div>Laje de 25 cm</div><div class="barra"><i style="width:83%"></i></div><div class="q">87,1 m³</div>
        <div>3 transversinas</div><div class="barra"><i style="width:27.5%"></i></div><div class="q">28,9 m³</div>
      </div>
    </div>
  </div>
  <div class="regua">
    <div class="regua-tit">É muito ou pouco? Taxa de aço da longarina (kg/m³)</div>
    <div class="regua-trilho">
      <div class="faixa" style="left:7.4%; width:18.5%;"></div>
      <div class="marca" style="left:25.6%;"></div><div class="rot ano n0 dir" style="right:74.8%;">129 (2020)</div>
      <div class="marca" style="left:28.1%;"></div><div class="rot ano n0 dir" style="left:28.5%;">136 (2019)</div>
      <div class="marca" style="left:65.9%;"></div><div class="rot ano n0" style="left:65.9%;">238 (2018)</div>
      <div class="marca" style="left:48.6%;"></div><div class="rot ano n0" style="left:49.0%;">191 (2026)</div>
      <div class="marca" style="left:94.4%;"></div><div class="rot ano n0 dir" style="right:5.6%;">315 (Viaduto 1)</div>
      <div class="marca nossa" style="left:43.7%;"></div><div class="rot topo nossa dir" style="right:56.9%;">178 (L1, mesma base)</div>
      <div class="marca nossa" style="left:49.6%;"></div><div class="rot topo nossa" style="left:50.2%;">194 (L1, com 15% de folga)</div>
      <div class="tick faixa-v" style="left:16.6%;">80 a 130 (protendidas)</div>
    </div>
    <p class="mini">Entre parênteses: o ano da equipe anterior ou o projeto. Todos sem folga e com traspasses, como o 178 da L1; o 194 é a taxa do roteiro, com 15% de folga. O 191 (2026) é da outra equipe deste ano (191,3 kg/m³), base não conferida. Faixa cinza: protendidas de 20 m, só a armadura passiva, sem as cordoalhas (Coelho, 2023).</p>
  </div>
</div>

<!--
[Gustavo · 0:26 · acumulado 5:00]

**Quem fala: Gustavo** · tempo 0:26 · acumulado 5:00

Uma longarina leva 3.402 quilos de aço com a folga de 15%: 194 quilos por metro cúbico. A espessura média é de 63,4 centímetros, e são 59 quilos por metro quadrado. Na mesma base dos outros projetos, sem folga, a L1 fica em 178, abaixo dos 315 do Viaduto 1.

**Deixa:** continua o Gustavo. Ao dizer "315 do Viaduto 1", avance para o custo.
-->

---
olho: 7 · Taxas de consumo e custo (estimativa)
title: Quanto custa uma longarina
anim: 12
quem: Gustavo
tempo: 26
mostrar: "a linha do total; depois a longarina e os números da direita"
---

<div class="g s11" style="grid-template-columns: minmax(0,1fr) 300px; gap: 20px;">
  <div>
    <table class="tab custo">
      <colgroup><col style="width:30%"><col style="width:12%"><col style="width:12%"><col style="width:26%"><col style="width:20%"></colgroup>
      <thead><tr><th>Item, por longarina</th><th class="d">Qtd.</th><th class="d">Preço unit.</th><th class="d">Total</th><th>% do custo</th></tr></thead>
      <tbody>
        <tr><td>Aço CA-50 Ø 25</td><td class="d">1.545 kg</td><td class="d">R$ 8,71</td><td class="d">R$ 13,5 mil <span class="pct">(28%)</span></td><td><div class="barra"><i style="width:28%"></i></div></td></tr>
        <tr><td>Aço CA-50 Ø 16</td><td class="d">166 kg</td><td class="d">R$ 7,92</td><td class="d">R$ 1,3 mil <span class="pct">(3%)</span></td><td><div class="barra"><i style="width:3%"></i></div></td></tr>
        <tr><td>Aço CA-50 Ø 10</td><td class="d">1.500 kg</td><td class="d">R$ 10,1</td><td class="d">R$ 15,1 mil <span class="pct">(31%)</span></td><td><div class="barra"><i style="width:31%"></i></div></td></tr>
        <tr><td>Aço CA-50 Ø 8</td><td class="d">191 kg</td><td class="d">R$ 11,6</td><td class="d">R$ 2,2 mil <span class="pct">(5%)</span></td><td><div class="barra"><i style="width:5%"></i></div></td></tr>
        <tr><td>Concreto C40 lançado</td><td class="d">17,5 m³</td><td class="d">R$ 665</td><td class="d">R$ 11,6 mil <span class="pct">(24%)</span></td><td><div class="barra"><i style="width:24%"></i></div></td></tr>
        <tr><td>Fôrma metálica</td><td class="d">119 m²</td><td class="d">R$ 43,2</td><td class="d">R$ 5,1 mil <span class="pct">(10%)</span></td><td><div class="barra"><i style="width:10%"></i></div></td></tr>
        <tr class="gov"><td>Custo direto de uma longarina</td><td class="d"></td><td class="d"></td><td class="d">R$ 48,9 mil</td><td></td></tr>
      </tbody>
    </table>
    <div class="aviso"><b>Custo direto estimado da longarina pronta no canteiro.</b> Aço: 66% do custo. Preços de São Paulo, sem desoneração: SINAPI de 10/2026 e, na fôrma, SICRO de 07/2026. Material: 84%. Mão de obra: 16%. <b>BDI:</b> de 21% (TCU, Acórdão 2622/2013, média) a 30% (DNIT, obras de arte especiais), ou de R$ 59 mil a R$ 64 mil por longarina.</div>
  </div>
  <div class="col">
    <div class="fig3d" style="flex: 1 1 0;"><VigaArmada /></div>
    <div class="nums" style="grid-template-columns: 1fr; gap: 6px;">
      <div class="n destaque"><div class="v">R$ 2,1 mil <small>por metro</small></div><div class="r">de longarina; R$ 2,6 a 2,8 mil com BDI</div></div>
      <div class="n"><div class="v">R$ 842 <small>por m²</small></div><div class="r">de tabuleiro; R$ 1.019 a 1.095 com BDI</div></div>
      <div class="n"><div class="v">R$ 59 a 64 mil</div><div class="r">por longarina com BDI de 21% (TCU) a 30% (DNIT)</div></div>
    </div>
  </div>
</div>

<!--
[Gustavo · 0:26 · acumulado 5:26]

**Quem fala: Gustavo** · tempo 0:26 · acumulado 5:26

Pelo SINAPI de outubro, uma longarina custa cerca de 49 mil reais de custo direto, e 66% disso é aço. Dá 2,1 mil reais por metro de viga e 842 por metro quadrado de tabuleiro. Com o BDI, de 59 mil pelo TCU a 64 mil pelo DNIT.

**Deixa:** continua o Gustavo. Há um clique neste slide, que mostra o preço com BDI. Fontes: DNIT, BDI de referência do SICRO para obras de arte especiais, médio porte, 30%; TCU, Acórdão 2622/2013, rodovias e ferrovias, média de 21% (endereços no PRECOS.md). Ao dizer "com o do TCU, 58 mil", avance para a análise crítica.
-->

---
olho: 8 · Análise crítica (1 de 2)
title: O que muda com outro vão ou outra altura
anim: 4
quem: Gustavo
tempo: 30
clicks: 1
titulos: ["Custo por m² × vão: são curvas", "O que muda com outro vão ou outra altura"]
mostrar: "em 2D, as curvas por altura se formando ponto a ponto; no clique, a superfície em 3D"
---

<div class="g" style="grid-template-rows: minmax(0,1fr) auto; gap: 10px;">
<div class="g" style="grid-template-columns: 520px minmax(0,1fr); gap: 24px; align-items: center;">
  <div style="position: relative; width:520px; height:347px;">
    <div v-click-hide="1" class="troca-14 de2d" style="position:absolute; inset:0;"><CurvasCusto /></div>
    <div v-click="1" class="troca-14 para3d" style="position:absolute; inset:0;"><Superficie /></div>
  </div>
  <div class="col" style="justify-content: center; gap: 14px;">
    <div class="frase f14">Vão maior: viga mais cara, mas menos pilares. Acima de 23&nbsp;m a viga passaria de 1,95&nbsp;m e o gabarito não fecha. Mínimo viável: <b>23&nbsp;m, R$&nbsp;1.658 por m²</b>.</div>
    <ul class="mini lista-14">
      <li>Custo direto da ponte inteira por m², sem BDI.</li>
      <li><b>Acima de 1,95&nbsp;m</b> (cinza no 2D, bege no 3D): o gabarito de 3,00&nbsp;m na cheia não fecha. <b>Abaixo de 1,80&nbsp;m</b>, as barras não cabem no talão; com 1,80, o estribo Ø&nbsp;10 c/10 não basta.</li>
      <li><b>Por que vãos iguais:</b> com h&nbsp;≤&nbsp;1,95&nbsp;m o maior vão que passa é 23&nbsp;m, e 4&nbsp;×&nbsp;23 = 92. Com 4 vãos desiguais, um passaria de 23&nbsp;m; com 5, entra mais um pilar.</li>
    </ul>
  </div>
</div>
  <div class="fluxo-14">
    <div><b>Entrada</b>vão, altura, seção, nº de vigas</div><i>→</i>
    <div><b>Esforços</b>envoltórias da E3</div><i>→</i>
    <div><b>Dimensiona</b>flexão, cortante, fadiga e ancoragem da E4</div><i>→</i>
    <div><b>Longarina</b>aço, concreto e fôrma × SINAPI</div><i>→</i>
    <div><b>Ponte</b>+ laje, transversinas, montagem e infraestrutura estimadas</div><i>→</i>
    <div class="fim"><b>R$/m²</b>custo direto</div>
  </div>
</div>

<!--
[Gustavo · 0:30 · acumulado 5:56]

**Quem fala: Gustavo** · tempo 0:30 · acumulado 5:56

A solução poderia ser melhor? Na concepção, não. Cada altura de viga dá uma curva: vão maior deixa a viga mais cara, mas tira pilares, blocos e estacas, e o custo cai. Acima de 23 metros a viga passaria de 1,95 e o gabarito não fecha; por isso os 4 vãos iguais de 23. [clique] Na superfície, o ponto viável mais baixo é o nosso, 1.658 reais por metro quadrado da ponte inteira.

**Deixa:** continua o Gustavo. Ao dizer "por metro quadrado", avance para o aço.
-->

---
olho: 8 · Análise crítica (2 de 2)
title: Quanto dá para economizar em aço
quem: Gustavo
tempo: 26
mostrar: "a cascata em R$ mil por longarina; depois as duas conclusões embaixo"
---

<div class="g" style="grid-template-rows: 290px auto auto; align-content: space-between; gap: 8px;">
  <div class="fig grafico-entrada"><img src="/img/s-estudo-cascata.png" alt="Custo direto de uma longarina, em R$ mil, reduzindo o aço em degraus, do adotado ao teto teórico"></div>
  <div class="nums" style="grid-template-columns: 1.3fr 1fr 1fr;">
    <div class="n"><div class="v">1,0%</div><div class="r">tirar a 18ª barra, ter 45&nbsp;cm para ancorar no apoio (hoje 35) e ajustar os estribos</div></div>
    <div class="n"><div class="v">3,2%</div><div class="r">e ainda usar CIA de 1,0 na viga, como na NBR 7188:2024*, em vez de 1,25 junto de P2</div></div>
    <div class="n"><div class="v">10,6%</div><div class="r">teto teórico: aço exatamente igual ao necessário em cada seção</div></div>
  </div>
  <div class="g" style="grid-template-columns: 1fr 1fr; gap: 20px;">
    <div class="frase" style="font-size: 21px;"><b>Concepção</b> (vão, altura, nº de vigas): o adotado é o ponto viável mais barato do estudo.</div>
    <div class="frase" style="font-size: 21px;"><b>Detalhamento</b>, mesma geometria: cerca de 1% do aço. L1: 174&nbsp;kg/m³; Viaduto&nbsp;1: 315.</div>
  </div>
</div>

<!--
[Gustavo · 0:26 · acumulado 6:22]

**Quem fala: Gustavo** · tempo 0:26 · acumulado 6:22

São duas conclusões. Na concepção, o adotado é o ponto viável mais barato. No detalhamento, com a mesma geometria, tiramos 1% do aço; 3,2% se o CIA da viga fosse 1,0. O teto teórico, de 10,6%, usa a armadura igual à necessária.

**Deixa:** continua o Gustavo. Ao dizer "igual à necessária", avance para o custo da ponte.
-->

---
olho: 7 · Custo da obra (estimativa)
title: Quanto custa a ponte
quem: Gustavo
tempo: 22
mostrar: "a tabela calculado e estimado; embaixo, em destaque, o total com BDI; logo abaixo, a frase"
---

<div class="g" style="grid-template-rows: auto auto auto auto; align-content: space-between; gap: 8px;">
  <table class="tab custo-ponte">
    <thead><tr><th>Parcela, dois tabuleiros de 92 m</th><th>Origem</th><th class="d">Custo direto</th><th class="d">% do total</th><th style="width:24%;"></th></tr></thead>
    <tbody>
      <tr><td>48 longarinas de R$ 49 mil</td><td>calculado</td><td class="d">R$ 2,35 milhões</td><td class="d pct">49 a 60%</td><td class="pb"><div class="barra"><i style="width:49%"></i><i class="ext" style="left:49%; width:11%"></i></div></td></tr>
      <tr><td>Laje e transversinas</td><td>estimado</td><td class="d">R$ 0,73 milhão</td><td class="d pct">15 a 19%</td><td class="pb"><div class="barra"><i style="width:15%"></i><i class="ext" style="left:15%; width:4%"></i></div></td></tr>
      <tr><td>Montagem: lançamento e aparelhos</td><td>estimado</td><td class="d">R$ 0,44 milhão</td><td class="d pct">9 a 11%</td><td class="pb"><div class="barra"><i style="width:9%"></i><i class="ext" style="left:9%; width:2%"></i></div></td></tr>
      <tr><td>Infraestrutura</td><td>estimado</td><td class="d">R$ 0,39 a 1,27 milhão</td><td class="d pct">10 a 27%</td><td class="pb"><div class="barra"><i style="width:10%"></i><i class="ext" style="left:10%; width:17%"></i></div></td></tr>
    </tbody>
  </table>
  <div class="total-ponte">
    <div class="lado"><b>R$ 3,9 a 4,8 milhões</b><span>custo direto</span></div>
    <div class="centro"><div class="v">R$ 5 a 6 milhões · ≈ 5 meses</div><div class="r">a ponte com BDI de 30% (DNIT), R$ 5,1 a 6,2 milhões; prazo estimado de 22 semanas</div></div>
    <div class="lado"><b>R$ 1,8 a 2,2 mil</b><span>por m² de tabuleiro, com BDI</span></div>
  </div>
  <div class="frase grande">É o capital para 2 a 3 famílias de 4 pessoas viverem de renda no padrão do DIEESE.</div>
  <p class="mini">Com o BDI de 21% (TCU), R$ 4,7 a 5,8 milhões. Salário mínimo necessário (DIEESE, maio de 2026): R$ 8,0 mil por mês, R$ 96 mil por ano; com retirada real de 4% ao ano, cerca de R$ 2,4 milhões por família. Estimados: volumes da Entrega 1 e preços SINAPI e SICRO, como no estudo paramétrico. Para comparar (OpenBridges, contratos no PNCP em 2026): o contrato mediano do DNIT com obra de arte especial é de R$ 6,9 milhões (169 contratos, entre construção, recuperação e projeto); entre os 905 contratos de OAE de todas as esferas, a mediana é R$ 0,9 milhão.</p>
</div>

<!--
[Gustavo · 0:22 · acumulado 6:44]

**Quem fala: Gustavo** · tempo 0:22 · acumulado 6:44

Somando as longarinas calculadas e o resto estimado, a ponte custa de 5 a 6 milhões de reais com o BDI do DNIT, entre 1,8 e 2,2 mil reais por metro quadrado, em cerca de 5 meses de obra. Para dar escala: é o capital para duas a três famílias viverem de renda no padrão do DIEESE. Obrigado.

**Deixa:** fim da apresentação. Depois do "obrigado", avance duas vezes (passa pelas Referências): o slide de encerramento fica aberto durante os 3 minutos de perguntas. Os slides seguintes são o Apêndice, e quem responde é quem apresentou o assunto.
-->

---
olho: Bibliografia · ABNT NBR 6023
title: Referências
apoio: true
quem: Gustavo
---

<div class="refs-abnt">
  <ul>
    <li>ARAÚJO, M. C. <i>et al.</i> <b>Espaçamento de longarinas em pontes rodoviárias</b>. 2005.</li>
    <li>ANTHROPIC. <b>Claude Code</b>: assistente de programação (modelos Claude Opus). San Francisco: Anthropic, 2026. Disponível em: https://claude.com/claude-code. Acesso em: 1 dez. 2026.</li>
    <li>ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS. <b>NBR 6118</b>: projeto de estruturas de concreto. Rio de Janeiro: ABNT, 2023.</li>
    <li>ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS. <b>NBR 6122</b>: projeto e execução de fundações. Rio de Janeiro: ABNT, 2019.</li>
    <li>ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS. <b>NBR 7187</b>: projeto de pontes, viadutos e passarelas de concreto. Rio de Janeiro: ABNT, 2021.</li>
    <li>ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS. <b>NBR 7188</b>: ações devido ao tráfego de veículos rodoviários e de pedestres em pontes, viadutos e passarelas. Rio de Janeiro: ABNT, 2024.</li>
    <li>ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS. <b>NBR 8681</b>: ações e segurança nas estruturas: procedimento. Rio de Janeiro: ABNT, 2003.</li>
    <li>ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS. <b>NBR 9607</b>: prova de carga estática em estruturas de concreto: requisitos e procedimentos. Rio de Janeiro: ABNT, 2023.</li>
    <li>ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS. <b>NBR 15307</b>: ensaios não destrutivos: provas de cargas dinâmicas em grandes estruturas: procedimento. Rio de Janeiro: ABNT, 2005.</li>
    <li>BRASIL. <b>Portal Nacional de Contratações Públicas (PNCP)</b>: contratos de obras de arte especiais. Brasília, DF, 2026. Disponível em: https://pncp.gov.br. Acesso em: 1 dez. 2026.</li>
    <li>CAIXA ECONÔMICA FEDERAL. <b>SINAPI</b>: Sistema Nacional de Pesquisa de Custos e Índices da Construção Civil. São Paulo, ref. 10/2026, sem desoneração. Brasília, DF: Caixa, 2026.</li>
    <li>COELHO, A. C. <b>Recomendações para otimização da superestrutura de pontes em concreto protendido e pontes mistas de aço e concreto</b>. 2023. Dissertação (Mestrado em Engenharia Civil) – Universidade Federal de Viçosa, Viçosa, 2023.</li>
    <li>DEPARTAMENTO INTERSINDICAL DE ESTATÍSTICA E ESTUDOS SOCIOECONÔMICOS. <b>Salário mínimo nominal e necessário</b>. São Paulo: DIEESE, maio 2026.</li>
    <li>DEPARTAMENTO NACIONAL DE ESTRADAS DE RODAGEM. <b>Manual de projeto de obras-de-arte especiais</b>. Rio de Janeiro: DNER, 1996.</li>
    <li>DEPARTAMENTO NACIONAL DE INFRAESTRUTURA DE TRANSPORTES. <b>SICRO</b>: Sistema de Custos Referenciais de Obras. São Paulo, ref. 07/2026; BDI de referência, set. 2026. Brasília, DF: DNIT, 2026.</li>
    <li>EL DEBS, M. K. <b>Introdução às pontes de concreto</b>. São Carlos: EESC/USP, 2007.</li>
    <li>EL DEBS, M. K.; TAKEYA, T. <b>Introdução às pontes de concreto</b>: texto provisório de apoio à disciplina SET 412. São Carlos: EESC/USP, 2010.</li>
    <li>FU, A. <i>et al.</i> <b>Slidev</b>: presentation slides for developers. Versão 53.1.0. [<i>S. l.</i>], 2026. Disponível em: https://sli.dev. Acesso em: 1 dez. 2026.</li>
    <li>LEONHARDT, F. <b>Construções de concreto</b>: princípios básicos da construção de pontes de concreto. Rio de Janeiro: Interciência, 1979. v. 6. (apud EL DEBS; TAKEYA, 2010).</li>
    <li>LEONHARDT, F. <b>Brücken: Ästhetik und Gestaltung = Bridges: aesthetics and design</b>. Cambridge, MA: MIT Press, 1984.</li>
    <li>MARTINELLI, D. A. O. <i>et al.</i> <b>Introdução às pontes de concreto</b>. São Carlos: EESC/USP, 1971.</li>
    <li>RÜSCH, H. <b>Berechnungstafeln für rechtwinklige Fahrbahnplatten von Straßenbrücken</b>. 6. ed. Berlin: Wilhelm Ernst & Sohn, 1965. (DAfStb, Heft 106).</li>
    <li>TRIBUNAL DE CONTAS DA UNIÃO. <b>Acórdão nº 2622/2013</b> – Plenário. Brasília, DF: TCU, 2013.</li>
    <li>UNIVERSIDADE DE SÃO PAULO. Escola de Engenharia de São Carlos. <b>SET 412 – Pontes de Concreto</b>: notas de aula, atividades (Viaduto 1) e Entregas 4 de equipes de 2019, 2020, 2023 e 2024. São Carlos: EESC/USP, 2026.</li>
  </ul>
</div>

<!--
Referências do trabalho (memoriais E1 a E4 e apresentação), em ordem alfabética, ABNT NBR 6023.
-->

---
layout: obrigado
title: Obrigado!
apoio: true
quem: Gustavo
---

<div class="obr-titulo">Obrigado!</div>
<div class="obr-nomes">Fabio Camargo Rodrigues · Gustavo Paixão Menezes · João Victor dos Santos Mendonça</div>
<div class="obr-link">Projeto inteiro (slides, figuras, estudo e conferidor de números): <a href="https://github.com/gustavopmenezes/pontes-set412-apresentacao" target="_blank" rel="noopener">github.com/gustavopmenezes/pontes-set412-apresentacao</a></div>

<!--
[Apêndice · Gustavo]

**Slide do Apêndice** · quem responde: Gustavo

Encerramento. Fica aberto durante as perguntas: a ponte em uso, vista da margem, com o dia e a noite passando e o tráfego nos dois sentidos. Para responder, vá direto ao slide de apoio do assunto.
-->

---
olho: Apêndice
title: Material da apresentação
apoio: true
routeAlias: ap-material
quem: Gustavo
---

<div class="links">
  <a href="https://gustavopmenezes.github.io/pontes-set412-apresentacao/relatorio-final.pdf" target="_blank" rel="noopener"><span class="ic">📘</span><b>Relatório final</b><em>Entregas 1 a 4, complementos após a apresentação e folhas</em></a>
  <a href="https://gustavopmenezes.github.io/pontes-set412-apresentacao/Entrega4-Folha-Detalhamento.pdf" target="_blank" rel="noopener"><span class="ic">📐</span><b>Folha de detalhamento (A1)</b><em>armação da longarina</em></a>
  <a href="https://gustavopmenezes.github.io/pontes-set412-apresentacao/Entrega4-Folha-Forma.pdf" target="_blank" rel="noopener"><span class="ic">📏</span><b>Folha de forma (A2)</b><em>forma da longarina</em></a>
  <a href="https://gustavopmenezes.github.io/pontes-set412-apresentacao/apresentacao-final.pdf" target="_blank" rel="noopener"><span class="ic">🖨️</span><b>Slides em PDF</b><em>esta apresentação</em></a>
  <a href="https://github.com/gustavopmenezes/pontes-set412-apresentacao" target="_blank" rel="noopener"><span class="ic">💻</span><b>Repositório</b><em>o código dos slides, das figuras e do conferidor de números</em></a>
  <a href="https://gustavopmenezes.github.io/openbridges/painel.html" target="_blank" rel="noopener"><span class="ic">🌉</span><b>OpenBridges</b><em>pontes do Brasil: market share, 8.373 pontos no mapa e custos</em></a>
</div>

<!--
[Apêndice · Gustavo]

**Slide do Apêndice** · quem responde: Gustavo

Links para o material: relatório final, as duas folhas de desenho, os slides em PDF, o repositório e o OpenBridges. Abrem em nova aba.
-->

---
olho: Apêndice · Contexto
title: OpenBridges · o mercado das pontes no Brasil
apoio: true
routeAlias: ap-openbridges
quem: Gustavo
---

<div class="g" style="grid-template-rows: 1fr auto; gap: 6px; height: 100%;">
  <iframe src="https://gustavopmenezes.github.io/openbridges/painel.html?embed=1" title="Painel OpenBridges" loading="lazy" style="width:125%; height:125%; transform:scale(.8); transform-origin:0 0; border:1.5px solid #c9ced6; border-radius:8px; background:#fff;"></iframe>
  <div class="mini">Painel ao vivo (role dentro do quadro). Contratos de OAE no PNCP e 8.373 OAEs federais do DNIT. <a href="https://gustavopmenezes.github.io/openbridges/painel.html" target="_blank" rel="noopener">Abrir em tela cheia</a>.</div>
</div>

<!--
[Apêndice · Gustavo]

**Slide do Apêndice** · quem responde: Gustavo

Contexto de mercado, só se perguntarem. Dos contratos de ponte e viaduto publicados no PNCP, nenhuma construtora passa de uns 8%: são centenas de empresas regionais disputando, mercado desconcentrado. O contrato mediano, de todas as esferas, fica perto de 900 mil reais; no DNIT, perto de 6,9 milhões. A nossa ponte, de 92 metros e dois tabuleiros, dá de 5 a 6 milhões com BDI, na faixa do DNIT. No mapa, as 8.373 obras de arte do DNIT e as 38 pontes entre São Carlos e Bauru, com Street View em cada uma.
-->

---
olho: Apêndice · 8 · Análise crítica
title: Por que o custo por m² tem um mínimo em 23 m
apoio: true
routeAlias: ap-minimo23
quem: Gustavo
---

<div class="g" style="grid-template-rows: auto 360px auto; gap: 8px;">
  <div class="frase">Vão maior: viga mais cara, mas menos pilares; mínimo viável em 23 m, R$&nbsp;1.658 por m².</div>
  <div class="fig"><img src="/img/s-estudo-parcelas.png" alt="Custo direto por metro quadrado em parcelas pelo vão, e pela altura da viga em três vãos"></div>
  <div class="mini">À esquerda, em cada vão, o caso mais barato que passa entre as seções do estudo; infraestrutura estimada. À direita, cheio: viável; vazio: o gabarito não fecha. Vãos: divisões dos 92 m; com 46 m nada passa. Estudo paramétrico.</div>
</div>

<!--
[Apêndice · Gustavo]

**Slide do Apêndice** · quem responde: Gustavo

O custo por metro quadrado soma três parcelas. A superestrutura fica mais cara quando o vão cresce, porque a viga vence mais. A montagem e a infraestrutura ficam mais baratas, porque há menos pilares, blocos e estacas. A soma tem um mínimo, e o menor viável é o nosso, 23 metros, com 1.658 reais por metro quadrado. À direita, em cada um dos três vãos, viga mais alta custa mais.
-->

---
olho: Apêndice · Para as perguntas
title: O que tem no Apêndice
apoio: true
quem: Gustavo
---

<div class="g" style="grid-template-columns: minmax(0,1.2fr) minmax(0,1fr); gap: 30px; align-content: center;">
  <div class="col">
    <div class="tit2">Por slide do corpo (clique para ir)</div>
    <ul class="indice-ap">
      <li><b>2 a 4 · Concepção:</b> <Link to="ap-planta">planta</Link> · <Link to="ap-leonhardt">esbeltez L/h</Link> · <Link to="ap-secao-i">por que seção I</Link> · <Link to="ap-continuidade">viga ou laje contínua</Link></li>
      <li><b>5 · Método:</b> <Link to="ap-etapas3d">etapas em 3D</Link> · <Link to="ap-prazo">pelos dois lados e custo do desvio</Link></li>
      <li><b>6 a 8 · Cargas e verificações:</b> <Link to="ap-verificacoes">Tabela 19</Link> · <Link to="ap-bf-d">bf e d por trecho</Link> · <Link to="ap-fadiga">fadiga das barras</Link> · <Link to="ap-aparelho">aparelho e forças horizontais</Link></li>
      <li><b>9 a 11 · Detalhamento:</b> <Link to="ap-estribos">estribos ao longo da viga</Link> · <Link to="ap-misula">mísula superior</Link> · <Link to="ap-emendas">escalonamento e emendas</Link> · <Link to="ap-documentos">relatório e folhas com zoom</Link></li>
      <li><b>12 a 16 · Taxas e custo:</b> <Link to="ap-minimo23">mínimo em 23 m</Link> · <Link to="ap-altura">altura × custo</Link> · <Link to="ap-menos-aco">aço no limite</Link> · <Link to="ap-alternativas">alternativas</Link> · <Link to="ap-openbridges">OpenBridges</Link></li>
      <li><b>Material:</b> <Link to="ap-material">links</Link> · <Link to="ap-ia">quanto custou a IA</Link></li>
    </ul>
  </div>
  <div class="col">
    <div class="tit2">Como usar</div>
    <p style="font-size:20px;">O Apêndice fica fora dos 7 minutos e serve às perguntas: quem apresentou o assunto vai direto ao slide. O relatório final traz os mesmos complementos (bf e d, estribos, mísula superior, continuidade, 23 m, prazo e uso de IA).</p>
  </div>
</div>

<!--
[Apêndice · Gustavo]

**Slide do Apêndice** · quem responde: Gustavo

Índice do Apêndice. Só avance para cá se a pergunta pedir.
-->

---
olho: Apêndice · 6 · Desenhos de detalhamento
title: Estribos ao longo da longarina
apoio: true
routeAlias: ap-estribos
quem: João Victor
---

<div class="g" style="grid-template-rows: minmax(0,1fr) auto; gap: 6px; height: 100%;">
  <div class="fig"><img src="/figs-complemento/estribos_elevacao.png" alt="Elevação da longarina de 23 m com cada estribo, as faixas c/10, c/12,5, c/15 e c/20 e o Asw/s necessário e adotado"></div>
  <div class="mini">Escala vertical exagerada. 2 ramos de Ø 10 na alma (N7) e o estribo do talão (N8), simétricos: c/10 até 3,45 m de cada apoio, c/12,5 até 5,00 m (lado de P2: 18,00 a 19,55 m), c/15 até 6,90 m e c/20 no miolo. O mais justo é o c/12,5 em x = 19,55 m: 12,44 para 12,56 cm²/m (razão 0,99), por causa da fadiga com o CIA de 1,25 junto da junta de P2.</div>
</div>

<!--
[Apêndice · João Victor]

**Slide do Apêndice** · quem responde: João Victor

Os estribos ao longo da viga, com a altura exagerada para caber. Em cima, o necessário e o adotado: a linha cheia vermelha é ELU mais fadiga, a tracejada é só ELU. Perto dos apoios quem manda é a fadiga; no miolo, o mínimo, com c/20. Do lado de P2 o necessário é maior por causa do CIA de 1,25.
-->

---
olho: Apêndice · 6 · Detalhamento
title: "Mísula superior: a tração e a armadura"
apoio: true
routeAlias: ap-misula
quem: João Victor
---

<div class="g" style="grid-template-columns: minmax(0,1.25fr) minmax(0,0.72fr) minmax(0,0.85fr); gap: 14px; height: 100%; align-items: stretch;">
  <div class="fig"><img src="/figs-complemento/misula_superior.png" alt="Em cima, a mísula superior com o estribo da mesa fechado só na mesa: a tração na face, a compressão na outra face e as fissuras no canto reentrante; embaixo, a armadura adotada, com o N11 descendo pela mísula, os ramos cruzados na alma e 2 barras de 10 mm em cada face"></div>
  <div class="fig"><img src="/figs-complemento/n11_montagem.png" alt="Barras para a montagem: N11 de 8 mm com 93,2 no topo, verticais de 10,5, inclinados de 60,0 e pontas de 10, 254 cm de corte; N12 de 10 mm da mísula superior em pedaços de 520, 1200 e 720 cm, com traspasse de 75 cm"></div>
  <div class="col" style="font-size:15.5px; line-height:1.28; align-self:center;">
    <p><b>Toda face precisa de barra junto dela.</b> Com o estribo da mesa fechado só na mesa, a face da mísula ficaria com cerca de 20 cm de concreto sem barra.</p>
    <p><b>Quem traciona é o momento da laje</b> que chega à viga (desbalanceado na viga de borda), somado à retração. No canto reentrante essa tração se concentra e o concreto fendilha.</p>
    <p class="destaque-min"><b>Adotado:</b> o N11 desce pela mísula e cruza na alma, como o N8 no talão, e há 2 N12 Ø 10 junto de cada face (Folha 1/2).</p>
    <p class="mini">N11: 254 cm de corte, 154 por viga. N12: em pedaços de 520, 1200 e 720 cm, com traspasse de 75 cm (má aderência). Entrega 4, item 9.6.</p>
  </div>
</div>

<!--
[Apêndice · João Victor]

**Slide do Apêndice** · quem responde: João Victor

A face da mísula superior não pode ficar só de concreto: o momento da laje e a retração a tracionam, e o canto reentrante fissuraria. Por isso o estribo da mesa desce pela mísula e cruza na alma, como o N8 faz embaixo, com duas barras de 10 em cada face.
-->

---
olho: Apêndice · 5 · Resultados das verificações
title: "Seção composta: bf e d em cada trecho"
apoio: true
routeAlias: ap-bf-d
quem: João Victor
---

<div class="g" style="grid-template-columns: minmax(0,1.25fr) minmax(0,1fr); gap: 20px; height: 100%;">
  <div class="fig"><img src="/figs-complemento/bf_d_trechos.png" alt="Seção composta com bf = 191,5 cm e d = 209,75 cm; d de flexão por trecho, de 209,75 a 212,75 cm, e d do cortante constante"></div>
  <div class="col" style="font-size:18px; line-height:1.35; align-self:center;">
    <p><b>Seção composta:</b> viga I de 195 cm + laje de 25 cm moldada no local (pré-laje incluída) = 220 cm.</p>
    <p><b>b<sub>f</sub> = 191,5 cm</b> em todo o vão: 20 + 131,5 + 40 (NBR 6118, 14.6.2.2, a = L = 23 m).</p>
    <p><b>d de flexão</b> pelas barras de cada trecho: 209,75 (18 Ø 25) a 212,75 cm (10 Ø 25), só 1,4% de variação.</p>
    <p><b>d do cortante = 209,75 cm</b>, da seção composta: a treliça se forma com a laje. V<sub>Rd2</sub> = 2.718 kN e V<sub>c0</sub> = 441,6 kN.</p>
    <p class="destaque-min"><b>Costura mesa-alma passa com a armadura mínima</b> (1,5 cm²/m) em 70% do vão, de x = 2,90 a 18,95 m. Só junto dos apoios o cálculo passa do mínimo: até 4,69 cm²/m em P2.</p>
    <p class="mini">Meio do vão: M<sub>d</sub> = 7.282 kN·m, x = 9,5 cm (LN na laje, T falsa), z = 206 cm.</p>
  </div>
</div>

<!--
[Apêndice · João Victor]

**Slide do Apêndice** · quem responde: João Victor

O professor perguntou qual altura útil usamos no cortante. Usamos a da seção composta, viga mais laje: d de 209,75 centímetros, igual em todas as seções. A largura colaborante é de 191,5 centímetros em todo o vão. O d de flexão muda pouco, de 209,75 a 212,75, conforme as barras que chegam.
-->

---
olho: Apêndice · 2 · Seção e sistema estrutural
title: Viga contínua ou laje contínua
apoio: true
routeAlias: ap-continuidade
quem: Fabio
---

<div class="g" style="grid-template-columns: 1fr 1fr; gap: 30px; align-content: center;">
  <div class="col" style="font-size:18.5px; line-height:1.35;">
    <div class="tit2">O que fizemos: só a laje é contínua</div>
    <ul>
      <li>Longarinas biapoiadas de 22,96 m; laje contínua sobre P1 e P3; juntas em E1, P2 e E2.</li>
      <li>A laje liga o tabuleiro na horizontal, mas não passa momento de uma viga para a outra: valem as contas de viga biapoiada.</li>
      <li>Frenagem no trecho E1 a P2 (46 m): 165 kN, dividida pela rigidez dos apoios em 53, 75 e 37 kN; distorção do neoprene de 0,27 para 0,5.</li>
    </ul>
  </div>
  <div class="col" style="font-size:18.5px; line-height:1.35;">
    <div class="tit2">Se a viga fosse contínua (qualitativo, não calculado)</div>
    <ul>
      <li><b>Ganha:</b> sai a junta de P2; momento negativo nos apoios e menos momento positivo e flecha no vão; tabuleiro mais rígido, a frenagem se divide por cinco apoios.</li>
      <li><b>Paga:</b> armadura negativa sobre os pilares; retração e fluência na ligação (a viga pré-moldada continua encurtando); mais uma etapa concretada no local, no caminho crítico.</li>
    </ul>
  </div>
</div>

<!--
[Apêndice · Fabio]

**Slide do Apêndice** · quem responde: Fabio

Só a laje é contínua, sobre P1 e P3; as vigas são biapoiadas. O professor confirmou que, assim, valem as nossas contas. Se fizéssemos a viga contínua, sairia a junta de P2 e cairia o momento no vão, mas precisaríamos de armadura negativa, de verificar retração e fluência na ligação e de mais uma etapa de obra.
-->

---
olho: Apêndice · 3 · Método construtivo
title: "Pelos dois lados: prazo e custo do desvio"
apoio: true
routeAlias: ap-prazo
quem: Fabio
---

<div class="g" style="grid-template-rows: auto auto auto; gap: 14px; align-content: center;">
  <div class="nums" style="grid-template-columns: repeat(3, 1fr); gap: 8px 22px;">
    <div class="n"><div class="v">22 → 20 sem.</div><div class="r">2ª fôrma e 2ª treliça entrando por E2: o lançamento cai de 4 para 2 semanas; os pilares só ficam prontos na semana 11</div></div>
    <div class="n destaque"><div class="v">R$ 2,1 mi/semana</div><div class="r">cenário: tráfego desviado durante a obra; 2 semanas a menos valem cerca de R$ 4,3 milhões</div></div>
    <div class="n"><div class="v">&lt; 2 dias</div><div class="r">de desvio pagam outra montagem inteira (R$ 442 mil nos dois tabuleiros, estudo paramétrico)</div></div>
  </div>
  <div class="frase">Obra de arte é investimento público: o prazo tem um custo social, pago por quem usa a travessia, que não aparece no orçamento da construtora.</div>
  <p class="mini">Cenário, porque esta travessia é nova: hipóteses do grupo de 10.000 veículos/dia (20% pesados), desvio de 15 km a 60 km/h. Custo operacional de R$ 0,41/km (automóvel) e R$ 3,15/km (caminhão de 5 eixos), Pompermayer (Ipea, 2016), HDM-4 calibrado pelo DNIT; valor do tempo de R$ 31,63/h, Infra S.A. (2022); 2,3 pessoas por automóvel. Valores sem atualização: só a ordem de grandeza vale. Com a infraestrutura também pelos dois lados, o teto seria de até 7 semanas, não estimado. Detalhes no relatório final, item 5 dos complementos.</p>
</div>

<!--
[Apêndice · Fabio]

**Slide do Apêndice** · quem responde: Fabio

O professor lembrou que o custo da obra não é só o orçamento: conta quanto custa a rodovia ficar fechada. Com uma segunda fôrma e uma segunda treliça entrando por E2, a obra cai de 22 para 20 semanas; mais que isso pede fazer também os pilares pelos dois lados. Num cenário de desvio de 10 mil veículos por dia, cada semana custa uns 2 milhões aos usuários, então a segunda frente se paga em menos de dois dias.
-->

---
olho: Apêndice · Ferramentas
title: Quanto custou a IA
apoio: true
routeAlias: ap-ia
quem: Gustavo
---

<div class="g" style="grid-template-rows: auto auto auto; gap: 16px; align-content: center;">
  <div class="nums" style="grid-template-columns: repeat(3, 1fr); gap: 8px 22px;">
    <div class="n"><div class="v">≈ 2,9 mi</div><div class="r">tokens escritos pelo modelo (Claude Code), em 55 sessões cujo assunto principal foi Pontes</div></div>
    <div class="n"><div class="v">≈ 45 mi</div><div class="r">tokens de contexto novo lidos, mais 1,6 bilhão relidos do cache</div></div>
    <div class="n"><div class="v">≈ 30 h</div><div class="r">de processamento: soma dos intervalos de até 5 min entre mensagens</div></div>
  </div>
  <div class="frase">Pela assinatura mensal, sem custo por token. Cada número foi conferido contra a apostila, as aulas e a norma.</div>
  <p class="mini">Contagem mínima, dos registros locais de 14/09 a 01/12/2026: ficam de fora as sessões que misturaram outros assuntos, as de antes de 14/09 (não guardadas) e as de outras ferramentas (81 sessões do Codex citam o projeto). Os scripts, as figuras e os slides estão no repositório do projeto.</p>
</div>

<!--
[Apêndice · Gustavo]

**Slide do Apêndice** · quem responde: Gustavo

O professor perguntou quanto gastamos com a IA. Pelos registros, só nas sessões de Pontes, foram uns 3 milhões de tokens escritos e umas 30 horas de processamento, pela assinatura mensal. É uma contagem mínima.
-->

---
olho: Apêndice · 2 · Concepção
title: Esbeltez L/h segundo Leonhardt
apoio: true
routeAlias: ap-leonhardt
quem: Gustavo
---

<div class="g" style="grid-template-columns: 1fr 1fr; gap: 28px; align-content: center;">
  <div>
    <div class="frase">"O critério mais importante para a aparência da ponte é a esbeltez da viga, ℓ/h = vão / altura."</div>
    <p class="mini">Leonhardt (1984, p. 43, item 4.2.1, tradução nossa). A esbeltez vai de 5 a 30, e até 45 em vigas contínuas; 5 cabe em passagem curta com encontros grandes.</p>
  </div>
  <div class="nums" style="grid-template-columns: 1fr; gap: 8px;">
    <div class="n"><div class="v">L/h = 11,8</div><div class="r">a L1 só com a viga (23 ÷ 1,95); 10,5 com a laje</div></div>
    <div class="n"><div class="v">10 a 15</div><div class="r">faixa de pré-dimensionamento para concreto armado (Aula 1, slide 81; El Debs e Takeya)</div></div>
    <div class="n"><div class="v">5 a 30</div><div class="r">faixa estética de Leonhardt para vigas biapoiadas e contínuas; até 45 nas contínuas</div></div>
  </div>
</div>

<!--
Leonhardt trata a esbeltez como critério estético; a faixa de 10 a 15 da apostila é de pré-dimensionamento. Quem limita a L1 são o talão (18 de 18 barras), o estribo e o gabarito.
-->

---
olho: Apêndice · 5 · Resultados das verificações
title: Verificações da L1 · Tabela 19 do memorial
apoio: true
routeAlias: ap-verificacoes
quem: João Victor
---

<div class="g">
  <div>
    <table class="tab gr">
      <thead><tr><th>Verificação</th><th>Seção</th><th class="d">Solicitante</th><th class="d">Limite</th><th class="d">Razão</th><th style="width:110px;"></th></tr></thead>
      <tbody>
        <tr><td>Flexão no ELU</td><td>meio do vão</td><td class="d">81,3 cm²</td><td class="d">88,4 cm²</td><td class="d">0,92</td><td><div class="barra"><i style="width:92%"></i></div></td></tr>
        <tr><td>Cobertura do diagrama decalado</td><td>a 7,2 m do apoio</td><td class="d">76,4 cm²</td><td class="d">78,5 cm²</td><td class="d">0,97</td><td><div class="barra"><i style="width:97%"></i></div></td></tr>
        <tr><td>Biela comprimida</td><td>P2</td><td class="d">1.401 kN</td><td class="d">2.718 kN</td><td class="d">0,52</td><td><div class="barra"><i style="width:52%"></i></div></td></tr>
        <tr class="gov"><td>Estribos (ELU e fadiga)</td><td>19,55 m</td><td class="d">12,4 cm²/m</td><td class="d">12,6 cm²/m</td><td class="d">0,99</td><td><div class="barra"><i style="width:99%"></i></div></td></tr>
        <tr class="gov"><td>Fadiga dos estribos</td><td>19,55 m</td><td class="d">84,2 MPa</td><td class="d">85 MPa</td><td class="d">0,99</td><td><div class="barra"><i style="width:99%"></i></div></td></tr>
        <tr><td>Fadiga das barras longitudinais</td><td>18 m</td><td class="d">67,4 MPa</td><td class="d">175 MPa</td><td class="d">0,39</td><td><div class="barra"><i style="width:39%"></i></div></td></tr>
        <tr><td>Fadiga do concreto</td><td>meio do vão</td><td class="d">4,14 MPa</td><td class="d">12,9 MPa</td><td class="d">0,32</td><td><div class="barra"><i style="width:32%"></i></div></td></tr>
        <tr><td>Abertura de fissuras (ELS-W)</td><td>18 m</td><td class="d">0,146 mm</td><td class="d">0,3 mm</td><td class="d">0,49</td><td><div class="barra"><i style="width:49%"></i></div></td></tr>
        <tr><td>Abertura de fissuras na pele (ELS-W)</td><td>meio do vão</td><td class="d">0,057 mm</td><td class="d">0,3 mm</td><td class="d">0,19</td><td><div class="barra"><i style="width:19%"></i></div></td></tr>
        <tr><td>Ligação mesa-alma (biela)</td><td>P2</td><td class="d">1,87 MPa</td><td class="d">6,48 MPa</td><td class="d">0,29</td><td><div class="barra"><i style="width:29%"></i></div></td></tr>
        <tr class="min"><td>Costura mesa-alma: <b>vale o mínimo</b></td><td>2,90 a 18,95 m</td><td class="d">&lt; 1,5 cm²/m</td><td class="d">mín. 1,5 cm²/m</td><td class="d">—</td><td><span class="selo-min">armadura mínima</span></td></tr>
        <tr><td>Ancoragem no apoio</td><td>P2</td><td class="d">33,0 cm</td><td class="d">35,0 cm</td><td class="d">0,94</td><td><div class="barra"><i style="width:94%"></i></div></td></tr>
        <tr><td>Emendas na mesma seção</td><td>4,6 a 5,9 m</td><td class="d">36%</td><td class="d">50%</td><td class="d">0,71</td><td><div class="barra"><i style="width:71%"></i></div></td></tr>
        <tr><td>Armadura transversal da mesa</td><td>balanço</td><td class="d">2,9 cm²/m</td><td class="d">3,35 cm²/m</td><td class="d">0,87</td><td><div class="barra"><i style="width:87%"></i></div></td></tr>
      </tbody>
    </table>
  </div>
</div>

<!--
[Apêndice · João Victor]

**Slide do Apêndice** · quem responde: João Victor

Se pedirem uma verificação que não está no slide 6, ela está aqui, com a seção e a razão entre o solicitante e o limite. As duas linhas em negrito são as mais apertadas: os estribos junto de P2, com razão 0,99.
-->

---
olho: Apêndice · 5 · Fadiga das barras de flexão
title: Fadiga das barras pelos dois métodos da Aula 8
apoio: true
routeAlias: ap-fadiga
quem: João Victor
---

<div class="g" style="grid-template-rows: auto auto; align-content: center; gap: 12px;">
  <div class="g" style="grid-template-columns: minmax(0,1fr) minmax(0,1fr); gap: 28px;">
    <div class="col">
      <div class="tit2">1 · Simplificado (Aula 8, slides 20 a 22)</div>
      <p class="fx"><K f="\Delta\sigma_s = \dfrac{\Delta M}{z\,A_s} \qquad z \approx d - \dfrac{h_f}{2}" /></p>
      <p class="fx"><K f="\dfrac{925{,}8 \cdot 100}{198{,}7 \cdot 68{,}7} \cdot 10 = 67{,}8\ \text{MPa}" /></p>
      <div class="nums" style="grid-template-columns: 1fr 1fr;">
        <div class="n"><div class="v">67,8 <small>MPa</small></div><div class="r">na seção de 18,00 m</div></div>
        <div class="n"><div class="v">61%</div><div class="r">de folga para 175 MPa</div></div>
      </div>
    </div>
    <div class="col">
      <div class="tit2">2 · Estádio II (exercício da aula e memorial)</div>
      <p class="fx"><K f="\Delta\sigma_s = \alpha_e\,\dfrac{\Delta M\,(d - x_2)}{I_2} \qquad \alpha_e = 10" /></p>
      <p class="fx"><K f="212{,}7 - 145{,}3 = 67{,}4\ \text{MPa} \qquad x_2 = 36{,}3\ \text{cm}" /></p>
      <div class="nums" style="grid-template-columns: 1fr 1fr;">
        <div class="n"><div class="v">67,4 <small>MPa</small></div><div class="r">na seção de 18,00 m</div></div>
        <div class="n"><div class="v">61%</div><div class="r">de folga para 175 MPa</div></div>
      </div>
    </div>
  </div>
  <div class="mini">Mesmos dados nos dois: <K f="\Delta M" /> de 925,8 kN·m, 14 Ø 25 ancoradas (68,7 cm²) e altura útil de 211 cm. Nas barras desviadas das emendas o limite é 95 MPa, e a folga é de 29%. No meio do vão os dois dão 62,3 MPa.</div>
</div>

<!--
[Apêndice · João Victor]

**Slide do Apêndice** · quem responde: João Victor

A Aula 8 mostra dois caminhos para a tensão nas barras. O simplificado usa o braço de alavanca aproximado, a altura útil menos metade da laje, e dá 67,8 megapascals. O completo calcula a linha neutra e a inércia no estádio 2 e dá 67,4. A diferença é pequena, e os dois passam com 61% de folga para o limite de 175. Nas barras desviadas das emendas o limite é 95, e ainda sobram 29%.
-->

---
olho: Apêndice · 2 · Seção e sistema estrutural
title: Por que adotamos longarinas I pré-moldadas
apoio: true
routeAlias: ap-secao-i
quem: Fabio
---

<div class="g" style="grid-template-columns: minmax(0,1fr) minmax(0,1fr); gap: 28px; align-content: center;">
  <div class="col">
    <div class="tit2">O que as entregas dizem</div>
    <ul>
      <li><b>Pré-moldada:</b> o vale alaga na cheia; a viga é lançada por treliça, sem escoramento nem guindaste sob o vão, e todas têm o mesmo comprimento.</li>
      <li><b>Concreto armado:</b> é o que o trabalho pede. Com 23 m de vão, L/h = 11,8, na faixa de 10 a 15 da Aula 1.</li>
      <li><b>Seção I:</b> economiza concreto numa viga alta e aloja as barras no talão; a mesa de 100 cm recebe a pré-laje.</li>
    </ul>
  </div>
  <div class="col">
    <div class="tit2">Outras soluções, pela literatura</div>
    <ul>
      <li><b>Protendida:</b> a tabela de esbeltez da concepção dá 15 a 20 para ponte rodoviária protendida, ou seja, viga mais baixa para o mesmo vão.</li>
      <li>Para longarinas protendidas de 20 m, o memorial cita taxas de armadura passiva de 80 a 130 kg/m³; a L1 armada tem 173,6 kg/m³, sem a folga de 15%.</li>
    </ul>
  </div>
</div>

<!--
[Apêndice · Fabio]

**Slide do Apêndice** · quem responde: Fabio

A longarina é pré-moldada de concreto armado, não protendida. Pré-moldada porque o vale alaga e a viga é lançada por treliça, sem escoramento. Armada porque é o que o trabalho pede, e o vão de 23 metros cabe na faixa de esbeltez do concreto armado. Seção I para economizar concreto e alojar as barras no talão. Pela literatura, a viga protendida seria mais baixa e levaria menos armadura passiva.
-->

---
olho: Apêndice · Aparelho de apoio
title: Aparelho de apoio de 30 × 30 cm
apoio: true
routeAlias: ap-aparelho
quem: Fabio
---

<div class="g" style="grid-template-rows: 216px auto; align-content: center; gap: 10px;">
  <div class="g" style="grid-template-columns: 360px minmax(0,1fr); gap: 20px;">
    <div class="fig"><img src="/img/s-e4-apoio.png" alt="Ponta da longarina sobre o aparelho de apoio de P2"></div>
    <div class="col">
      <div class="aviso" style="margin-top:0;"><b>Ações horizontais</b> pelo método das Aulas 12 e 13.</div>
      <div class="mini"><b>Hipóteses adotadas, como na aula:</b> 3,6 cm de elastômero nos 5 cm do aparelho; módulo de 1 MPa; tensão admissível de 11 MPa; 15 °C de variação de temperatura. Limite de 0,5 aplicado à distorção total, a favor da segurança.</div>
    </div>
  </div>
  <table class="tab fm">
    <thead><tr><th>Grandeza</th><th>Fórmula</th><th class="d">Valor</th><th class="d">Limite</th><th class="d">Folga</th></tr></thead>
    <tbody>
      <tr><td>Reação máxima</td><td><K f="N_{\text{máx}} = V_g + \varphi\,V_q" /></td><td class="d">984,8 kN</td><td class="d"></td><td class="d"></td></tr>
      <tr class="gov"><td>Compressão média</td><td><K f="\sigma = N_{\text{máx}}/(a\,b)" /></td><td class="d">10,9 MPa</td><td class="d">11 MPa</td><td class="d">0,5%</td></tr>
      <tr><td>Deslocamento lento</td><td><K f="a_{H1} = (\alpha\,\Delta T + \varepsilon_{cs})\,x" /></td><td class="d">0,62 cm</td><td class="d"></td><td class="d"></td></tr>
      <tr><td>Frenagem por aparelho</td><td><K f="R_i = F\,k_i/\textstyle\sum k_i" /></td><td class="d">8,9 kN</td><td class="d"></td><td class="d"></td></tr>
      <tr><td>Temperatura e retração por aparelho</td><td><K f="R = k_n\,a_{H1}" /></td><td class="d">15,5 kN</td><td class="d"></td><td class="d"></td></tr>
      <tr><td>Distorção total</td><td><K f="\tan\gamma = (a_{H1} + \delta_{fren})/h" /></td><td class="d">0,27</td><td class="d">0,5</td><td class="d">46%</td></tr>
    </tbody>
  </table>
</div>

<!--
[Apêndice · Fabio]

**Slide do Apêndice** · quem responde: Fabio

As ações horizontais seguem o método da Aula 13. O aparelho de 30 por 30 recebe 985 quilonewtons da viga mais carregada, o que dá 10,9 megapascals, no limite dos 11 do exercício da aula. Na horizontal, temperatura e retração dão 15,5 quilonewtons por aparelho em E1 e a frenagem dá 8,9, e a distorção fica em 0,27 para um limite de 0,5. A compressão é a verificação mais justa do aparelho.
-->

---
olho: Apêndice · 8 · Aço no limite
title: Consumo e custo com menos aço
apoio: true
routeAlias: ap-menos-aco
quem: Gustavo
---

<div class="g" style="grid-template-rows: auto auto; align-content: center; gap: 10px;">
  <table class="tab deg">
    <thead><tr><th>Degrau, acumulado</th><th class="d">kg/m³</th><th class="d">Custo direto</th><th class="d">Com BDI</th><th class="d">Ganho</th><th>O que custa em troca</th></tr></thead>
    <tbody>
      <tr class="gov"><td>Partida do estudo</td><td class="d">175,0</td><td class="d">R$ 45,4 mil</td><td class="d">R$ 59,1 mil</td><td class="d"></td><td></td></tr>
      <tr><td>Sem a 18ª barra (R$ 220 a menos)</td><td class="d">173,6</td><td class="d">R$ 45,2 mil</td><td class="d">R$ 58,8 mil</td><td class="d">0,5%</td><td>camada com barra de um lado só</td></tr>
      <tr><td>e com 45 cm de ancoragem</td><td class="d">172,5</td><td class="d">R$ 45,1 mil</td><td class="d">R$ 58,6 mil</td><td class="d">0,8%</td><td>aparelho mais longe da ponta</td></tr>
      <tr><td>e estribos mais ajustados</td><td class="d">172,0</td><td class="d">R$ 45,0 mil</td><td class="d">R$ 58,5 mil</td><td class="d">1,0%</td><td>mais trechos de estribo</td></tr>
      <tr><td>e CIA de 1,0 na viga</td><td class="d">166,3</td><td class="d">R$ 44,0 mil</td><td class="d">R$ 57,2 mil</td><td class="d">3,2%</td><td>refazer o plano de emendas</td></tr>
      <tr><td>Teto teórico</td><td class="d">146,0</td><td class="d">R$ 40,6 mil</td><td class="d">R$ 52,8 mil</td><td class="d">10,6%</td><td>sem bitolas nem espaçamentos comerciais</td></tr>
    </tbody>
  </table>
  <ul>
    <li>Custo direto por longarina; BDI de 30% (DNIT, obras de arte especiais). Mínimos de norma e folga de 15% mantidos em todos os degraus.</li>
    <li>O teto teórico usa a armadura igual à necessária em cada seção, sem barras nem espaçamentos comerciais.</li>
    <li>Valores do estudo paramétrico. O projeto final tem 194 kg/m³ e custa R$ 49 mil, ou R$ 64 mil com BDI.</li>
  </ul>
</div>

<!--
[Apêndice · Gustavo]

**Slide do Apêndice** · quem responde: Gustavo

Esta é a conta da cascata, feita no estudo paramétrico. Sem a barra da simetria o custo cai 0,5%; com 45 centímetros de ancoragem, 0,8%; com estribos mais ajustados, 1,0%. Com CIA de 1,0 na viga chega a 3,2%, refazendo o plano de emendas; no projeto, a junta de P2 mantém o CIA. O teto teórico, de 10,6%, usa a armadura exatamente igual à necessária.
-->

---
olho: Apêndice · 8 · Análise crítica
title: Custo da superestrutura e da ponte inteira
apoio: true
routeAlias: ap-alternativas
quem: Gustavo
---

<div class="g" style="grid-template-rows: auto auto; align-content: center; gap: 10px;">
  <table class="tab">
    <thead><tr><th>Alternativa do estudo</th><th class="d">Superestrutura</th><th class="d">Ponte inteira</th><th>O que se perde</th></tr></thead>
    <tbody>
      <tr><td>Mesmo vão, viga de 1,50 m e talão maior</td><td class="d">−R$ 47 mil (−3,2%)</td><td class="d">−R$ 39 mil (−1,7%)</td><td>pede estribo Ø 12,5 mm, fora da regra adotada</td></tr>
      <tr><td>Cinco vãos de 18,4 m</td><td class="d">−R$ 117 mil (−8,1%)</td><td class="d">+R$ 10 mil a +R$ 175 mil</td><td>um eixo de pilar a mais, e 2 dentro d'água</td></tr>
      <tr><td>Seis vãos de 15,3 m</td><td class="d">−R$ 200 mil (−13,8%)</td><td class="d">+R$ 50 mil a +R$ 364 mil</td><td>dois eixos de pilar a mais, e 1 dentro d'água</td></tr>
    </tbody>
  </table>
  <ul>
    <li>Diferenças em custo direto, para um tabuleiro, em relação ao projeto adotado, no estudo paramétrico.</li>
    <li>Na ponte inteira, a faixa vai da infraestrutura só com concreto à infraestrutura com fôrma e aço, estimada pelos volumes da concepção.</li>
    <li>Quatro vãos de 23 m é a única divisão com todos os pilares no seco. Acima de 1,95 m de viga, o gabarito de 3,0 m na cheia não fecha.</li>
  </ul>
</div>

<!--
[Apêndice · Gustavo]

**Slide do Apêndice** · quem responde: Gustavo

O estudo repete as verificações da Entrega 4 para outros vãos, alturas e seções. Só a superestrutura fica mais barata com vãos menores, mas a ponte inteira não, porque cada vão a mais traz um eixo de pilar, e alguns caem dentro da água. No mesmo vão, uma viga de 1,5 metro com talão maior economizaria 1,7% na ponte, mas pede estribo de 12,5, fora da regra que adotamos. A infraestrutura é estimada pelos volumes da concepção.
-->

---
olho: Apêndice · 8 · Estudo paramétrico
title: Como a altura da viga afeta o custo
apoio: true
routeAlias: ap-altura
quem: Gustavo
---

<div class="g" style="grid-template-rows: 400px auto; align-content: center; gap: 6px;">
  <div class="fig grafico-entrada"><img src="/img/s-estudo-mapa.png" alt="Mapa do custo da ponte por metro quadrado, por vão e altura da longarina"></div>
  <div>R$ por m² de ponte. <b>Branco:</b> passa. <b>Cinza:</b> o gabarito de 3,0 m não fecha. <b>Hachurado:</b> não passa. <b>Borda grossa:</b> o adotado, com vão de 23 m. Estudo paramétrico.</div>
</div>

<!--
[Apêndice · Gustavo]

**Slide do Apêndice** · quem responde: Gustavo

Cada casa do mapa é uma combinação de vão e altura, com seis longarinas e a seção da entrega. Em branco, as que passam nas verificações e respeitam o gabarito de 3 metros na cheia. No vão de 23 metros só a altura adotada fica em branco: abaixo dela as barras não cabem ou o estribo não basta, e acima o gabarito não fecha.
-->

---
olho: Apêndice · 3 · Método construtivo
title: Etapas da obra em 3D
apoio: true
routeAlias: ap-etapas3d
quem: Fabio
---

<div class="g">
  <div class="fig3d"><Ponte3D etapas /></div>
</div>

<!--
[Apêndice · Fabio]

**Slide do Apêndice** · quem responde: Fabio

O modelo monta a obra na ordem do memorial: fundações, pilares e travessas, aterro de E1, lançamento das longarinas tramo a tramo, transversinas, pré-lajes e capa de concreto, aterro de E2 e capa asfáltica. No PDF aparece só a obra pronta. As vigas são lançadas pela treliça a partir de E1.
-->

---
olho: Apêndice · 6 · Desenhos de detalhamento
title: Escalonamento e emendas
apoio: true
routeAlias: ap-emendas
quem: João Victor
---

<div class="g" style="grid-template-columns: 430px minmax(0,1fr); gap: 18px;">
  <div class="fig"><img src="/img/s-e4-escalonamento.png" alt="Diagrama decalado da meia-viga governante com as barras de 25 mm"></div>
  <ol class="didatico">
    <li><b>Necessária</b> (tracejada): a armadura que o momento pede em cada seção. <b>Decalada</b> (vermelha): a mesma curva deslocada para o apoio de <i>a</i>ℓ = 1,53 m junto de P2 e 1,62 m junto de P1; vale a envoltória das duas metades. <b>Disponível</b> (preta): os degraus das barras que existem.</li>
    <li>Cada <b>faixa embaixo</b> é um grupo de Ø 25, medido do eixo do apoio: 10 corridas de ponta a ponta e pares de 19,9, 17,9, 13,4 e 8,6 m, que começam em 1,55, 2,55, 4,80 e 7,20 m.</li>
    <li><b>Por que ali:</b> a ponta de cada par fica ℓb = 69 cm além do ponto B, onde as barras restantes bastam, arredondada em 5 cm para o lado do apoio.</li>
    <li><b>A verificação:</b> o degrau da disponível fica sempre acima da decalada; a menor folga é de 2,2 cm², em 7,2 m.</li>
    <li><b>Emendas por traspasse:</b> ℓ0t = 125 cm, alternadas entre barras vizinhas, até 36% das barras por seção (limite 50%).</li>
  </ol>
</div>

<!--
[Apêndice · João Victor]

**Slide do Apêndice** · quem responde: João Victor

Para quem responder sobre este diagrama: a linha vermelha é a armadura necessária deslocada de 1,53 metro para o apoio, e a preta, a que existe. Cada par de barras termina 69 centímetros além do ponto em que as restantes bastam, e a preta nunca cruza a vermelha: a menor folga é de 2,2 centímetros quadrados, em 7,2 metros. As emendas têm 125 centímetros, com até 36% das barras por seção.
-->

---
olho: Apêndice · Documentos
title: Relatório e folhas de desenho
apoio: true
routeAlias: ap-documentos
quem: João Victor
---

<VisorPdf :docs="[{ nome: 'Folha de detalhamento (A1)', arquivo: 'Entrega4-Folha-Detalhamento.pdf' }, { nome: 'Folha de forma (A2)', arquivo: 'Entrega4-Folha-Forma.pdf' }, { nome: 'Relatório final', arquivo: 'relatorio-final.pdf' }]" />

<!--
[Apêndice · João Victor]

**Slide do Apêndice** · quem responde: João Victor

As duas folhas e o relatório, para mostrar detalhes nas perguntas: roda do mouse ou pinça para o zoom, arrastar para mover, setas da barra para trocar de página.
-->

---
olho: Apêndice · Concepção
title: A ponte em planta
apoio: true
routeAlias: ap-planta
quem: Fabio
---

<div class="fig">
  <img src="/img/fig05_planta.png" alt="Planta da ponte: eixos E1, P1, P2, P3 e E2, quatro vãos de 23 m, dois tabuleiros de 15,15 m, juntas Jeene em E1, P2 e E2 e laje contínua sobre P1 e P3">
  <p class="leg">4 vãos de 23 m · dois tabuleiros, 30,40 m · 3 pilares Ø 100 por tabuleiro · juntas Jeene em E1, P2 e E2 · laje contínua sobre P1 e P3 · transversinas nos apoios e no meio do vão (E1, planta)</p>
</div>

<!--
[Apêndice · Fabio]

**Slide do Apêndice** · quem responde: Fabio

A ponte em planta: quatro vãos de 23 metros entre E1 e E2, dois tabuleiros gêmeos com a junta longitudinal no meio, três pilares de 1 metro por tabuleiro em cada eixo. As juntas Jeene ficam em E1, P2 e E2; sobre P1 e P3 a laje é contínua. As linhas transversais são as transversinas, nos apoios e no meio de cada vão.
-->
