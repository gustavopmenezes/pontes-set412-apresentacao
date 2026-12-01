---
theme: none
title: Puentes de Hormigón · Perfil 4 / Sección E0
titleTemplate: "%s"
info: Presentación final del trabajo práctico de SET 412 Puentes de Hormigón (EESC-USP, 2026/2). Grupo Fabio, Gustavo y João Victor.
author: Fabio Camargo Rodrigues, Gustavo Paixão Menezes e João Victor dos Santos Mendonça
favicon: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%231f2a37'/%3E%3Cpath d='M8 26h48M14 26v22M32 26v22M50 26v22' fill='none' stroke='%23faf9f6' stroke-width='5' stroke-linecap='round'/%3E%3C/svg%3E"
lang: es
seoMeta:
  ogTitle: Puentes de Hormigón · Perfil 4 / Sección E0
  ogDescription: "Presentación final de SET 412 (EESC-USP, 2026/2): puente de 92 m en 4 vanos de 23 m, vigas prefabricadas de hormigón armado."
  ogImage: https://gustavopmenezes.github.io/pontes-set412-apresentacao/og.jpg
  ogUrl: https://gustavopmenezes.github.io/pontes-set412-apresentacao/es/
  twitterCard: summary_large_image
  twitterImage: https://gustavopmenezes.github.io/pontes-set412-apresentacao/og.jpg
htmlAttrs:
  lang: es
canvasWidth: 980
aspectRatio: 16/9
colorSchema: light
routerMode: hash
transition: fade
selectable: true
drawings:
  enabled: false
record: false
download: false
fonts:
  provider: none
  sans: Source Sans 3
  mono: Consolas
defaults:
  layout: padrao
layout: capa
olho: SET 412 Puentes de Hormigón · EESC-USP · 2026/2 · Perfil 4, Sección E0
titulo: Puente de carretera con vigas prefabricadas de hormigón armado
quem: Fabio
tempo: 12
---

<div class="capa-linha">
  <div class="capa-nums"><b>92 m</b> en 4 vanos de 23 m · 6 vigas principales I por tablero · hormigón armado</div>
  <div class="capa-nomes">Fabio Camargo Rodrigues · Gustavo Paixão Menezes · João Victor dos Santos Mendonça</div>
</div>

<!--
[Fabio · 0:12 · acumulado 0:12]

**Quién habla: Fabio** · tiempo 0:12 · acumulado 0:12

Buenas tardes. Somos Fabio, Gustavo y João Victor. Nuestro proyecto es un puente de 92 metros de hormigón armado, sobre el Perfil 4.

**Pie:** sigue Fabio. Al decir "sobre el Perfil 4", avance a la apertura.
-->

---
olho: 1 · Datos del problema
title: De la carretera al puente
titulos: ["Sección E0", "Sección E0", "Perfil 4"]
quem: Fabio
tempo: 46
clicks: 6
mostrar: "sección, tableros, perfil, crecida, apoyos extremos y vanos; en el último clic, la cámara gira y entra el tráfico"
---

<div class="g" style="grid-template-rows: minmax(0,1fr); align-items: center;">
  <div style="width:920px; height:400px;"><Abertura /></div>
</div>

<!--
[Fabio · 0:46 · acumulado 0:58]

**Quién habla: Fabio** · tiempo 0:46 · acumulado 0:58

Recibimos la sección E0: tres carriles y dos arcenes, con 15,15 metros por tablero. [clic] Son dos tableros gemelos, uno por sentido: 30,40 metros. [clic] Con el Perfil 4, vimos dónde la carretera cruza el valle. [clic] En la crecida, el agua sube de 4,65 a 8,87 y cubre 82 metros. [clic] Los apoyos extremos quedan en los PK 0 y 92, en seco. [clic] Cuatro vanos iguales de 23 metros: una sola longitud de viga y las pilas en seco. [clic] La cámara gira y entra el tráfico en los dos sentidos.

**Pie:** sigue Fabio. Son seis clics, uno en cada marca. En el último paso, deje que la cámara termine el giro y muestre los coches antes de pasar a la vista explosionada.
-->

---
olho: 2 · Concepción
title: Salvando el vano
quem: Fabio
tempo: 8
mostrar: "de pasada: el corte lateral y la sección, con los cuatro números de la concepción"
---

<div class="g s3" style="grid-template-columns: 540px minmax(0,1fr); grid-template-rows: minmax(0,1fr) minmax(0,1fr); gap: 6px 18px;">
  <div class="fig"><img src="/img/s3-longitudinal.png" alt="Vista lateral del puente sobre el Perfil 4, con los vanos y las juntas"></div>
  <div class="nums" style="grid-row: 1 / span 2; grid-column: 2; grid-template-columns: 1fr; align-content: space-between; gap: 7px;">
    <div class="n"><div class="v">4 × 23 = 92 m</div><div class="r">pilas en seco, una sola viga; con vigas, pues la losa maciza solo llega a 20 m (Leonhardt, p. 72)</div></div>
    <div class="n"><div class="v">1,95 m de altura</div><div class="r">L/h = 11,8: rango de 10 a 15 (Clase 1; apuntes, Tabla 4.2)</div></div>
    <div class="n"><div class="v">6 cada 2,83 m</div><div class="r">alma de 20 cm; Leonhardt: 2 a 3,5 m y alma de 16 a 20 cm (apud El Debs y Takeya, p. 79)</div></div>
    <div class="n"><div class="v">3 diafragmas</div><div class="r">por tramo: en los apoyos y en el centro del vano</div></div>
    <div class="n"><div class="v">juntas en E1, P2, E2</div><div class="r">losa continua sobre P1 y P3; vigas simplemente apoyadas</div></div>
  </div>
  <div class="fig"><img src="/img/s3-secao.png" alt="Sección transversal de un tablero en el centro del vano"></div>
</div>

<!--
[Fabio · 0:08 · acumulado 1:06]

**Quién habla: Fabio** · tiempo 0:08 · acumulado 1:06

Diapositiva de paso. En resumen: cuatro vanos de 23 metros, vigas de 1,95 metros, seis por tablero.

**Pie:** sigue Fabio. Diapositiva de paso: muéstrela y siga. Al decir "seis por tablero", avance a las piezas.
-->

---
olho: 2 · Sección y sistema estructural
title: Las piezas de un tramo
quem: Fabio
tempo: 28
clicks: 1
anim: 12
mostrar: "las tarjetas de las piezas y el TB-450 pasando; en el clic, las piezas separándose, con las llaves de superestructura e infraestructura"
---

<div class="g s3" style="grid-template-columns: 350px 34px minmax(0,1fr); gap: 8px;">
  <div class="cartoes-pecas">
    <div class="grupo">
      <div class="cp"><div class="v">25 cm</div><div class="r">losa: prelosa 6 + hormigón in situ 19</div></div>
      <div class="cp"><div class="v">6 × I</div><div class="r">L1 a L6 cada 2,83 m; h 1,95 m</div></div>
      <div class="cp"><div class="v">3 × 40 × 170</div><div class="r">diafragmas por tramo (cm)</div></div>
      <div class="cp"><div class="v">4 cm</div><div class="r">juntas en E1, P2 y E2</div></div>
    </div>
    <div class="grupo">
      <div class="cp"><div class="v">30 × 30 cm</div><div class="r">apoyos de neopreno</div></div>
      <div class="cp"><div class="v">100 × 160</div><div class="r">vigas cabezal (cm)</div></div>
      <div class="cp"><div class="v">Ø 100 / Ø 80</div><div class="r">pilas y pilotes (cm)</div></div>
      <div class="cp tb"><div class="v">TB-450</div><div class="r">6 ruedas de 75 kN en 6,0 × 3,0 m, + 5 kN/m²</div></div>
    </div>
  </div>
  <div class="chaves" v-click="1">
    <div class="chave" style="flex: 0 0 41%;"><span>superestructura</span></div>
    <div class="chave" style="flex: 0 0 52%;"><span>apoyos e infraestructura</span></div>
  </div>
  <div style="width:100%; height:100%; min-height:0;"><Ponte3D explodida /></div>
</div>

<!--
[Fabio · 0:28 · acumulado 1:34]

**Quién habla: Fabio** · tiempo 0:28 · acumulado 1:34

En un tramo, la losa de 25 centímetros se apoya sobre seis vigas principales I cada 2,83 metros, con 1,95 de altura. Por encima pasa el TB-450. [clic] Encima de los apoyos de neopreno, la superestructura; debajo, vigas cabezal, pilas, encepados y pilotes. La losa es continua sobre P1 y P3, con juntas solo en los apoyos extremos y en P2.

**Pie:** sigue Fabio. Hay un clic, que separa las piezas. Al decir "en los apoyos extremos y en P2", avance al método constructivo.
-->

---
olho: 3 · Etapas de la obra
title: Método constructivo
quem: Fabio
tempo: 32
anim: 33
mostrar: "el montaje en bucle; las tarjetas siguen la etapa; en tono cálido lo prefabricado, en tono frío lo hormigonado in situ"
---

<MetodoConstrutivo />

<!--
[Fabio · 0:32 · acumulado 2:06]

**Quién habla: Fabio** · tiempo 0:32 · acumulado 2:06

En tono cálido, lo prefabricado: las vigas principales, de 437 kilonewtons, llegan listas y la viga lanzadora de 48 metros las coloca tramo a tramo. En tono frío, lo hormigonado in situ, que crece en el encofrado. Las vigas se apoyan en neopreno de 30 por 30 por 5 centímetros, sobre pedestales. Estimamos 22 semanas, cerrando con la prueba de carga. João Victor muestra las cargas.

**Pie:** pasa a João Victor. Al oír "muestra las cargas", João Victor avanza la diapositiva y empieza.
-->

---
olho: 4 · Tren tipo y envolventes
title: Cargas y esfuerzos en la L1
quem: João Victor
tempo: 40
clicks: 2
anim: 3
mostrar: "las cuentas de la carga permanente; en el 1.er clic, el TB-450 en la calzada (planta y alzado) y el tren tipo; en el 2.º, las envolventes dibujándose"
---

<div class="s5">
  <div v-click-hide="1" class="s5-a col" style="justify-content: space-evenly; align-items: center;">
    <div class="tit2">Carga permanente por viga principal (el tablero dividido entre las 6 vigas)</div>
    <table class="tab cargas grande">
      <tbody>
        <tr><td>viga</td><td><K f="0{,}762 \times 25" /></td><td class="d">19,1 kN/m</td></tr>
        <tr><td>losa de 25 cm</td><td><K f="0{,}25 \times 15{,}15 \times 25 \div 6" /></td><td class="d">15,8 kN/m</td></tr>
        <tr><td>barreras, capa asfáltica y recapado</td><td><K f="(10{,}72 + 10{,}33 + 28{,}70) \div 6" /></td><td class="d">8,3 kN/m</td></tr>
        <tr class="gov"><td>g, carga distribuida</td><td><K f="258{,}74 \div 6" /></td><td class="d">43,1 kN/m</td></tr>
        <tr><td>diafragma central, concentrada</td><td><K f="2{,}63 \times 1{,}70 \times 0{,}40 \times 25 \div 2" /></td><td class="d">22,4 kN</td></tr>
      </tbody>
    </table>
  </div>
  <div v-click="[1, 2]" class="s5-b g" style="grid-template-columns: 509px 380px; justify-content: space-between;">
    <div class="col" style="justify-content: center;"><img src="/img/s-tb450-planta.png" style="width: 509px;" alt="Planta del tablero con los 3 carriles, los arcenes y el TB-450 junto a la barrera del lado de la L1, con las cotas del vehículo"></div>
    <div class="col" style="justify-content: space-between;">
      <img src="/img/s-tb450-vista.png" style="width: 380px;" alt="Vista lateral del TB-450 con los 3 ejes a 1,5 m y la sobrecarga uniforme">
      <img src="/img/s-e2-trem-tipo.png" style="width: 380px;" alt="Tren tipo completo y simplificado de la viga principal L1">
      <div class="mini">1.ª rueda a 0,50 m de la barrera: <K f="Q = 75\,(0{,}504 + 0{,}403)\,\varphi = 68{,}0\,\varphi" /> kN por eje</div>
    </div>
  </div>
  <div v-click="2" class="s5-env">
    <div class="g" style="grid-template-columns: 450px 450px; justify-content: space-between; align-items: center;">
      <div class="env"><img src="/img/s-e3-envM-base.png" alt="Envolvente de momento flector de la L1"><img class="linhas" src="/img/s-e3-envM-linhas.png" alt=""></div>
      <div class="env"><img src="/img/s-e3-envV-base.png" alt="Envolvente de esfuerzo cortante de la L1"><img class="linhas" src="/img/s-e3-envV-linhas.png" alt=""></div>
    </div>
    <div class="nums" style="grid-template-columns: repeat(4, 1fr);">
      <div class="n"><div class="v">1,23</div><div class="r">impacto <K f="\varphi" /> en el vano</div></div>
      <div class="n"><div class="v">1,53</div><div class="r">con CIA, junto a P2</div></div>
      <div class="n"><div class="v">7 282 <small>kN·m</small></div><div class="r">de cálculo, en el vano</div></div>
      <div class="n"><div class="v">1 401 <small>kN</small></div><div class="r">de cálculo, en P2</div></div>
    </div>
    <p class="mini">Franja gris: en los 5 m junto a la junta de P2 entra el CIA de 1,25; en x = 18 m el <K f="\varphi" /> pasa de 1,23 a 1,53 y el <K f="M_d" /> salta de 4 917 a 5 473 kN·m. Gráficos: envolventes características, <K f="g + \varphi\,q" />.</p>
  </div>
</div>

<!--
[João Victor · 0:40 · acumulado 2:46]

**Quién habla: João Victor** · tiempo 0:40 · acumulado 2:46

La carga permanente de una viga principal suma 43,1 kilonewtons por metro, más 22,4 del diafragma. [clic] El TB-450 pegado a la barrera es el que más carga la L1: 68 φ por eje. [clic] El salto en 18 metros es el CIA, de 1,23 a 1,53. En el vano, el momento de cálculo es de 7 282 kilonewtons-metro; en P2, el cortante es de 1 401.

**Pie:** sigue João Victor. Hay dos clics. Al decir "1 401", avance a la tabla de las verificaciones.
-->

---
olho: 5 · Resultados de las verificaciones
title: La fatiga de los estribos tiene el menor margen
quem: João Victor
tempo: 30
mostrar: "la columna de las fórmulas y la del margen; las dos filas de la fatiga de las barras; por último la fila en negrita de los estribos"
---

<div class="g" style="grid-template-rows: auto auto; align-content: center; gap: 10px;">
  <table class="tab fm">
    <thead><tr><th>Verificación de la viga principal L1</th><th>Fórmula usada</th><th class="d">Valor</th><th class="d">Límite</th><th class="d">Margen</th><th style="width:64px;">Uso</th></tr></thead>
    <tbody>
      <tr><td>Flexión en ELU</td><td><K f="A_s = M_d/(f_{yd}\,z)" /></td><td class="d">81,3 cm²</td><td class="d">88,4 cm²</td><td class="d">8%</td><td><div class="barra"><i style="width:92%"></i></div></td></tr>
      <tr><td>Biela comprimida</td><td><K f="V_{Rd2} = 0{,}27\,\alpha_{v2}\,f_{cd}\,b_w\,d" /></td><td class="d">1 401 kN</td><td class="d">2 718 kN</td><td class="d">48%</td><td><div class="barra"><i style="width:52%"></i></div></td></tr>
      <tr><td>Estribos en ELU, en P2</td><td><K f="A_{sw}/s = (V_d - V_{c0})/(0{,}9\,d\,f_{ywd})" /></td><td class="d">11,7 cm²/m</td><td class="d">15,7 cm²/m</td><td class="d">26%</td><td><div class="barra"><i style="width:74%"></i></div></td></tr>
      <tr><td>Fatiga de las barras, Clase 8</td><td><K f="\Delta\sigma_s = \Delta M/(z\,A_s)" /> y estado II</td><td class="d">67,8 y 67,4 MPa</td><td class="d">175 MPa</td><td class="d">61%</td><td><div class="barra"><i style="width:39%"></i></div></td></tr>
      <tr><td>Fatiga del hormigón</td><td><K f="\eta_c\,\gamma_f\,\sigma_{c2} \le 0{,}45\,f_{cd}" /></td><td class="d">4,14 MPa</td><td class="d">12,9 MPa</td><td class="d">68%</td><td><div class="barra"><i style="width:32%"></i></div></td></tr>
      <tr class="gov"><td>Fatiga de los estribos, a 19,55 m</td><td><K f="\Delta\sigma_{sw} = \Delta V/(0{,}9\,d\,A_{sw}/s)" /></td><td class="d">84,2 MPa</td><td class="d">85 MPa</td><td class="d">1%</td><td><div class="barra"><i style="width:99%"></i></div></td></tr>
      <tr><td>Abertura de fisuras</td><td><K f="w_k = \min(w_1;\,w_2)" /></td><td class="d">0,146 mm</td><td class="d">0,3 mm</td><td class="d">51%</td><td><div class="barra"><i style="width:49%"></i></div></td></tr>
      <tr><td>Anclaje en el apoyo</td><td><K f="\ell_{b,nec} = \alpha\,\ell_b\,A_{s,calc}/A_{s,ef}" /></td><td class="d">33,0 cm</td><td class="d">35,0 cm</td><td class="d">6%</td><td><div class="barra"><i style="width:94%"></i></div></td></tr>
    </tbody>
  </table>
  <div class="evita">
    <div class="evita-tit">Lo que evitan los criterios más ajustados</div>
    <ul>
      <li><b>Fatiga de los estribos, 84 de 85 MPa:</b> fisuras inclinadas junto a P2 que crecen con cada camión hasta romper el estribo en el doblez (NBR 6118, apartado 23.5).</li>
      <li><b>Anclaje, 33 de 35 cm:</b> barras deslizando en el extremo de la viga, sobre el aparato de apoyo (NBR 6118, apartado 9.4).</li>
      <li><b>Flexión, 18 Ø 25 (el cálculo pide 17):</b> fisuras de flexión abiertas y flecha mayor en el centro del vano.</li>
    </ul>
  </div>
</div>

<!--
[João Victor · 0:30 · acumulado 3:16]

**Quién habla: João Victor** · tiempo 0:30 · acumulado 3:16

Todas las verificaciones cumplen. En flexión, el cálculo pide 17 barras de 25 y adoptamos 18. La fatiga de las barras da 67 megapascales por los dos caminos de la Clase 8, con 61% de margen. El punto más ajustado es el estribo junto a P2, a 19,55 metros: 84 megapascales para un límite de 85.

**Pie:** sigue João Victor. Al decir "un límite de 85", avance a las fuerzas horizontales.
-->

---
olho: 5 · Resultados de las verificaciones
title: Fuerzas horizontales en los apoyos
quem: João Victor
tempo: 12
mostrar: "de pasada: la rigidez y la parte de cada apoyo, el centro elástico y las dos verificaciones del neopreno"
---

<div class="g s-horiz-g" style="grid-template-rows: 280px auto auto auto; align-content: space-between; gap: 2px;">
  <div class="fig"><img src="/img/s-horiz.es.png" alt="Tramo continuo E1-P1-P2 con el frenado de 165 kN, el centro elástico a 20,7 m de E1 y la fuerza en cada apoyo: E1 146 kN, P1 90 kN, P2 115 kN"></div>
  <table class="tab fm">
    <thead><tr><th>Apoyo del tramo E1-P2</th><th class="d">Rigidez <K f="k" /></th><th class="d">Parte</th><th class="d">Frenado</th><th class="d">Temperatura</th><th class="d">Total</th><th class="d">Neopreno</th></tr></thead>
    <tbody>
      <tr><td>E1: 6 aparatos</td><td class="d">15 000 kN/m</td><td class="d">32%</td><td class="d">53 kN</td><td class="d">93 kN</td><td class="d">146 kN</td><td class="d"><K f="\gamma" /> = 0,27 de 0,5</td></tr>
      <tr><td>P1: 12 aparatos + 3 pilas</td><td class="d">21 200 kN/m</td><td class="d">46%</td><td class="d">75 kN</td><td class="d">15 kN</td><td class="d">90 kN</td><td class="d"></td></tr>
      <tr><td>P2: 6 aparatos + 3 pilas</td><td class="d">10 300 kN/m</td><td class="d">22%</td><td class="d">37 kN</td><td class="d">78 kN</td><td class="d">115 kN</td><td class="d">σ = 10,9 de 11 MPa</td></tr>
    </tbody>
  </table>
  <div class="xce"><K f="x_{CE} = \sum k_i\,x_i \,/\, \sum k_i = (15\,000 \cdot 0 + 21\,200 \cdot 23 + 10\,300 \cdot 46) \,/\, 46\,500 = 20{,}7\ \text{m}" /></div>
  <p class="mini">Rigidez (Actividad 3): neopreno <K f="G\,A/h" /> en serie con las pilas <K f="3EI/L^3" />; temperatura y retracción parten del centro elástico y se equilibran (93 = 15 + 78).</p>
</div>

<!--
[João Victor · 0:12 · acumulado 3:28]

**Quién habla: João Victor** · tiempo 0:12 · acumulado 3:28

En horizontal, el frenado de 165 kilonewtons se reparte según la rigidez de los apoyos; el neopreno queda en 0,27 de distorsión, para 0,5.

**Pie:** sigue João Victor. Diapositiva de paso. Al decir "para 0,5", avance a la geometría de la viga.
-->

---
olho: 6 · Planos de detalle (1 de 3)
title: La geometría de la viga principal
anim: 3
quem: João Victor
tempo: 30
clicks: 4
mostrar: "el corte A-A y el alzado; abajo, la cara y la perspectiva juntas: la armadura colocada; en cada clic, encofrado, hormigonado, desencofrado y la viga entera"
---

<div class="g" style="grid-template-columns: 300px minmax(0,1fr); gap: 20px;">
  <div class="fig"><img src="/img/s-e4-forma-corte.png" alt="Corte A-A de la viga principal, acotado en centímetros"></div>
  <div class="col">
    <div class="fig" style="flex: 0 0 154px;"><img src="/img/s-e4-forma-elev.png" alt="Alzado de la viga principal, con aparatos de apoyo, diafragmas y losa en trazos"></div>
    <div style="flex: 1 1 0; min-height: 215px;"><VigaArmada forma /></div>
    <p class="leg">viga de <b>23 m</b> × <b>195 cm</b>; ala 100 × 16, alma 20, talón 60 × 25, cartelas 30 y 21, neopreno 30 × 30 a 23 del extremo (cm). <b>Encofrado metálico único</b>, reutilizado en las 48 vigas principales; en el coste, 20 usos (SICRO) y 119 m² por viga.</p>
  </div>
</div>

<!--
[João Victor · 0:30 · acumulado 3:58]

**Quién habla: João Victor** · tiempo 0:30 · acumulado 3:58

La geometría de la viga: ala de 100 por 16, alma de 20 y talón de 60 por 25. Primero la armadura: barras de 25 en el talón, estribos, piel y ala. [clic] El encofrado es metálico, uno solo, para las 48 vigas principales: 119 metros cuadrados por viga. [clic] Hormigonado, [clic] desencofrado, [clic] y la viga de 23 metros y 195 centímetros.

**Pie:** sigue João Victor. Son cuatro clics, uno por etapa. Al decir "195 centímetros", avance a los estribos.
-->

---
olho: 6 · Planos de detalle (2 de 3)
title: "Detalle: estribos"
quem: João Victor
tempo: 9
mostrar: "de pasada: N7, N8 y N11 dibujados sueltos, con los tramos y los ángulos; el detalle del extremo del N8"
---

<div class="g" style="grid-template-rows: 330px auto; align-content: space-evenly; gap: 10px;">
  <div class="fig"><img src="/img/s-e4-estribos-soltos.png" alt="Estribos N7, N8 y N11 dibujados sueltos, con los tramos acotados en centímetros y los ángulos de los ganchos"></div>
  <p class="leg">Medidas por los ejes, en cm. En el N8, 146° es el ángulo interno del doblez, entre la rama inclinada y la patilla: la barra gira 34°. En la referencia de la Clase 12 son 136°, porque el ángulo sigue la inclinación de la cartela. Patillas de 10 cm, mandril de 3 Ø.</p>
</div>

<!--
[João Victor · 0:09 · acumulado 4:07]

**Quién habla: João Victor** · tiempo 0:09 · acumulado 4:07

Los estribos: el N7 en J, el N8 por la cartela, con el doblez de 146 grados, y el N11 del ala.

**Pie:** sigue João Victor. Diapositiva de paso. Al decir "el N11 del ala", avance a los cortes.
-->

---
olho: 6 · Planos de detalle (3 de 3)
title: "Detalle: armadura"
quem: João Victor
tempo: 27
mostrar: "en los cortes, las barras del apoyo al centro del vano; en el detalle, el N7 en J y el N8 por la cartela"
---

<div class="g" style="grid-template-columns: 470px minmax(0,1fr); gap: 16px;">
  <div class="fig">
    <img src="/img/s-e4-secoes.png" alt="Cortes A-A, B-B y C-C de la viga principal, con los estribos corregidos">
    <p class="leg">18 Ø 25 en el centro del vano · 16 en B-B · 10 en el apoyo</p>
  </div>
  <div class="fig">
    <img src="/img/s-e4-estribo.png" alt="Estribos corregidos: N7 en J, dos barras por posición, y N8 siguiendo la cartela">
    <p class="leg">N7: 269 cm, patilla de 17,5 cm en la losa · N8: 233 cm, ganchos de 146°</p>
  </div>
</div>

<!--
[João Victor · 0:27 · acumulado 4:34]

**Quién habla: João Victor** · tiempo 0:27 · acumulado 4:34

En el armado corregido, el estribo del alma es abierto: dos barras en J, con las patillas entrando 17,5 centímetros en la losa. El del talón sigue la cartela, con ganchos de 146 grados. En los cortes, son 18 barras de 25 en el centro del vano, 16 en B-B y 10 en el apoyo. Gustavo muestra las cuantías y el coste.

**Pie:** pasa a Gustavo. Al oír "las cuantías y el coste", Gustavo avanza la diapositiva y empieza.
-->

---
olho: 7 · Cuantías de acero y espesor medio
title: Cuánto acero y hormigón usamos
quem: Gustavo
tempo: 26
mostrar: "los tres números grandes; abajo, la regla con la L1 entre los otros proyectos"
---

<div class="g s9" style="grid-template-rows: auto minmax(0,1fr) auto; gap: 12px;">
  <div class="nums" style="grid-template-columns: repeat(3, 1fr); gap: 8px 22px;">
    <div class="n g3"><div class="v">189 <small>kg/m³</small></div><div class="r">3 313 kg ÷ 17,5 m³ de viga, con 15% de margen</div></div>
    <div class="n g3"><div class="v">63,4 <small>cm</small></div><div class="r">espesor medio: hormigón de un tramo ÷ área del tablero, una losa maciza equivalente</div></div>
    <div class="n g3"><div class="v">57 <small>kg/m²</small></div><div class="r">acero de las 6 vigas principales ÷ área de tablero</div></div>
  </div>
  <div class="g" style="grid-template-columns: minmax(0,1.3fr) minmax(0,1fr); gap: 26px; align-content: center;">
    <div>
      <div class="tit2">Acero de una viga principal: 2 881 kg sin margen</div>
      <div class="comp">
        <div>Barras Ø 25 de flexión</div><div class="barra"><i style="width:100%"></i></div><div class="q">1 343 kg · 47%</div>
        <div>Estribos Ø 10, N7 y N8</div><div class="barra"><i style="width:59.1%"></i></div><div class="q">794 kg · 28%</div>
        <div>Piezas de detalle</div><div class="barra"><i style="width:23.5%"></i></div><div class="q">316 kg · 11%</div>
        <div>Armadura de piel Ø 10</div><div class="barra"><i style="width:21.0%"></i></div><div class="q">283 kg · 10%</div>
        <div>Armadura superior 4 Ø 16</div><div class="barra"><i style="width:10.8%"></i></div><div class="q">145 kg · 5%</div>
      </div>
    </div>
    <div>
      <div class="tit2">Hormigón de un tramo: 221 m³</div>
      <div class="comp">
        <div>6 vigas principales</div><div class="barra"><i style="width:100%"></i></div><div class="q">105 m³</div>
        <div>Losa de 25 cm</div><div class="barra"><i style="width:83%"></i></div><div class="q">87,1 m³</div>
        <div>3 diafragmas</div><div class="barra"><i style="width:27.5%"></i></div><div class="q">28,9 m³</div>
      </div>
    </div>
  </div>
  <div class="regua">
    <div class="regua-tit">¿Es mucho o poco? Cuantía de acero de la viga principal (kg/m³)</div>
    <div class="regua-trilho">
      <div class="faixa" style="left:7.4%; width:18.5%;"></div>
      <div class="marca" style="left:25.6%;"></div><div class="rot ano n0 dir" style="right:74.8%;">2020</div>
      <div class="marca" style="left:28.1%;"></div><div class="rot ano n0 dir" style="left:28.5%;">2019</div>
      <div class="marca" style="left:65.9%;"></div><div class="rot ano n0" style="left:65.9%;">2018</div>
      <div class="marca" style="left:94.4%;"></div><div class="rot ano n0 dir" style="right:5.6%;">Viaducto 1: 315</div>
      <div class="marca nossa" style="left:42.2%;"></div><div class="rot topo nossa dir" style="right:58.4%;">L1: 174, misma base</div>
      <div class="marca nossa" style="left:47.8%;"></div><div class="rot topo nossa" style="left:48.4%;">L1: 189, con 15% de margen</div>
      <div class="tick" style="left:14.8%;">100</div>
      <div class="tick" style="left:33.3%;">150</div>
      <div class="tick" style="left:51.9%;">200</div>
      <div class="tick" style="left:70.4%;">250</div>
      <div class="tick" style="left:88.9%;">300</div>
    </div>
    <p class="mini">Años: equipos anteriores; ellos y el Viaducto 1 de la asignatura están sin margen y con solapes, como el 174 de la L1; el 189 es la cuantía de la guía del trabajo, con 15% de margen. Franja gris: pretensadas de 20 m, 80 a 130 de armadura pasiva (Coelho, 2023).</p>
  </div>
</div>

<!--
[Gustavo · 0:26 · acumulado 5:00]

**Quién habla: Gustavo** · tiempo 0:26 · acumulado 5:00

Una viga principal lleva 3 313 kilos de acero con el margen de 15%: 189 kilos por metro cúbico. El espesor medio es de 63,4 centímetros, y son 57 kilos por metro cuadrado. En la misma base que los otros proyectos, sin margen, la L1 queda en 174, por debajo de los 315 del Viaducto 1.

**Pie:** sigue Gustavo. Al decir "315 del Viaducto 1", avance al coste.
-->

---
olho: 7 · Cuantías y coste (estimación)
title: Cuánto cuesta una viga principal
anim: 12
quem: Gustavo
tempo: 26
mostrar: "la fila del total; después la viga principal y los números de la derecha"
---

<div class="g s11" style="grid-template-columns: minmax(0,1fr) 300px; gap: 20px;">
  <div>
    <table class="tab custo">
      <thead><tr><th>Partida, por viga principal</th><th class="d">Cantidad</th><th class="d">Precio unit.</th><th class="d">Total</th></tr></thead>
      <tbody>
        <tr><td>Armado CA-50 Ø 25</td><td class="d">1 545 kg</td><td class="d">R$ 8,71</td><td class="d">R$ 13,5 mil</td></tr>
        <tr><td>Armado CA-50 Ø 16</td><td class="d">166 kg</td><td class="d">R$ 7,92</td><td class="d">R$ 1,3 mil</td></tr>
        <tr><td>Armado CA-50 Ø 10</td><td class="d">1 435 kg</td><td class="d">R$ 10,1</td><td class="d">R$ 14,5 mil</td></tr>
        <tr><td>Armado CA-50 Ø 8</td><td class="d">168 kg</td><td class="d">R$ 11,6</td><td class="d">R$ 2,0 mil</td></tr>
        <tr><td>Hormigón C40, con vertido</td><td class="d">17,5 m³</td><td class="d">R$ 665</td><td class="d">R$ 11,6 mil</td></tr>
        <tr><td>Encofrado metálico</td><td class="d">119 m²</td><td class="d">R$ 43,2</td><td class="d">R$ 5,1 mil</td></tr>
        <tr class="gov"><td>Coste directo de una viga principal</td><td class="d"></td><td class="d"></td><td class="d">R$ 48,0 mil</td></tr>
      </tbody>
    </table>
    <div class="aviso"><b>Coste directo estimado de la viga principal terminada en obra.</b> Acero: 65% del coste. Precios de São Paulo, sin desoneración: SINAPI de 10/2026 y, en el encofrado, SICRO de 07/2026. Material: 84%. Mano de obra: 16%. <b>BDI:</b> de 21% (TCU, Acórdão 2622/2013, media) a 30% (DNIT, obras de arte especiales), o de R$ 58 mil a R$ 62 mil por viga principal.</div>
  </div>
  <div class="col">
    <div class="fig3d" style="flex: 1 1 0;"><VigaArmada /></div>
    <div class="nums" style="grid-template-columns: 1fr; gap: 6px;">
      <div class="n"><div class="v">R$ 826 <small>por m²</small></div><div class="r">de tablero; R$ 1 074 con BDI de 30%</div></div>
      <div class="n" v-click><div class="v">R$ 62 mil</div><div class="r">con BDI de 30% (DNIT)</div></div>
    </div>
  </div>
</div>

<!--
[Gustavo · 0:26 · acumulado 5:26]

**Quién habla: Gustavo** · tiempo 0:26 · acumulado 5:26

Según el SINAPI de octubre, una viga principal cuesta unos 48 mil reales de coste directo, y el 65% de eso es acero. Son 826 reales por metro cuadrado. [clic] Con el BDI del DNIT, de 30%, llega a 62 mil; con el del TCU, 58 mil.

**Pie:** sigue Gustavo. Hay un clic en esta diapositiva, que muestra el precio con BDI. Fuentes: DNIT, BDI de referencia del SICRO para obras de arte especiales, porte medio, 30%; TCU, Acórdão 2622/2013, carreteras y ferrocarriles, media de 21% (direcciones en PRECOS.md). Al decir "con el del TCU, 58 mil", avance al análisis crítico.
-->

---
olho: 8 · Análisis crítico (1 de 2)
title: Qué cambia con otro vano u otra altura
anim: 4
quem: Gustavo
tempo: 30
clicks: 1
titulos: ["Coste por m² × vano: son curvas", "Qué cambia con otro vano u otra altura"]
mostrar: "en 2D, las curvas por altura formándose punto a punto; en el clic, la superficie en 3D"
---

<div class="g" style="grid-template-columns: 600px minmax(0,1fr); gap: 20px;">
  <div style="position: relative; width:600px; height:400px;">
    <div v-click-hide="1" style="position:absolute; inset:0;"><CurvasCusto /></div>
    <div v-click="1" style="position:absolute; inset:0;"><Superficie /></div>
  </div>
  <div class="col" style="justify-content: center; gap: 14px;">
    <div class="frase">Vano mayor: viga más cara, pero menos pilas. El mínimo viable queda en 23&nbsp;m y 1,95&nbsp;m: R$&nbsp;1 658 por m².</div>
    <div class="mini">Coste directo del puente por m² de tablero, sin BDI, con la infraestructura estimada. Vanos: divisiones enteras de los 92 m. En beige, no se respeta el gálibo; en rayado, no cumple. Con 5 vanos, dos pilas caen en el agua. Curvas: alturas de 1,50 a 1,95 m, de 0,15 en 0,15; gris discontinuo, no se respeta el gálibo. Estudio paramétrico.</div>
  </div>
</div>

<!--
[Gustavo · 0:30 · acumulado 5:56]

**Quién habla: Gustavo** · tiempo 0:30 · acumulado 5:56

¿Podría ser mejor la solución? En la concepción, no. Cada altura de viga da una curva: un vano mayor encarece la viga, pero quita pilas, encepados y pilotes, y el coste por metro cuadrado baja hasta 23 metros. [clic] En la superficie, por encima de eso la viga no cumple. El punto viable más bajo es el nuestro, 1 658 reales por metro cuadrado.

**Pie:** sigue Gustavo. Al decir "por metro cuadrado", avance al acero.
-->

---
olho: 8 · Análisis crítico (2 de 2)
title: Cuánto se puede ahorrar en acero
quem: Gustavo
tempo: 26
mostrar: "la cascada en miles de R$ por viga principal; después las dos conclusiones abajo"
---

<div class="g" style="grid-template-rows: 262px auto auto; align-content: space-between; gap: 8px;">
  <div class="fig grafico-entrada"><img src="/img/s-estudo-cascata.png" alt="Coste directo de una viga principal, en miles de R$, reduciendo el acero en escalones, del adoptado al techo teórico"></div>
  <div class="nums" style="grid-template-columns: 1.3fr 1fr 1fr;">
    <div class="n"><div class="v">1,0%</div><div class="r">sin la 18.ª barra, con 45 cm de anclaje y estribos ajustados</div></div>
    <div class="n"><div class="v">3,2%</div><div class="r">si el CIA de la viga fuera 1,0; la junta de P2 mantiene el CIA</div></div>
    <div class="n"><div class="v">10,6%</div><div class="r">techo teórico: armadura igual a la necesaria, sin barras comerciales</div></div>
  </div>
  <div class="g" style="grid-template-columns: 1fr 1fr; gap: 20px;">
    <div class="frase" style="font-size: 21px;"><b>Concepción</b> (vano, altura, n.º de vigas): lo adoptado es el punto viable más barato del estudio.</div>
    <div class="frase" style="font-size: 21px;"><b>Detalle</b>, misma geometría: cerca del 1% del acero; L1 con 174 kg/m³ frente a 315 del Viaducto 1.</div>
  </div>
</div>

<!--
[Gustavo · 0:26 · acumulado 6:22]

**Quién habla: Gustavo** · tiempo 0:26 · acumulado 6:22

Son dos conclusiones. En la concepción, lo adoptado es el punto viable más barato. En el detalle, con la misma geometría, quitamos el 1% del acero; 3,2% si el CIA de la viga fuera 1,0. El techo teórico, de 10,6%, usa la armadura igual a la necesaria.

**Pie:** sigue Gustavo. Al decir "igual a la necesaria", avance al coste del puente.
-->

---
olho: 7 · Coste de la obra (estimación)
title: Cuánto cuesta el puente
quem: Gustavo
tempo: 22
mostrar: "la tabla calculado y estimado; abajo, destacado, el total con BDI; justo debajo, la frase"
---

<div class="g" style="grid-template-rows: auto auto auto auto; align-content: space-between; gap: 8px;">
  <table class="tab custo-ponte">
    <thead><tr><th>Partida, dos tableros de 92 m</th><th>Origen</th><th class="d">Coste directo</th></tr></thead>
    <tbody>
      <tr><td>48 vigas principales de R$ 48 mil</td><td>calculado</td><td class="d">R$ 2,30 millones</td></tr>
      <tr><td>Losa y diafragmas</td><td>estimado</td><td class="d">R$ 0,73 millones</td></tr>
      <tr><td>Montaje: lanzamiento y aparatos de apoyo</td><td>estimado</td><td class="d">R$ 0,44 millones</td></tr>
      <tr><td>Infraestructura</td><td>estimado</td><td class="d">R$ 0,39 a 1,27 millones</td></tr>
    </tbody>
  </table>
  <div class="total-ponte">
    <div class="lado"><b>R$ 3,9 a 4,7 millones</b><span>coste directo</span></div>
    <div class="centro"><div class="v">R$ 5 a 6 millones · ≈ 5 meses</div><div class="r">el puente con BDI de 30% (DNIT), R$ 5,0 a 6,2 millones; plazo estimado de 22 semanas</div></div>
    <div class="lado"><b>R$ 1,8 a 2,2 mil</b><span>por m² de tablero, con BDI</span></div>
  </div>
  <div class="frase grande">Es el capital para que 2 a 3 familias de 4 personas vivan de rentas según el estándar del DIEESE.</div>
  <p class="mini">Con el BDI de 21% (TCU), R$ 4,7 a 5,7 millones. Salario mínimo necesario (DIEESE, mayo de 2026): R$ 8,0 mil al mes, R$ 96 mil al año; con retirada real de 4% anual, unos R$ 2,4 millones por familia. Estimados: volúmenes de la Entrega 1 y precios SINAPI y SICRO, como en el estudio paramétrico.</p>
</div>

<!--
[Gustavo · 0:22 · acumulado 6:44]

**Quién habla: Gustavo** · tiempo 0:22 · acumulado 6:44

Sumando las vigas principales calculadas y el resto estimado, el puente cuesta de 5 a 6 millones de reales con el BDI del DNIT, entre 1,8 y 2,2 mil reales por metro cuadrado, en unos 5 meses de obra. Para dar escala: es el capital para que dos a tres familias vivan de rentas según el estándar del DIEESE. Gracias.

**Pie:** fin de la presentación. Después del "gracias", avance una vez: la diapositiva de cierre queda abierta durante los 3 minutos de preguntas. Las diapositivas siguientes son el Apéndice, y responde quien presentó el tema.
-->

---
layout: obrigado
title: ¡Gracias!
apoio: true
quem: Gustavo
---

<div class="obr-titulo">¡Gracias!</div>
<div class="obr-nomes">Fabio Camargo Rodrigues · Gustavo Paixão Menezes · João Victor dos Santos Mendonça</div>

<!--
[Apéndice · Gustavo]

**Diapositiva del Apéndice** · quién responde: Gustavo

Cierre. Queda abierta durante las preguntas: el puente en uso, visto desde la orilla, con el día y la noche pasando y el tráfico en los dos sentidos. Para responder, vaya directo a la diapositiva de apoyo del tema.
-->

---
olho: Apéndice
title: Material de la presentación
apoio: true
quem: Gustavo
---

<div class="links">
  <a href="https://gustavopmenezes.github.io/pontes-set412-apresentacao/BRIEFING.pdf" target="_blank" rel="noopener"><span class="ic">📋</span><b>Briefing</b><em>una hoja: quién dice qué y las preguntas probables</em></a>
  <a href="https://gustavopmenezes.github.io/pontes-set412-apresentacao/apresentacao-final-COM-NOTAS.pdf" target="_blank" rel="noopener"><span class="ic">🗣️</span><b>Guion</b><em>las diapositivas con las notas de cada uno</em></a>
  <a href="https://gustavopmenezes.github.io/pontes-set412-apresentacao/entrega4-rev3-pacote.pdf" target="_blank" rel="noopener"><span class="ic">📘</span><b>Informe final</b><em>paquete de la Entrega 4 corregida, con las Entregas 1 a 3</em></a>
  <a href="https://gustavopmenezes.github.io/pontes-set412-apresentacao/Entrega4-Folha-Detalhamento.pdf" target="_blank" rel="noopener"><span class="ic">📐</span><b>Plano de detalle (A1)</b><em>armado de la viga principal</em></a>
  <a href="https://gustavopmenezes.github.io/pontes-set412-apresentacao/Entrega4-Folha-Forma.pdf" target="_blank" rel="noopener"><span class="ic">📏</span><b>Plano de encofrado (A2)</b><em>geometría de la viga principal</em></a>
  <a href="https://gustavopmenezes.github.io/pontes-set412-apresentacao/apresentacao-final.pdf" target="_blank" rel="noopener"><span class="ic">🖨️</span><b>Diapositivas en PDF</b><em>esta presentación</em></a>
  <a href="https://github.com/gustavopmenezes/pontes-set412-apresentacao" target="_blank" rel="noopener"><span class="ic">💻</span><b>Repositorio</b><em>el código de las diapositivas, de las figuras y del verificador de números</em></a>
</div>

<!--
[Apéndice · Gustavo]

**Diapositiva del Apéndice** · quién responde: Gustavo

Enlaces al material: briefing, guion, informe final, los dos planos, las diapositivas en PDF y el repositorio. Se abren en una pestaña nueva.
-->

---
olho: Apéndice · 8 · Análisis crítico
title: Por qué el coste por m² tiene un mínimo en 23 m
apoio: true
quem: Gustavo
---

<div class="g" style="grid-template-rows: auto 360px auto; gap: 8px;">
  <div class="frase">Vano mayor: viga más cara, pero menos pilas; mínimo viable en 23 m, R$&nbsp;1 658 por m².</div>
  <div class="fig"><img src="/img/s-estudo-parcelas.png" alt="Coste directo por metro cuadrado en partes según el vano, y según la altura de la viga en tres vanos"></div>
  <div class="mini">A la izquierda, en cada vano, el caso más barato que cumple entre las secciones del estudio; infraestructura estimada. A la derecha, lleno: viable; vacío: no se respeta el gálibo. Vanos: divisiones de los 92 m; con 46 m nada cumple. Estudio paramétrico.</div>
</div>

<!--
[Apéndice · Gustavo]

**Diapositiva del Apéndice** · quién responde: Gustavo

El coste por metro cuadrado suma tres partes. La superestructura se encarece cuando el vano crece, porque la viga salva más luz. El montaje y la infraestructura se abaratan, porque hay menos pilas, encepados y pilotes. La suma tiene un mínimo, y el menor viable es el nuestro, 23 metros, con 1 658 reales por metro cuadrado. A la derecha, en cada uno de los tres vanos, una viga más alta cuesta más.
-->

---
olho: Apéndice · Para las preguntas
title: Qué hay en el Apéndice
apoio: true
quem: Gustavo
---

<div class="g" style="grid-template-columns: minmax(0,1.2fr) minmax(0,1fr); gap: 30px; align-content: center;">
  <div class="col">
    <div class="tit2">Lo que viene a continuación</div>
    <ol style="font-size:19px;">
      <li>Tabla completa de las 13 verificaciones</li>
      <li>Fatiga de las barras: los dos caminos de la Clase 8</li>
      <li>Por qué prefabricada, armada y en sección I</li>
      <li>Aparato de neopreno y fuerza horizontal</li>
      <li>Acero al límite, escalón a escalón</li>
      <li>¿Hay una alternativa más barata?</li>
      <li>¿Y si cambiara la altura? (mapa vano × altura)</li>
      <li>Etapas de la obra en el modelo 3D</li>
      <li>Escalonamiento y empalmes, paso a paso</li>
      <li>Informe y planos, con zoom</li>
    </ol>
  </div>
  <div class="col">
    <div class="tit2">Cómo usarlo</div>
    <p style="font-size:20px;">El Apéndice queda fuera de los 7 minutos y sirve para los 3 minutos de preguntas: quien presentó el tema va directo a la diapositiva.</p>
  </div>
</div>

<!--
[Apéndice · Gustavo]

**Diapositiva del Apéndice** · quién responde: Gustavo

Índice del Apéndice. Avance hasta aquí solo si la pregunta lo pide.
-->

---
olho: Apéndice · 5 · Resultados de las verificaciones
title: Verificaciones de la L1 · Tabla 19 de la memoria
apoio: true
quem: João Victor
---

<div class="g">
  <div>
    <table class="tab gr">
      <thead><tr><th>Verificación</th><th>Sección</th><th class="d">Solicitación</th><th class="d">Límite</th><th class="d">Razón</th><th style="width:110px;"></th></tr></thead>
      <tbody>
        <tr><td>Flexión en ELU</td><td>centro del vano</td><td class="d">81,3 cm²</td><td class="d">88,4 cm²</td><td class="d">0,92</td><td><div class="barra"><i style="width:92%"></i></div></td></tr>
        <tr><td>Cobertura del diagrama decalado</td><td>a 7,2 m del apoyo</td><td class="d">76,4 cm²</td><td class="d">78,5 cm²</td><td class="d">0,97</td><td><div class="barra"><i style="width:97%"></i></div></td></tr>
        <tr><td>Biela comprimida</td><td>P2</td><td class="d">1 401 kN</td><td class="d">2 718 kN</td><td class="d">0,52</td><td><div class="barra"><i style="width:52%"></i></div></td></tr>
        <tr class="gov"><td>Estribos (ELU y fatiga)</td><td>19,55 m</td><td class="d">12,4 cm²/m</td><td class="d">12,6 cm²/m</td><td class="d">0,99</td><td><div class="barra"><i style="width:99%"></i></div></td></tr>
        <tr class="gov"><td>Fatiga de los estribos</td><td>19,55 m</td><td class="d">84,2 MPa</td><td class="d">85 MPa</td><td class="d">0,99</td><td><div class="barra"><i style="width:99%"></i></div></td></tr>
        <tr><td>Fatiga de las barras longitudinales</td><td>18 m</td><td class="d">67,4 MPa</td><td class="d">175 MPa</td><td class="d">0,39</td><td><div class="barra"><i style="width:39%"></i></div></td></tr>
        <tr><td>Fatiga del hormigón</td><td>centro del vano</td><td class="d">4,14 MPa</td><td class="d">12,9 MPa</td><td class="d">0,32</td><td><div class="barra"><i style="width:32%"></i></div></td></tr>
        <tr><td>Abertura de fisuras</td><td>18 m</td><td class="d">0,146 mm</td><td class="d">0,3 mm</td><td class="d">0,49</td><td><div class="barra"><i style="width:49%"></i></div></td></tr>
        <tr><td>Abertura de fisuras en la piel</td><td>centro del vano</td><td class="d">0,057 mm</td><td class="d">0,3 mm</td><td class="d">0,19</td><td><div class="barra"><i style="width:19%"></i></div></td></tr>
        <tr><td>Unión ala-alma (biela)</td><td>P2</td><td class="d">1,87 MPa</td><td class="d">6,48 MPa</td><td class="d">0,29</td><td><div class="barra"><i style="width:29%"></i></div></td></tr>
        <tr><td>Anclaje en el apoyo</td><td>P2</td><td class="d">33,0 cm</td><td class="d">35,0 cm</td><td class="d">0,94</td><td><div class="barra"><i style="width:94%"></i></div></td></tr>
        <tr><td>Empalmes en la misma sección</td><td>4,6 a 5,9 m</td><td class="d">36%</td><td class="d">50%</td><td class="d">0,71</td><td><div class="barra"><i style="width:71%"></i></div></td></tr>
        <tr><td>Armadura transversal del ala</td><td>voladizo</td><td class="d">2,9 cm²/m</td><td class="d">3,35 cm²/m</td><td class="d">0,87</td><td><div class="barra"><i style="width:87%"></i></div></td></tr>
      </tbody>
    </table>
  </div>
</div>

<!--
[Apéndice · João Victor]

**Diapositiva del Apéndice** · quién responde: João Victor

Si piden una verificación que no está en la diapositiva 6, está aquí, con la sección y la razón entre la solicitación y el límite. Las dos filas en negrita son las más ajustadas: los estribos junto a P2, con razón 0,99.
-->

---
olho: Apéndice · 5 · Fatiga de las barras de flexión
title: Fatiga de las barras por los dos métodos de la Clase 8
apoio: true
quem: João Victor
---

<div class="g" style="grid-template-rows: auto auto; align-content: center; gap: 12px;">
  <div class="g" style="grid-template-columns: minmax(0,1fr) minmax(0,1fr); gap: 28px;">
    <div class="col">
      <div class="tit2">1 · Simplificado (Clase 8, diapositivas 20 a 22)</div>
      <p class="fx"><K f="\Delta\sigma_s = \dfrac{\Delta M}{z\,A_s} \qquad z \approx d - \dfrac{h_f}{2}" /></p>
      <p class="fx"><K f="\dfrac{925{,}8 \cdot 100}{198{,}7 \cdot 68{,}7} \cdot 10 = 67{,}8\ \text{MPa}" /></p>
      <div class="nums" style="grid-template-columns: 1fr 1fr;">
        <div class="n"><div class="v">67,8 <small>MPa</small></div><div class="r">en la sección de 18,00 m</div></div>
        <div class="n"><div class="v">61%</div><div class="r">de margen para 175 MPa</div></div>
      </div>
    </div>
    <div class="col">
      <div class="tit2">2 · Estado II (ejercicio de la clase y memoria)</div>
      <p class="fx"><K f="\Delta\sigma_s = \alpha_e\,\dfrac{\Delta M\,(d - x_2)}{I_2} \qquad \alpha_e = 10" /></p>
      <p class="fx"><K f="212{,}7 - 145{,}3 = 67{,}4\ \text{MPa} \qquad x_2 = 36{,}3\ \text{cm}" /></p>
      <div class="nums" style="grid-template-columns: 1fr 1fr;">
        <div class="n"><div class="v">67,4 <small>MPa</small></div><div class="r">en la sección de 18,00 m</div></div>
        <div class="n"><div class="v">61%</div><div class="r">de margen para 175 MPa</div></div>
      </div>
    </div>
  </div>
  <div class="mini">Mismos datos en los dos: <K f="\Delta M" /> de 925,8 kN·m, 14 Ø 25 ancladas (68,7 cm²) y canto útil de 211 cm. En las barras desviadas de los empalmes el límite es 95 MPa, y el margen es de 29%. En el centro del vano los dos dan 62,3 MPa.</div>
</div>

<!--
[Apéndice · João Victor]

**Diapositiva del Apéndice** · quién responde: João Victor

La Clase 8 muestra dos caminos para la tensión en las barras. El simplificado usa el brazo de palanca aproximado, el canto útil menos la mitad de la losa, y da 67,8 megapascales. El completo calcula la línea neutra y la inercia en el estado 2 y da 67,4. La diferencia es pequeña, y los dos cumplen con 61% de margen para el límite de 175. En las barras desviadas de los empalmes el límite es 95, y aún sobra un 29%.
-->

---
olho: Apéndice · 2 · Sección y sistema estructural
title: Por qué adoptamos vigas principales I prefabricadas
apoio: true
quem: Fabio
---

<div class="g" style="grid-template-columns: minmax(0,1fr) minmax(0,1fr); gap: 28px; align-content: center;">
  <div class="col">
    <div class="tit2">Lo que dicen las entregas</div>
    <ul>
      <li><b>Prefabricada:</b> el valle se inunda en la crecida; la viga se coloca con viga lanzadora, sin apuntalamiento ni grúa bajo el vano, y todas tienen la misma longitud.</li>
      <li><b>Hormigón armado:</b> es lo que pide el trabajo. Con 23 m de vano, L/h = 11,8, en el rango de 10 a 15 de la Clase 1.</li>
      <li><b>Sección I:</b> ahorra hormigón en una viga alta y aloja las barras en el talón; el ala de 100 cm recibe la prelosa.</li>
    </ul>
  </div>
  <div class="col">
    <div class="tit2">Otras soluciones, según la literatura</div>
    <ul>
      <li><b>Pretensada:</b> la tabla de esbeltez de la concepción da 15 a 20 para puente de carretera pretensado, es decir, viga más baja para el mismo vano.</li>
      <li>Para vigas principales pretensadas de 20 m, la memoria cita cuantías de armadura pasiva de 80 a 130 kg/m³; la L1 armada tiene 173,6 kg/m³, sin el margen de 15%.</li>
    </ul>
  </div>
</div>

<!--
[Apéndice · Fabio]

**Diapositiva del Apéndice** · quién responde: Fabio

La viga principal es prefabricada de hormigón armado, no pretensada. Prefabricada porque el valle se inunda y la viga se coloca con viga lanzadora, sin apuntalamiento. Armada porque es lo que pide el trabajo, y el vano de 23 metros cabe en el rango de esbeltez del hormigón armado. Sección I para ahorrar hormigón y alojar las barras en el talón. Según la literatura, la viga pretensada sería más baja y llevaría menos armadura pasiva.
-->

---
olho: Apéndice · Aparato de apoyo
title: Aparato de apoyo de 30 × 30 cm
apoio: true
quem: Fabio
---

<div class="g" style="grid-template-rows: 216px auto; align-content: center; gap: 10px;">
  <div class="g" style="grid-template-columns: 360px minmax(0,1fr); gap: 20px;">
    <div class="fig"><img src="/img/s-e4-apoio.png" alt="Extremo de la viga principal sobre el aparato de apoyo de P2"></div>
    <div class="col">
      <div class="aviso" style="margin-top:0;"><b>Acciones horizontales</b> por el método de las Clases 12 y 13.</div>
      <div class="mini"><b>Hipótesis adoptadas, como en clase:</b> 3,6 cm de elastómero en los 5 cm del aparato; módulo de 1 MPa; tensión admisible de 11 MPa; 15 °C de variación de temperatura. Límite de 0,5 aplicado a la distorsión total, del lado de la seguridad.</div>
    </div>
  </div>
  <table class="tab fm">
    <thead><tr><th>Magnitud</th><th>Fórmula</th><th class="d">Valor</th><th class="d">Límite</th><th class="d">Margen</th></tr></thead>
    <tbody>
      <tr><td>Reacción máxima</td><td><K f="N_{\text{máx}} = V_g + \varphi\,V_q" /></td><td class="d">984,8 kN</td><td class="d"></td><td class="d"></td></tr>
      <tr class="gov"><td>Compresión media</td><td><K f="\sigma = N_{\text{máx}}/(a\,b)" /></td><td class="d">10,9 MPa</td><td class="d">11 MPa</td><td class="d">0,5%</td></tr>
      <tr><td>Desplazamiento lento</td><td><K f="a_{H1} = (\alpha\,\Delta T + \varepsilon_{cs})\,x" /></td><td class="d">0,62 cm</td><td class="d"></td><td class="d"></td></tr>
      <tr><td>Frenado por aparato</td><td><K f="R_i = F\,k_i/\textstyle\sum k_i" /></td><td class="d">8,9 kN</td><td class="d"></td><td class="d"></td></tr>
      <tr><td>Temperatura y retracción por aparato</td><td><K f="R = k_n\,a_{H1}" /></td><td class="d">15,5 kN</td><td class="d"></td><td class="d"></td></tr>
      <tr><td>Distorsión total</td><td><K f="\tan\gamma = (a_{H1} + \delta_{fren})/h" /></td><td class="d">0,27</td><td class="d">0,5</td><td class="d">46%</td></tr>
    </tbody>
  </table>
</div>

<!--
[Apéndice · Fabio]

**Diapositiva del Apéndice** · quién responde: Fabio

Las acciones horizontales siguen el método de la Clase 13. El aparato de 30 por 30 recibe 985 kilonewtons de la viga más cargada, lo que da 10,9 megapascales, en el límite de los 11 del ejercicio de la clase. En horizontal, temperatura y retracción dan 15,5 kilonewtons por aparato en E1 y el frenado da 8,9, y la distorsión queda en 0,27 para un límite de 0,5. La compresión es la verificación más ajustada del aparato.
-->

---
olho: Apéndice · 8 · Acero al límite
title: Cuantía y coste con menos acero
apoio: true
quem: Gustavo
---

<div class="g" style="grid-template-rows: auto auto; align-content: center; gap: 10px;">
  <table class="tab deg">
    <thead><tr><th>Escalón, acumulado</th><th class="d">kg/m³</th><th class="d">Coste directo</th><th class="d">Con BDI</th><th class="d">Ahorro</th><th>Lo que cuesta a cambio</th></tr></thead>
    <tbody>
      <tr class="gov"><td>Punto de partida del estudio</td><td class="d">175,0</td><td class="d">R$ 45,4 mil</td><td class="d">R$ 59,1 mil</td><td class="d"></td><td></td></tr>
      <tr><td>Sin la 18.ª barra (R$ 220 menos)</td><td class="d">173,6</td><td class="d">R$ 45,2 mil</td><td class="d">R$ 58,8 mil</td><td class="d">0,5%</td><td>capa con barra en un solo lado</td></tr>
      <tr><td>y con 45 cm de anclaje</td><td class="d">172,5</td><td class="d">R$ 45,1 mil</td><td class="d">R$ 58,6 mil</td><td class="d">0,8%</td><td>aparato más lejos del extremo</td></tr>
      <tr><td>y estribos más ajustados</td><td class="d">172,0</td><td class="d">R$ 45,0 mil</td><td class="d">R$ 58,5 mil</td><td class="d">1,0%</td><td>más tramos de estribo</td></tr>
      <tr><td>y CIA de 1,0 en la viga</td><td class="d">166,3</td><td class="d">R$ 44,0 mil</td><td class="d">R$ 57,2 mil</td><td class="d">3,2%</td><td>rehacer el plan de empalmes</td></tr>
      <tr><td>Techo teórico</td><td class="d">146,0</td><td class="d">R$ 40,6 mil</td><td class="d">R$ 52,8 mil</td><td class="d">10,6%</td><td>sin diámetros ni separaciones comerciales</td></tr>
    </tbody>
  </table>
  <ul>
    <li>Coste directo por viga principal; BDI de 30% (DNIT, obras de arte especiales). Mínimos de norma y margen de 15% mantenidos en todos los escalones.</li>
    <li>El techo teórico usa la armadura igual a la necesaria en cada sección, sin barras ni separaciones comerciales.</li>
    <li>Valores del estudio paramétrico. El proyecto final tiene 189 kg/m³ y cuesta R$ 48 mil, o R$ 62 mil con BDI.</li>
  </ul>
</div>

<!--
[Apéndice · Gustavo]

**Diapositiva del Apéndice** · quién responde: Gustavo

Esta es la cuenta de la cascada, hecha en el estudio paramétrico. Sin la barra de la simetría el coste baja 0,5%; con 45 centímetros de anclaje, 0,8%; con estribos más ajustados, 1,0%. Con CIA de 1,0 en la viga llega a 3,2%, rehaciendo el plan de empalmes; en el proyecto, la junta de P2 mantiene el CIA. El techo teórico, de 10,6%, usa la armadura exactamente igual a la necesaria.
-->

---
olho: Apéndice · 8 · Análisis crítico
title: Coste de la superestructura y del puente entero
apoio: true
quem: Gustavo
---

<div class="g" style="grid-template-rows: auto auto; align-content: center; gap: 10px;">
  <table class="tab">
    <thead><tr><th>Alternativa del estudio</th><th class="d">Superestructura</th><th class="d">Puente entero</th><th>Lo que se pierde</th></tr></thead>
    <tbody>
      <tr><td>Mismo vano, viga de 1,50 m y talón mayor</td><td class="d">−R$ 47 mil (−3,2%)</td><td class="d">−R$ 39 mil (−1,7%)</td><td>pide estribo Ø 12,5 mm, fuera de la regla adoptada</td></tr>
      <tr><td>Cinco vanos de 18,4 m</td><td class="d">−R$ 117 mil (−8,1%)</td><td class="d">+R$ 10 mil a +R$ 175 mil</td><td>un eje de pilas más, y 2 dentro del agua</td></tr>
      <tr><td>Seis vanos de 15,3 m</td><td class="d">−R$ 200 mil (−13,8%)</td><td class="d">+R$ 50 mil a +R$ 364 mil</td><td>dos ejes de pilas más, y 1 dentro del agua</td></tr>
    </tbody>
  </table>
  <ul>
    <li>Diferencias en coste directo, para un tablero, respecto al proyecto adoptado, en el estudio paramétrico.</li>
    <li>En el puente entero, el rango va de la infraestructura solo con hormigón a la infraestructura con encofrado y acero, estimada por los volúmenes de la concepción.</li>
    <li>Cuatro vanos de 23 m es la única división con todas las pilas en seco. Por encima de 1,95 m de viga, no se respeta el gálibo de 3,0 m en la crecida.</li>
  </ul>
</div>

<!--
[Apéndice · Gustavo]

**Diapositiva del Apéndice** · quién responde: Gustavo

El estudio repite las verificaciones de la Entrega 4 para otros vanos, alturas y secciones. Solo la superestructura se abarata con vanos menores, pero el puente entero no, porque cada vano adicional trae un eje de pilas, y algunas caen dentro del agua. En el mismo vano, una viga de 1,5 metros con talón mayor ahorraría 1,7% en el puente, pero pide estribo de 12,5, fuera de la regla que adoptamos. La infraestructura se estima por los volúmenes de la concepción.
-->

---
olho: Apéndice · 8 · Estudio paramétrico
title: Cómo afecta la altura de la viga al coste
apoio: true
quem: Gustavo
---

<div class="g" style="grid-template-rows: 400px auto; align-content: center; gap: 6px;">
  <div class="fig grafico-entrada"><img src="/img/s-estudo-mapa.png" alt="Mapa del coste del puente por metro cuadrado, según el vano y la altura de la viga principal"></div>
  <div>R$ por m² de puente. <b>Blanco:</b> cumple. <b>Gris:</b> no se respeta el gálibo de 3,0 m. <b>Rayado:</b> no cumple. <b>Borde grueso:</b> lo adoptado, con vano de 23 m. Estudio paramétrico.</div>
</div>

<!--
[Apéndice · Gustavo]

**Diapositiva del Apéndice** · quién responde: Gustavo

Cada casilla del mapa es una combinación de vano y altura, con seis vigas principales y la sección de la entrega. En blanco, las que cumplen las verificaciones y respetan el gálibo de 3 metros en la crecida. En el vano de 23 metros solo la altura adoptada queda en blanco: por debajo las barras no caben o el estribo no basta, y por encima no se respeta el gálibo.
-->

---
olho: Apéndice · 3 · Método constructivo
title: Etapas de la obra en 3D
apoio: true
quem: Fabio
---

<div class="g">
  <div class="fig3d"><Ponte3D etapas /></div>
</div>

<!--
[Apéndice · Fabio]

**Diapositiva del Apéndice** · quién responde: Fabio

El modelo monta la obra en el orden de la memoria: cimentaciones, pilas y vigas cabezal, terraplén de E1, lanzamiento de las vigas principales tramo a tramo, diafragmas, prelosas y capa de hormigón in situ, terraplén de E2 y capa asfáltica. En el PDF aparece solo la obra terminada. Las vigas se lanzan con la viga lanzadora desde E1.
-->

---
olho: Apéndice · 6 · Planos de detalle
title: Escalonamiento y empalmes
apoio: true
quem: João Victor
---

<div class="g" style="grid-template-columns: 430px minmax(0,1fr); gap: 18px;">
  <div class="fig"><img src="/img/s-e4-escalonamento.png" alt="Diagrama decalado de la media viga determinante con las barras de 25 mm"></div>
  <ol class="didatico">
    <li><b>Necesaria</b> (discontinua): la armadura que pide el momento en cada sección. <b>Decalada</b> (roja): la misma curva desplazada hacia el apoyo en <i>a</i>ℓ = 1,53 m junto a P2 y 1,62 m junto a P1; vale la envolvente de las dos mitades. <b>Disponible</b> (negra): los escalones de las barras que existen.</li>
    <li>Cada <b>franja de abajo</b> es un grupo de Ø 25, medido desde el eje del apoyo: 10 corridas de extremo a extremo y pares de 19,9, 17,9, 13,4 y 8,6 m, que empiezan en 1,55, 2,55, 4,80 y 7,20 m.</li>
    <li><b>Por qué ahí:</b> el extremo de cada par queda ℓb = 69 cm más allá del punto B, donde las barras restantes bastan, redondeado a 5 cm hacia el lado del apoyo.</li>
    <li><b>La verificación:</b> el escalón de la disponible queda siempre por encima de la decalada; el menor margen es de 2,2 cm², en 7,2 m.</li>
    <li><b>Empalmes por solapo:</b> ℓ0t = 125 cm, alternados entre barras vecinas, hasta 36% de las barras por sección (límite 50%).</li>
  </ol>
</div>

<!--
[Apéndice · João Victor]

**Diapositiva del Apéndice** · quién responde: João Victor

Para quien responda sobre este diagrama: la línea roja es la armadura necesaria desplazada 1,53 metros hacia el apoyo, y la negra, la que existe. Cada par de barras termina 69 centímetros más allá del punto en que las restantes bastan, y la negra nunca cruza la roja: el menor margen es de 2,2 centímetros cuadrados, en 7,2 metros. Los empalmes tienen 125 centímetros, con hasta 36% de las barras por sección.
-->

---
olho: Apéndice · Documentos
title: Informe y planos
apoio: true
quem: João Victor
---

<VisorPdf :docs="[{ nome: 'Folha de detalhamento (A1)', arquivo: 'Entrega4-Folha-Detalhamento.pdf' }, { nome: 'Folha de forma (A2)', arquivo: 'Entrega4-Folha-Forma.pdf' }, { nome: 'Relatório (pacote)', arquivo: 'entrega4-rev3-pacote.pdf' }]" />

<!--
[Apéndice · João Victor]

**Diapositiva del Apéndice** · quién responde: João Victor

Los dos planos y el informe, para mostrar detalles en las preguntas: rueda del ratón o pellizco para el zoom, arrastrar para mover, flechas de la barra para cambiar de página.
-->
