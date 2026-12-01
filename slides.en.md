---
theme: none
title: Concrete Bridges · Profile 4 / Section E0
titleTemplate: "%s"
info: "Final presentation of the SET 412 Concrete Bridges design project (EESC-USP, 2026/2). Group: Fabio, Gustavo and João Victor."
author: Fabio Camargo Rodrigues, Gustavo Paixão Menezes and João Victor dos Santos Mendonça
favicon: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%231f2a37'/%3E%3Cpath d='M8 26h48M14 26v22M32 26v22M50 26v22' fill='none' stroke='%23faf9f6' stroke-width='5' stroke-linecap='round'/%3E%3C/svg%3E"
lang: en
seoMeta:
  ogTitle: Concrete Bridges · Profile 4 / Section E0
  ogDescription: "Final presentation of SET 412 (EESC-USP, 2026/2): a 92 m bridge in 4 spans of 23 m, precast reinforced concrete girders."
  ogImage: https://gustavopmenezes.github.io/pontes-set412-apresentacao/og.jpg
  ogUrl: https://gustavopmenezes.github.io/pontes-set412-apresentacao/en/
  twitterCard: summary_large_image
  twitterImage: https://gustavopmenezes.github.io/pontes-set412-apresentacao/og.jpg
htmlAttrs:
  lang: en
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
olho: SET 412 Concrete Bridges · EESC-USP · 2026/2 · Profile 4, Section E0
titulo: Highway bridge on precast reinforced concrete girders
quem: Fabio
tempo: 12
---

<div class="capa-linha">
  <div class="capa-nums"><b>92 m</b> in 4 spans of 23 m · 6 I-girders per deck · reinforced concrete</div>
  <div class="capa-nomes">Fabio Camargo Rodrigues · Gustavo Paixão Menezes · João Victor dos Santos Mendonça</div>
</div>

<!--
[Fabio · 0:12 · cumulative 0:12]

**Speaker: Fabio** · time 0:12 · cumulative 0:12

Good afternoon. We are Fabio, Gustavo and João Victor. Our project is a 92-meter reinforced concrete bridge over Profile 4.

**Cue:** Fabio continues. When you say "over Profile 4", advance to the opening.
-->

---
olho: 1 · Problem data
title: From the highway to the bridge
titulos: ["Section E0", "Section E0", "Profile 4"]
quem: Fabio
tempo: 46
clicks: 6
mostrar: "cross section, decks, profile, flood, abutments and spans; on the last click, the camera turns and the traffic comes in"
---

<div class="g" style="grid-template-rows: minmax(0,1fr); align-items: center;">
  <div style="width:920px; height:400px;"><Abertura /></div>
</div>

<!--
[Fabio · 0:46 · cumulative 0:58]

**Speaker: Fabio** · time 0:46 · cumulative 0:58

We were given section E0: three lanes and two shoulders, 15.15 meters per deck. [click] There are two twin decks, one per direction: 30.40 meters. [click] With Profile 4, we saw where the highway crosses the valley. [click] In the flood, the water rises from 4.65 to 8.87 and covers 82 meters. [click] The abutments sit at stations 0 and 92, on dry ground. [click] Four equal spans of 23 meters: a single girder length and the piers on dry ground. [click] The camera turns and the traffic comes in, in both directions.

**Cue:** Fabio continues. There are six clicks, one per step. On the last step, let the camera finish turning and show the cars before moving to the exploded view.
-->

---
olho: 2 · Concept
title: Spanning the gap
quem: Fabio
tempo: 8
mostrar: "in passing: the side view and the cross section, with the four numbers of the concept"
---

<div class="g s3" style="grid-template-columns: 540px minmax(0,1fr); grid-template-rows: minmax(0,1fr) minmax(0,1fr); gap: 6px 18px;">
  <div class="fig"><img src="/img/s3-longitudinal.png" alt="Side view of the bridge over Profile 4, with the spans and the joints"></div>
  <div class="nums" style="grid-row: 1 / span 2; grid-column: 2; grid-template-columns: 1fr; align-content: space-between; gap: 7px;">
    <div class="n"><div class="v">4 × 23 = 92 m</div><div class="r">piers on dry ground, a single girder; girders, because a solid slab only reaches 20 m (Leonhardt, p. 72)</div></div>
    <div class="n"><div class="v">1.95 m deep</div><div class="r">L/h = 11.8: range of 10 to 15 (Lecture 1; course notes, Table 4.2)</div></div>
    <div class="n"><div class="v">6 at 2.83 m</div><div class="r">20 cm web; Leonhardt: 2 to 3.5 m and web of 16 to 20 cm (apud El Debs and Takeya, p. 79)</div></div>
    <div class="n"><div class="v">3 cross girders</div><div class="r">per span: at the supports and at midspan</div></div>
    <div class="n"><div class="v">joints at E1, P2, E2</div><div class="r">continuous slab over P1 and P3; simply supported girders</div></div>
  </div>
  <div class="fig"><img src="/img/s3-secao.png" alt="Cross section of one deck at midspan"></div>
</div>

<!--
[Fabio · 0:08 · cumulative 1:06]

**Speaker: Fabio** · time 0:08 · cumulative 1:06

Transition slide. In short: four spans of 23 meters, girders 1.95 meters deep, six per deck.

**Cue:** Fabio continues. Transition slide: show it and move on. When you say "six per deck", advance to the members.
-->

---
olho: 2 · Cross section and structural system
title: The members of one span
quem: Fabio
tempo: 28
clicks: 1
anim: 12
mostrar: "the member cards and the TB-450 passing; on the click, the members separating, with the superstructure and substructure braces"
---

<div class="g s3" style="grid-template-columns: 350px 34px minmax(0,1fr); gap: 8px;">
  <div class="cartoes-pecas">
    <div class="grupo">
      <div class="cp"><div class="v">25 cm</div><div class="r">slab: precast panel 6 + cast-in-place topping 19</div></div>
      <div class="cp"><div class="v">6 × I</div><div class="r">L1 to L6 at 2.83 m; h 1.95 m</div></div>
      <div class="cp"><div class="v">3 × 40 × 170</div><div class="r">cross girders per span (cm)</div></div>
      <div class="cp"><div class="v">4 cm</div><div class="r">joints at E1, P2 and E2</div></div>
    </div>
    <div class="grupo">
      <div class="cp"><div class="v">30 × 30 cm</div><div class="r">elastomeric bearings</div></div>
      <div class="cp"><div class="v">100 × 160</div><div class="r">pier caps (cm)</div></div>
      <div class="cp"><div class="v">Ø 100 / Ø 80</div><div class="r">columns and piles (cm)</div></div>
      <div class="cp tb"><div class="v">TB-450</div><div class="r">6 wheels of 75 kN on 6.0 × 3.0 m, + 5 kN/m²</div></div>
    </div>
  </div>
  <div class="chaves" v-click="1">
    <div class="chave" style="flex: 0 0 41%;"><span>superstructure</span></div>
    <div class="chave" style="flex: 0 0 52%;"><span>bearings and substructure</span></div>
  </div>
  <div style="width:100%; height:100%; min-height:0;"><Ponte3D explodida /></div>
</div>

<!--
[Fabio · 0:28 · cumulative 1:34]

**Speaker: Fabio** · time 0:28 · cumulative 1:34

In one span, the 25-centimeter slab sits on six I-girders spaced at 2.83 meters, 1.95 deep. The TB-450 runs on top. [click] Above the bearings, the superstructure; below, pier caps, columns, pile caps and piles. The slab is continuous over P1 and P3, with joints only at the abutments and at P2.

**Cue:** Fabio continues. There is one click, which separates the members. When you say "at the abutments and at P2", advance to the construction method.
-->

---
olho: 3 · Construction stages
title: Construction method
quem: Fabio
tempo: 32
anim: 33
mostrar: "the looping assembly; the cards follow the stage; precast in warm tones, cast-in-place in cool tones"
---

<MetodoConstrutivo />

<!--
[Fabio · 0:32 · cumulative 2:06]

**Speaker: Fabio** · time 0:32 · cumulative 2:06

In warm tones, the precast: the girders, 437 kilonewtons each, arrive finished and the 48-meter launching truss places them span by span. In cool tones, the cast-in-place, which grows in the formwork. The girders rest on 30 by 30 by 5 centimeter neoprene bearings, on plinths. We estimate 22 weeks, ending with the load test. João Victor shows the loads.

**Cue:** hand over to João Victor. On hearing "shows the loads", João Victor advances the slide and starts.
-->

---
olho: 4 · Design vehicle and envelopes
title: Loads and internal forces on L1
quem: João Victor
tempo: 40
clicks: 2
anim: 3
mostrar: "the dead load calculations; on the 1st click, the TB-450 on the roadway (plan and side view) and the design load train; on the 2nd, the envelopes being drawn"
---

<div class="s5">
  <div v-click-hide="1" class="s5-a col" style="justify-content: space-evenly; align-items: center;">
    <div class="tit2">Dead load per girder (the deck divided by the 6 girders)</div>
    <table class="tab cargas grande">
      <tbody>
        <tr><td>girder</td><td><K f="0{,}762 \times 25" /></td><td class="d">19.1 kN/m</td></tr>
        <tr><td>25 cm slab</td><td><K f="0{,}25 \times 15{,}15 \times 25 \div 6" /></td><td class="d">15.8 kN/m</td></tr>
        <tr><td>barriers, asphalt surfacing and resurfacing</td><td><K f="(10{,}72 + 10{,}33 + 28{,}70) \div 6" /></td><td class="d">8.3 kN/m</td></tr>
        <tr class="gov"><td>g, distributed load</td><td><K f="258{,}74 \div 6" /></td><td class="d">43.1 kN/m</td></tr>
        <tr><td>midspan cross girder, concentrated</td><td><K f="2{,}63 \times 1{,}70 \times 0{,}40 \times 25 \div 2" /></td><td class="d">22.4 kN</td></tr>
      </tbody>
    </table>
  </div>
  <div v-click="[1, 2]" class="s5-b g" style="grid-template-columns: 509px 380px; justify-content: space-between;">
    <div class="col" style="justify-content: center;"><img src="/img/s-tb450-planta.png" style="width: 509px;" alt="Plan of the deck with the 3 lanes, the shoulders and the TB-450 against the barrier on the L1 side, with the vehicle dimensions"></div>
    <div class="col" style="justify-content: space-between;">
      <img src="/img/s-tb450-vista.png" style="width: 380px;" alt="Side view of the TB-450 with the 3 axles at 1.5 m and the uniform lane load">
      <img src="/img/s-e2-trem-tipo.png" style="width: 380px;" alt="Full and simplified design load train of girder L1">
      <div class="mini">1st wheel at 0.50 m from the barrier: <K f="Q = 75\,(0{,}504 + 0{,}403)\,\varphi = 68{,}0\,\varphi" /> kN per axle</div>
    </div>
  </div>
  <div v-click="2" class="s5-env">
    <div class="g" style="grid-template-columns: 450px 450px; justify-content: space-between; align-items: center;">
      <div class="env"><img src="/img/s-e3-envM-base.png" alt="Bending moment envelope of L1"><img class="linhas" src="/img/s-e3-envM-linhas.png" alt=""></div>
      <div class="env"><img src="/img/s-e3-envV-base.png" alt="Shear force envelope of L1"><img class="linhas" src="/img/s-e3-envV-linhas.png" alt=""></div>
    </div>
    <div class="nums" style="grid-template-columns: repeat(4, 1fr);">
      <div class="n"><div class="v">1.23</div><div class="r">impact <K f="\varphi" /> in the span</div></div>
      <div class="n"><div class="v">1.53</div><div class="r">with CIA, next to P2</div></div>
      <div class="n"><div class="v">7,282 <small>kN·m</small></div><div class="r">design value, in the span</div></div>
      <div class="n"><div class="v">1,401 <small>kN</small></div><div class="r">design value, at P2</div></div>
    </div>
    <p class="mini">Gray band: in the 5 m next to the P2 joint the CIA of 1.25 applies; at x = 18 m <K f="\varphi" /> goes from 1.23 to 1.53 and <K f="M_d" /> jumps from 4,917 to 5,473 kN·m. Charts: characteristic envelopes, <K f="g + \varphi\,q" />.</p>
  </div>
</div>

<!--
[João Victor · 0:40 · cumulative 2:46]

**Speaker: João Victor** · time 0:40 · cumulative 2:46

The dead load on one girder adds up to 43.1 kilonewtons per meter, plus 22.4 from the cross girder. [click] The TB-450 against the barrier is what loads L1 the most: 68 φ per axle. [click] The jump at 18 meters is the CIA, from 1.23 to 1.53. In the span, the design moment is 7,282 kilonewton-meters; at P2, the shear force is 1,401.

**Cue:** João Victor continues. There are two clicks. When you say "1,401", advance to the table of checks.
-->

---
olho: 5 · Results of the checks
title: Stirrup fatigue has the smallest margin
quem: João Victor
tempo: 30
mostrar: "the formula column and the margin column; the two bar fatigue rows; last, the bold stirrup row"
---

<div class="g" style="grid-template-rows: auto auto; align-content: center; gap: 10px;">
  <table class="tab fm">
    <thead><tr><th>Check of girder L1</th><th>Formula used</th><th class="d">Value</th><th class="d">Limit</th><th class="d">Margin</th><th style="width:64px;">Use</th></tr></thead>
    <tbody>
      <tr><td>Flexure at ULS</td><td><K f="A_s = M_d/(f_{yd}\,z)" /></td><td class="d">81.3 cm²</td><td class="d">88.4 cm²</td><td class="d">8%</td><td><div class="barra"><i style="width:92%"></i></div></td></tr>
      <tr><td>Compression strut</td><td><K f="V_{Rd2} = 0{,}27\,\alpha_{v2}\,f_{cd}\,b_w\,d" /></td><td class="d">1,401 kN</td><td class="d">2,718 kN</td><td class="d">48%</td><td><div class="barra"><i style="width:52%"></i></div></td></tr>
      <tr><td>Stirrups at ULS, at P2</td><td><K f="A_{sw}/s = (V_d - V_{c0})/(0{,}9\,d\,f_{ywd})" /></td><td class="d">11.7 cm²/m</td><td class="d">15.7 cm²/m</td><td class="d">26%</td><td><div class="barra"><i style="width:74%"></i></div></td></tr>
      <tr><td>Bar fatigue, Lecture 8</td><td><K f="\Delta\sigma_s = \Delta M/(z\,A_s)" /> and Stage II</td><td class="d">67.8 and 67.4 MPa</td><td class="d">175 MPa</td><td class="d">61%</td><td><div class="barra"><i style="width:39%"></i></div></td></tr>
      <tr><td>Concrete fatigue</td><td><K f="\eta_c\,\gamma_f\,\sigma_{c2} \le 0{,}45\,f_{cd}" /></td><td class="d">4.14 MPa</td><td class="d">12.9 MPa</td><td class="d">68%</td><td><div class="barra"><i style="width:32%"></i></div></td></tr>
      <tr class="gov"><td>Stirrup fatigue, at 19.55 m</td><td><K f="\Delta\sigma_{sw} = \Delta V/(0{,}9\,d\,A_{sw}/s)" /></td><td class="d">84.2 MPa</td><td class="d">85 MPa</td><td class="d">1%</td><td><div class="barra"><i style="width:99%"></i></div></td></tr>
      <tr><td>Crack width</td><td><K f="w_k = \min(w_1;\,w_2)" /></td><td class="d">0.146 mm</td><td class="d">0.3 mm</td><td class="d">51%</td><td><div class="barra"><i style="width:49%"></i></div></td></tr>
      <tr><td>Anchorage at the support</td><td><K f="\ell_{b,nec} = \alpha\,\ell_b\,A_{s,calc}/A_{s,ef}" /></td><td class="d">33.0 cm</td><td class="d">35.0 cm</td><td class="d">6%</td><td><div class="barra"><i style="width:94%"></i></div></td></tr>
    </tbody>
  </table>
  <div class="evita">
    <div class="evita-tit">What the tightest criteria prevent</div>
    <ul>
      <li><b>Stirrup fatigue, 84 of 85 MPa:</b> inclined cracks next to P2 growing with every truck until the stirrup breaks at the bend (NBR 6118, item 23.5).</li>
      <li><b>Anchorage, 33 of 35 cm:</b> bars slipping at the girder end, over the bearing (NBR 6118, item 9.4).</li>
      <li><b>Flexure, 18 Ø 25 (the calculation asks for 17):</b> open flexural cracks and larger deflection at midspan.</li>
    </ul>
  </div>
</div>

<!--
[João Victor · 0:30 · cumulative 3:16]

**Speaker: João Victor** · time 0:30 · cumulative 3:16

All checks pass. In flexure, the calculation asks for 17 bars of 25 and we adopted 18. Bar fatigue gives 67 megapascals by both methods of Lecture 8, with a 61% margin. The tightest point is the stirrup next to P2, at 19.55 meters: 84 megapascals against a limit of 85.

**Cue:** João Victor continues. When you say "a limit of 85", advance to the horizontal forces.
-->

---
olho: 5 · Results of the checks
title: Horizontal forces on the supports
quem: João Victor
tempo: 12
mostrar: "in passing: the stiffness and share of each support, the elastic center and the two neoprene checks"
---

<div class="g s-horiz-g" style="grid-template-rows: 280px auto auto auto; align-content: space-between; gap: 2px;">
  <div class="fig"><img src="/img/s-horiz.en.png" alt="Continuous segment E1-P1-P2 with the 165 kN braking force, the elastic center at 20.7 m from E1 and the force on each support: E1 146 kN, P1 90 kN, P2 115 kN"></div>
  <table class="tab fm">
    <thead><tr><th>Support of segment E1-P2</th><th class="d">Stiffness <K f="k" /></th><th class="d">Share</th><th class="d">Braking</th><th class="d">Temperature</th><th class="d">Total</th><th class="d">Neoprene</th></tr></thead>
    <tbody>
      <tr><td>E1: 6 bearings</td><td class="d">15,000 kN/m</td><td class="d">32%</td><td class="d">53 kN</td><td class="d">93 kN</td><td class="d">146 kN</td><td class="d"><K f="\gamma" /> = 0.27 of 0.5</td></tr>
      <tr><td>P1: 12 bearings + 3 columns</td><td class="d">21,200 kN/m</td><td class="d">46%</td><td class="d">75 kN</td><td class="d">15 kN</td><td class="d">90 kN</td><td class="d"></td></tr>
      <tr><td>P2: 6 bearings + 3 columns</td><td class="d">10,300 kN/m</td><td class="d">22%</td><td class="d">37 kN</td><td class="d">78 kN</td><td class="d">115 kN</td><td class="d">σ = 10.9 of 11 MPa</td></tr>
    </tbody>
  </table>
  <div class="xce"><K f="x_{CE} = \sum k_i\,x_i \,/\, \sum k_i = (15{,}000 \cdot 0 + 21{,}200 \cdot 23 + 10{,}300 \cdot 46) \,/\, 46{,}500 = 20.7\ \text{m}" /></div>
  <p class="mini">Stiffness (Activity 3): bearing <K f="G\,A/h" /> in series with the columns <K f="3EI/L^3" />; temperature and shrinkage act from the elastic centre and balance each other (93 = 15 + 78).</p>
</div>

<!--
[João Victor · 0:12 · cumulative 3:28]

**Speaker: João Victor** · time 0:12 · cumulative 3:28

Horizontally, the 165-kilonewton braking force is split by the stiffness of the supports; the neoprene reaches a shear strain of 0.27, against 0.5.

**Cue:** João Victor continues. Transition slide. When you say "against 0.5", advance to the girder geometry.
-->

---
olho: 6 · Detailing drawings (1 of 3)
title: The girder geometry
anim: 3
quem: João Victor
tempo: 30
clicks: 4
mostrar: "section A-A and the elevation; below, the face and the perspective together: the reinforcement placed; on each click, formwork, casting, stripping and the whole girder"
---

<div class="g" style="grid-template-columns: 300px minmax(0,1fr); gap: 20px;">
  <div class="fig"><img src="/img/s-e4-forma-corte.png" alt="Section A-A of the girder, dimensioned in centimeters"></div>
  <div class="col">
    <div class="fig" style="flex: 0 0 154px;"><img src="/img/s-e4-forma-elev.png" alt="Girder elevation, with bearings, cross girders and slab in dashed lines"></div>
    <div style="flex: 1 1 0; min-height: 215px;"><VigaArmada forma /></div>
    <p class="leg">girder <b>23 m</b> × <b>195 cm</b>; top flange 100 × 16, web 20, bottom bulb 60 × 25, haunches 30 and 21, neoprene 30 × 30 at 23 from the end (cm). <b>Single steel formwork</b>, reused for the 48 girders; in the cost, 20 uses (SICRO) and 119 m² per girder.</p>
  </div>
</div>

<!--
[João Victor · 0:30 · cumulative 3:58]

**Speaker: João Victor** · time 0:30 · cumulative 3:58

The girder geometry: top flange 100 by 16, web 20 and bottom bulb 60 by 25. First the reinforcement: 25 bars in the bulb, stirrups, skin and flange. [click] The formwork is steel, a single one for the 48 girders: 119 square meters per girder. [click] Casting, [click] stripping, [click] and the girder, 23 meters long and 195 centimeters deep.

**Cue:** João Victor continues. There are four clicks, one per stage. When you say "195 centimeters deep", advance to the stirrups.
-->

---
olho: 6 · Detailing drawings (2 of 3)
title: "Detailing: stirrups"
quem: João Victor
tempo: 9
mostrar: "in passing: N7, N8 and N11 drawn separately, with the segments and the angles; the detail of the N8 end"
---

<div class="g" style="grid-template-rows: 330px auto; align-content: space-evenly; gap: 10px;">
  <div class="fig"><img src="/img/s-e4-estribos-soltos.png" alt="Stirrups N7, N8 and N11 drawn separately, with segments dimensioned in centimeters and the hook angles"></div>
  <p class="leg">Dimensions along the bar axes, in cm. In N8, 146° is the internal angle of the bend, between the inclined leg and the end: the bar turns 34°. In the Lecture 12 reference it is 136°, because the angle follows the slope of the haunch. Ends of 10 cm, mandrel of 3 Ø.</p>
</div>

<!--
[João Victor · 0:09 · cumulative 4:07]

**Speaker: João Victor** · time 0:09 · cumulative 4:07

The stirrups: N7 in a J shape, N8 along the haunch, with the 146-degree bend, and N11 in the flange.

**Cue:** João Victor continues. Transition slide. When you say "N11 in the flange", advance to the sections.
-->

---
olho: 6 · Detailing drawings (3 of 3)
title: "Detailing: reinforcement"
quem: João Victor
tempo: 27
mostrar: "in the sections, the bars from the support to midspan; in the detail, N7 in a J shape and N8 along the haunch"
---

<div class="g" style="grid-template-columns: 470px minmax(0,1fr); gap: 16px;">
  <div class="fig">
    <img src="/img/s-e4-secoes.png" alt="Sections A-A, B-B and C-C of the girder, with the corrected stirrups">
    <p class="leg">18 Ø 25 at midspan · 16 at B-B · 10 at the support</p>
  </div>
  <div class="fig">
    <img src="/img/s-e4-estribo.png" alt="Corrected stirrups: N7 in a J shape, two bars per position, and N8 following the haunch">
    <p class="leg">N7: 269 cm, 17.5 cm end in the slab · N8: 233 cm, 146° hooks</p>
  </div>
</div>

<!--
[João Victor · 0:27 · cumulative 4:34]

**Speaker: João Victor** · time 0:27 · cumulative 4:34

In the corrected reinforcement, the web stirrup is open: two J-shaped bars, with ends going 17.5 centimeters into the slab. The bulb stirrup follows the haunch, with 146-degree hooks. In the sections, there are 18 bars of 25 at midspan, 16 at B-B and 10 at the support. Gustavo shows the ratios and the cost.

**Cue:** hand over to Gustavo. On hearing "the ratios and the cost", Gustavo advances the slide and starts.
-->

---
olho: 7 · Steel consumption ratios and average thickness
title: How much steel and concrete we used
quem: Gustavo
tempo: 26
mostrar: "the three large numbers; below, the scale with L1 among the other projects"
---

<div class="g s9" style="grid-template-rows: auto minmax(0,1fr) auto; gap: 12px;">
  <div class="nums" style="grid-template-columns: repeat(3, 1fr); gap: 8px 22px;">
    <div class="n g3"><div class="v">189 <small>kg/m³</small></div><div class="r">3,313 kg ÷ 17.5 m³ of girder, with 15% margin</div></div>
    <div class="n g3"><div class="v">63.4 <small>cm</small></div><div class="r">average thickness: concrete of one span ÷ deck area, an equivalent solid slab</div></div>
    <div class="n g3"><div class="v">57 <small>kg/m²</small></div><div class="r">steel of the 6 girders ÷ deck area</div></div>
  </div>
  <div class="g" style="grid-template-columns: minmax(0,1.3fr) minmax(0,1fr); gap: 26px; align-content: center;">
    <div>
      <div class="tit2">Steel in one girder: 2,881 kg without margin</div>
      <div class="comp">
        <div>Ø 25 flexural bars</div><div class="barra"><i style="width:100%"></i></div><div class="q">1,343 kg · 47%</div>
        <div>Ø 10 stirrups, N7 and N8</div><div class="barra"><i style="width:59.1%"></i></div><div class="q">794 kg · 28%</div>
        <div>Detailing pieces</div><div class="barra"><i style="width:23.5%"></i></div><div class="q">316 kg · 11%</div>
        <div>Ø 10 skin reinforcement</div><div class="barra"><i style="width:21.0%"></i></div><div class="q">283 kg · 10%</div>
        <div>Top reinforcement 4 Ø 16</div><div class="barra"><i style="width:10.8%"></i></div><div class="q">145 kg · 5%</div>
      </div>
    </div>
    <div>
      <div class="tit2">Concrete in one span: 221 m³</div>
      <div class="comp">
        <div>6 girders</div><div class="barra"><i style="width:100%"></i></div><div class="q">105 m³</div>
        <div>25 cm slab</div><div class="barra"><i style="width:83%"></i></div><div class="q">87.1 m³</div>
        <div>3 cross girders</div><div class="barra"><i style="width:27.5%"></i></div><div class="q">28.9 m³</div>
      </div>
    </div>
  </div>
  <div class="regua">
    <div class="regua-tit">Is it a lot or a little? Girder steel ratio (kg/m³)</div>
    <div class="regua-trilho">
      <div class="faixa" style="left:7.4%; width:18.5%;"></div>
      <div class="marca" style="left:25.6%;"></div><div class="rot ano n0 dir" style="right:74.8%;">2020</div>
      <div class="marca" style="left:28.1%;"></div><div class="rot ano n0 dir" style="left:28.5%;">2019</div>
      <div class="marca" style="left:65.9%;"></div><div class="rot ano n0" style="left:65.9%;">2018</div>
      <div class="marca" style="left:94.4%;"></div><div class="rot ano n0 dir" style="right:5.6%;">Viaduct 1: 315</div>
      <div class="marca nossa" style="left:42.2%;"></div><div class="rot topo nossa dir" style="right:58.4%;">L1: 174, same basis</div>
      <div class="marca nossa" style="left:47.8%;"></div><div class="rot topo nossa" style="left:48.4%;">L1: 189, with 15% margin</div>
      <div class="tick" style="left:14.8%;">100</div>
      <div class="tick" style="left:33.3%;">150</div>
      <div class="tick" style="left:51.9%;">200</div>
      <div class="tick" style="left:70.4%;">250</div>
      <div class="tick" style="left:88.9%;">300</div>
    </div>
    <p class="mini">Years: previous teams; they and the course's Viaduct 1 are without margin and with lap splices, like L1's 174; the 189 is the ratio required by the brief, with 15% margin. Gray band: 20 m prestressed girders, 80 to 130 of passive reinforcement (Coelho, 2023).</p>
  </div>
</div>

<!--
[Gustavo · 0:26 · cumulative 5:00]

**Speaker: Gustavo** · time 0:26 · cumulative 5:00

One girder takes 3,313 kilograms of steel with the 15% margin: 189 kilograms per cubic meter. The average thickness is 63.4 centimeters, and there are 57 kilograms per square meter. On the same basis as the other projects, without margin, L1 is at 174, below the 315 of Viaduct 1.

**Cue:** Gustavo continues. When you say "315 of Viaduct 1", advance to the cost.
-->

---
olho: 7 · Consumption ratios and cost (estimate)
title: What one girder costs
anim: 12
quem: Gustavo
tempo: 26
mostrar: "the total row; then the girder and the numbers on the right"
---

<div class="g s11" style="grid-template-columns: minmax(0,1fr) 300px; gap: 20px;">
  <div>
    <table class="tab custo">
      <thead><tr><th>Item, per girder</th><th class="d">Quantity</th><th class="d">Unit price</th><th class="d">Total</th></tr></thead>
      <tbody>
        <tr><td>CA-50 rebar Ø 25</td><td class="d">1,545 kg</td><td class="d">R$ 8.71</td><td class="d">R$ 13.5 thousand</td></tr>
        <tr><td>CA-50 rebar Ø 16</td><td class="d">166 kg</td><td class="d">R$ 7.92</td><td class="d">R$ 1.3 thousand</td></tr>
        <tr><td>CA-50 rebar Ø 10</td><td class="d">1,435 kg</td><td class="d">R$ 10.1</td><td class="d">R$ 14.5 thousand</td></tr>
        <tr><td>CA-50 rebar Ø 8</td><td class="d">168 kg</td><td class="d">R$ 11.6</td><td class="d">R$ 2.0 thousand</td></tr>
        <tr><td>C40 concrete, placed</td><td class="d">17.5 m³</td><td class="d">R$ 665</td><td class="d">R$ 11.6 thousand</td></tr>
        <tr><td>Steel formwork</td><td class="d">119 m²</td><td class="d">R$ 43.2</td><td class="d">R$ 5.1 thousand</td></tr>
        <tr class="gov"><td>Direct cost of one girder</td><td class="d"></td><td class="d"></td><td class="d">R$ 48.0 thousand</td></tr>
      </tbody>
    </table>
    <div class="aviso"><b>Estimated direct cost of the finished girder at the site.</b> Steel: 65% of the cost. São Paulo prices, without payroll tax relief: SINAPI of 10/2026 and, for the formwork, SICRO of 07/2026. Materials: 84%. Labor: 16%. <b>BDI:</b> from 21% (TCU, Ruling 2622/2013, average) to 30% (DNIT, special structures), or from R$ 58 thousand to R$ 62 thousand per girder.</div>
  </div>
  <div class="col">
    <div class="fig3d" style="flex: 1 1 0;"><VigaArmada /></div>
    <div class="nums" style="grid-template-columns: 1fr; gap: 6px;">
      <div class="n"><div class="v">R$ 826 <small>per m²</small></div><div class="r">of deck; R$ 1,074 with 30% BDI</div></div>
      <div class="n" v-click><div class="v">R$ 62 thousand</div><div class="r">with 30% BDI (DNIT)</div></div>
    </div>
  </div>
</div>

<!--
[Gustavo · 0:26 · cumulative 5:26]

**Speaker: Gustavo** · time 0:26 · cumulative 5:26

Based on the October SINAPI (Brazilian construction cost database), one girder costs about 48 thousand reais in direct cost, and 65% of that is steel. That is 826 reais per square meter. [click] With the DNIT BDI (overhead and profit markup) of 30%, it reaches 62 thousand; with the TCU one, 58 thousand.

**Cue:** Gustavo continues. There is one click on this slide, which shows the price with BDI. Sources: DNIT, SICRO reference BDI for special structures, medium size, 30%; TCU, Ruling 2622/2013, highways and railways, average of 21% (addresses in PRECOS.md). When you say "with the TCU one, 58 thousand", advance to the critical analysis.
-->

---
olho: 8 · Critical analysis (1 of 2)
title: What changes with another span or another depth
anim: 4
quem: Gustavo
tempo: 30
clicks: 1
titulos: ["Cost per m² × span: they are curves", "What changes with another span or another depth"]
mostrar: "in 2D, the curves for each depth forming point by point; on the click, the 3D surface"
---

<div class="g" style="grid-template-columns: 600px minmax(0,1fr); gap: 20px;">
  <div style="position: relative; width:600px; height:400px;">
    <div v-click-hide="1" style="position:absolute; inset:0;"><CurvasCusto /></div>
    <div v-click="1" style="position:absolute; inset:0;"><Superficie /></div>
  </div>
  <div class="col" style="justify-content: center; gap: 14px;">
    <div class="frase">Longer span: costlier girder, but fewer piers. The feasible minimum is at 23&nbsp;m and 1.95&nbsp;m: R$&nbsp;1,658 per m².</div>
    <div class="mini">Direct cost of the bridge per m² of deck, without BDI, with the substructure estimated. Spans: whole divisions of the 92 m. In beige, the clearance does not work; hatched, it fails. With 5 spans, two piers fall in the water. Curves: depths from 1.50 to 1.95 m, in steps of 0.15; dashed gray, the clearance does not work. Parametric study.</div>
  </div>
</div>

<!--
[Gustavo · 0:30 · cumulative 5:56]

**Speaker: Gustavo** · time 0:30 · cumulative 5:56

Could the solution be better? In the concept, no. Each girder depth gives a curve: a longer span makes the girder more expensive, but removes piers, pile caps and piles, and the cost per square meter drops up to 23 meters. [click] On the surface, beyond that the girder fails. The lowest feasible point is ours, 1,658 reais per square meter.

**Cue:** Gustavo continues. When you say "per square meter", advance to the steel.
-->

---
olho: 8 · Critical analysis (2 of 2)
title: How much steel can be saved
quem: Gustavo
tempo: 26
mostrar: "the waterfall in R$ thousand per girder; then the two conclusions below"
---

<div class="g" style="grid-template-rows: 262px auto auto; align-content: space-between; gap: 8px;">
  <div class="fig grafico-entrada"><img src="/img/s-estudo-cascata.png" alt="Direct cost of one girder, in R$ thousand, reducing the steel in steps, from the adopted design to the theoretical ceiling"></div>
  <div class="nums" style="grid-template-columns: 1.3fr 1fr 1fr;">
    <div class="n"><div class="v">1.0%</div><div class="r">without the 18th bar, with 45 cm anchorage and adjusted stirrups</div></div>
    <div class="n"><div class="v">3.2%</div><div class="r">if the girder CIA were 1.0; the P2 joint keeps the CIA</div></div>
    <div class="n"><div class="v">10.6%</div><div class="r">theoretical ceiling: reinforcement equal to the required, no commercial bars</div></div>
  </div>
  <div class="g" style="grid-template-columns: 1fr 1fr; gap: 20px;">
    <div class="frase" style="font-size: 21px;"><b>Concept</b> (span, depth, no. of girders): the adopted design is the cheapest feasible point of the study.</div>
    <div class="frase" style="font-size: 21px;"><b>Detailing</b>, same geometry: about 1% of the steel; L1 with 174 kg/m³ against 315 for Viaduct 1.</div>
  </div>
</div>

<!--
[Gustavo · 0:26 · cumulative 6:22]

**Speaker: Gustavo** · time 0:26 · cumulative 6:22

There are two conclusions. In the concept, the adopted design is the cheapest feasible point. In the detailing, with the same geometry, we remove 1% of the steel; 3.2% if the girder CIA were 1.0. The theoretical ceiling, 10.6%, uses reinforcement equal to the required.

**Cue:** Gustavo continues. When you say "equal to the required", advance to the cost of the bridge.
-->

---
olho: 7 · Cost of the works (estimate)
title: What the bridge costs
quem: Gustavo
tempo: 22
mostrar: "the calculated and estimated table; below, highlighted, the total with BDI; just below, the sentence"
---

<div class="g" style="grid-template-rows: auto auto auto auto; align-content: space-between; gap: 8px;">
  <table class="tab custo-ponte">
    <thead><tr><th>Item, two 92 m decks</th><th>Source</th><th class="d">Direct cost</th></tr></thead>
    <tbody>
      <tr><td>48 girders at R$ 48 thousand</td><td>calculated</td><td class="d">R$ 2.30 million</td></tr>
      <tr><td>Slab and cross girders</td><td>estimated</td><td class="d">R$ 0.73 million</td></tr>
      <tr><td>Erection: launching and bearings</td><td>estimated</td><td class="d">R$ 0.44 million</td></tr>
      <tr><td>Substructure</td><td>estimated</td><td class="d">R$ 0.39 to 1.27 million</td></tr>
    </tbody>
  </table>
  <div class="total-ponte">
    <div class="lado"><b>R$ 3.9 to 4.7 million</b><span>direct cost</span></div>
    <div class="centro"><div class="v">R$ 5 to 6 million · ≈ 5 months</div><div class="r">the bridge with 30% BDI (DNIT), R$ 5.0 to 6.2 million; estimated duration of 22 weeks</div></div>
    <div class="lado"><b>R$ 1.8 to 2.2 thousand</b><span>per m² of deck, with BDI</span></div>
  </div>
  <div class="frase grande">It is the capital for 2 to 3 families of 4 to live off the income at the DIEESE standard.</div>
  <p class="mini">With the 21% BDI (TCU), R$ 4.7 to 5.7 million. Necessary minimum wage (DIEESE, May 2026): R$ 8.0 thousand per month, R$ 96 thousand per year; with a real withdrawal of 4% per year, about R$ 2.4 million per family. Estimated: volumes from Deliverable 1 and SINAPI and SICRO prices, as in the parametric study.</p>
</div>

<!--
[Gustavo · 0:22 · cumulative 6:44]

**Speaker: Gustavo** · time 0:22 · cumulative 6:44

Adding the calculated girders and the estimated rest, the bridge costs 5 to 6 million reais with the DNIT BDI, between 1.8 and 2.2 thousand reais per square meter, in about 5 months of works. To give a sense of scale: it is the capital for two to three families to live off the income at the DIEESE (Brazilian labor statistics institute) standard. Thank you.

**Cue:** end of the presentation. After "thank you", advance once: the closing slide stays open during the 3 minutes of questions. The following slides are the Appendix, and whoever presented the topic answers.
-->

---
layout: obrigado
title: Thank you!
apoio: true
quem: Gustavo
---

<div class="obr-titulo">Thank you!</div>
<div class="obr-nomes">Fabio Camargo Rodrigues · Gustavo Paixão Menezes · João Victor dos Santos Mendonça</div>

<!--
[Appendix · Gustavo]

**Appendix slide** · answered by: Gustavo

Closing. It stays open during the questions: the bridge in use, seen from the riverbank, with day and night passing and traffic in both directions. To answer, go straight to the support slide for the topic.
-->

---
olho: Appendix
title: Presentation materials
apoio: true
quem: Gustavo
---

<div class="links">
  <a href="https://gustavopmenezes.github.io/pontes-set412-apresentacao/BRIEFING.pdf" target="_blank" rel="noopener"><span class="ic">📋</span><b>Briefing</b><em>one page: who says what and the likely questions</em></a>
  <a href="https://gustavopmenezes.github.io/pontes-set412-apresentacao/apresentacao-final-COM-NOTAS.pdf" target="_blank" rel="noopener"><span class="ic">🗣️</span><b>Scripts</b><em>the slides with each speaker's notes</em></a>
  <a href="https://gustavopmenezes.github.io/pontes-set412-apresentacao/entrega4-rev3-pacote.pdf" target="_blank" rel="noopener"><span class="ic">📘</span><b>Final report</b><em>package of the corrected Deliverable 4, with Deliverables 1 to 3</em></a>
  <a href="https://gustavopmenezes.github.io/pontes-set412-apresentacao/Entrega4-Folha-Detalhamento.pdf" target="_blank" rel="noopener"><span class="ic">📐</span><b>Detailing sheet (A1)</b><em>girder reinforcement</em></a>
  <a href="https://gustavopmenezes.github.io/pontes-set412-apresentacao/Entrega4-Folha-Forma.pdf" target="_blank" rel="noopener"><span class="ic">📏</span><b>Geometry sheet (A2)</b><em>girder geometry</em></a>
  <a href="https://gustavopmenezes.github.io/pontes-set412-apresentacao/apresentacao-final.pdf" target="_blank" rel="noopener"><span class="ic">🖨️</span><b>Slides as PDF</b><em>this presentation</em></a>
  <a href="https://github.com/gustavopmenezes/pontes-set412-apresentacao" target="_blank" rel="noopener"><span class="ic">💻</span><b>Repository</b><em>the code for the slides, the figures and the number checker</em></a>
</div>

<!--
[Appendix · Gustavo]

**Appendix slide** · answered by: Gustavo

Links to the materials: briefing, scripts, final report, the two drawing sheets, the slides as PDF and the repository. They open in a new tab.
-->

---
olho: Appendix · 8 · Critical analysis
title: Why the cost per m² has a minimum at 23 m
apoio: true
quem: Gustavo
---

<div class="g" style="grid-template-rows: auto 360px auto; gap: 8px;">
  <div class="frase">Longer span: costlier girder, but fewer piers; feasible minimum at 23 m, R$&nbsp;1,658 per m².</div>
  <div class="fig"><img src="/img/s-estudo-parcelas.png" alt="Direct cost per square meter broken into components by span, and by girder depth for three spans"></div>
  <div class="mini">On the left, for each span, the cheapest case that passes among the sections in the study; substructure estimated. On the right, filled: feasible; empty: the clearance does not work. Spans: divisions of the 92 m; at 46 m nothing passes. Parametric study.</div>
</div>

<!--
[Appendix · Gustavo]

**Appendix slide** · answered by: Gustavo

The cost per square meter adds three components. The superstructure gets more expensive as the span grows, because the girder spans more. Erection and substructure get cheaper, because there are fewer piers, pile caps and piles. The sum has a minimum, and the lowest feasible one is ours, 23 meters, at 1,658 reais per square meter. On the right, for each of the three spans, a deeper girder costs more.
-->

---
olho: Appendix · For the questions
title: What is in the Appendix
apoio: true
quem: Gustavo
---

<div class="g" style="grid-template-columns: minmax(0,1.2fr) minmax(0,1fr); gap: 30px; align-content: center;">
  <div class="col">
    <div class="tit2">What comes next</div>
    <ol style="font-size:19px;">
      <li>Full table of the 13 checks</li>
      <li>Bar fatigue: the two methods of Lecture 8</li>
      <li>Why precast, reinforced and I-section</li>
      <li>Neoprene bearing and horizontal force</li>
      <li>Steel at the limit, step by step</li>
      <li>Is there a cheaper alternative?</li>
      <li>What if the depth changed? (span × depth map)</li>
      <li>Construction stages in the 3D model</li>
      <li>Bar curtailment and splices, step by step</li>
      <li>Report and drawing sheets, with zoom</li>
    </ol>
  </div>
  <div class="col">
    <div class="tit2">How to use it</div>
    <p style="font-size:20px;">The Appendix is outside the 7 minutes and serves the 3 minutes of questions: whoever presented the topic goes straight to the slide.</p>
  </div>
</div>

<!--
[Appendix · Gustavo]

**Appendix slide** · answered by: Gustavo

Appendix index. Only come here if the question calls for it.
-->

---
olho: Appendix · 5 · Results of the checks
title: L1 checks · Table 19 of the design report
apoio: true
quem: João Victor
---

<div class="g">
  <div>
    <table class="tab gr">
      <thead><tr><th>Check</th><th>Section</th><th class="d">Demand</th><th class="d">Limit</th><th class="d">Ratio</th><th style="width:110px;"></th></tr></thead>
      <tbody>
        <tr><td>Flexure at ULS</td><td>midspan</td><td class="d">81.3 cm²</td><td class="d">88.4 cm²</td><td class="d">0.92</td><td><div class="barra"><i style="width:92%"></i></div></td></tr>
        <tr><td>Coverage of the shifted moment diagram</td><td>7.2 m from the support</td><td class="d">76.4 cm²</td><td class="d">78.5 cm²</td><td class="d">0.97</td><td><div class="barra"><i style="width:97%"></i></div></td></tr>
        <tr><td>Compression strut</td><td>P2</td><td class="d">1,401 kN</td><td class="d">2,718 kN</td><td class="d">0.52</td><td><div class="barra"><i style="width:52%"></i></div></td></tr>
        <tr class="gov"><td>Stirrups (ULS and fatigue)</td><td>19.55 m</td><td class="d">12.4 cm²/m</td><td class="d">12.6 cm²/m</td><td class="d">0.99</td><td><div class="barra"><i style="width:99%"></i></div></td></tr>
        <tr class="gov"><td>Stirrup fatigue</td><td>19.55 m</td><td class="d">84.2 MPa</td><td class="d">85 MPa</td><td class="d">0.99</td><td><div class="barra"><i style="width:99%"></i></div></td></tr>
        <tr><td>Fatigue of longitudinal bars</td><td>18 m</td><td class="d">67.4 MPa</td><td class="d">175 MPa</td><td class="d">0.39</td><td><div class="barra"><i style="width:39%"></i></div></td></tr>
        <tr><td>Concrete fatigue</td><td>midspan</td><td class="d">4.14 MPa</td><td class="d">12.9 MPa</td><td class="d">0.32</td><td><div class="barra"><i style="width:32%"></i></div></td></tr>
        <tr><td>Crack width</td><td>18 m</td><td class="d">0.146 mm</td><td class="d">0.3 mm</td><td class="d">0.49</td><td><div class="barra"><i style="width:49%"></i></div></td></tr>
        <tr><td>Crack width at skin reinforcement</td><td>midspan</td><td class="d">0.057 mm</td><td class="d">0.3 mm</td><td class="d">0.19</td><td><div class="barra"><i style="width:19%"></i></div></td></tr>
        <tr><td>Flange-web connection (strut)</td><td>P2</td><td class="d">1.87 MPa</td><td class="d">6.48 MPa</td><td class="d">0.29</td><td><div class="barra"><i style="width:29%"></i></div></td></tr>
        <tr><td>Anchorage at the support</td><td>P2</td><td class="d">33.0 cm</td><td class="d">35.0 cm</td><td class="d">0.94</td><td><div class="barra"><i style="width:94%"></i></div></td></tr>
        <tr><td>Splices in the same section</td><td>4.6 to 5.9 m</td><td class="d">36%</td><td class="d">50%</td><td class="d">0.71</td><td><div class="barra"><i style="width:71%"></i></div></td></tr>
        <tr><td>Transverse reinforcement of the flange</td><td>cantilever</td><td class="d">2.9 cm²/m</td><td class="d">3.35 cm²/m</td><td class="d">0.87</td><td><div class="barra"><i style="width:87%"></i></div></td></tr>
      </tbody>
    </table>
  </div>
</div>

<!--
[Appendix · João Victor]

**Appendix slide** · answered by: João Victor

If someone asks about a check that is not on slide 6, it is here, with the section and the ratio between demand and limit. The two bold rows are the tightest: the stirrups next to P2, with a ratio of 0.99.
-->

---
olho: Appendix · 5 · Fatigue of the flexural bars
title: Bar fatigue by the two methods of Lecture 8
apoio: true
quem: João Victor
---

<div class="g" style="grid-template-rows: auto auto; align-content: center; gap: 12px;">
  <div class="g" style="grid-template-columns: minmax(0,1fr) minmax(0,1fr); gap: 28px;">
    <div class="col">
      <div class="tit2">1 · Simplified (Lecture 8, slides 20 to 22)</div>
      <p class="fx"><K f="\Delta\sigma_s = \dfrac{\Delta M}{z\,A_s} \qquad z \approx d - \dfrac{h_f}{2}" /></p>
      <p class="fx"><K f="\dfrac{925{,}8 \cdot 100}{198{,}7 \cdot 68{,}7} \cdot 10 = 67{,}8\ \text{MPa}" /></p>
      <div class="nums" style="grid-template-columns: 1fr 1fr;">
        <div class="n"><div class="v">67.8 <small>MPa</small></div><div class="r">at the 18.00 m section</div></div>
        <div class="n"><div class="v">61%</div><div class="r">margin to 175 MPa</div></div>
      </div>
    </div>
    <div class="col">
      <div class="tit2">2 · Stage II (class exercise and design report)</div>
      <p class="fx"><K f="\Delta\sigma_s = \alpha_e\,\dfrac{\Delta M\,(d - x_2)}{I_2} \qquad \alpha_e = 10" /></p>
      <p class="fx"><K f="212{,}7 - 145{,}3 = 67{,}4\ \text{MPa} \qquad x_2 = 36{,}3\ \text{cm}" /></p>
      <div class="nums" style="grid-template-columns: 1fr 1fr;">
        <div class="n"><div class="v">67.4 <small>MPa</small></div><div class="r">at the 18.00 m section</div></div>
        <div class="n"><div class="v">61%</div><div class="r">margin to 175 MPa</div></div>
      </div>
    </div>
  </div>
  <div class="mini">Same data in both: <K f="\Delta M" /> of 925.8 kN·m, 14 Ø 25 anchored (68.7 cm²) and effective depth of 211 cm. In the bent bars of the splices the limit is 95 MPa, and the margin is 29%. At midspan both give 62.3 MPa.</div>
</div>

<!--
[Appendix · João Victor]

**Appendix slide** · answered by: João Victor

Lecture 8 shows two methods for the stress in the bars. The simplified one uses the approximate lever arm, the effective depth minus half the slab, and gives 67.8 megapascals. The full one computes the neutral axis and the moment of inertia in stage 2 and gives 67.4. The difference is small, and both pass with a 61% margin to the limit of 175. In the bent bars of the splices the limit is 95, and 29% still remains.
-->

---
olho: Appendix · 2 · Cross section and structural system
title: Why we adopted precast I-girders
apoio: true
quem: Fabio
---

<div class="g" style="grid-template-columns: minmax(0,1fr) minmax(0,1fr); gap: 28px; align-content: center;">
  <div class="col">
    <div class="tit2">What the deliverables say</div>
    <ul>
      <li><b>Precast:</b> the valley floods; the girder is placed by a launching truss, with no shoring or crane under the span, and all girders have the same length.</li>
      <li><b>Reinforced concrete:</b> it is what the assignment requires. With a 23 m span, L/h = 11.8, within the 10 to 15 range of Lecture 1.</li>
      <li><b>I-section:</b> saves concrete in a deep girder and houses the bars in the bottom bulb; the 100 cm top flange supports the precast deck panel.</li>
    </ul>
  </div>
  <div class="col">
    <div class="tit2">Other solutions, from the literature</div>
    <ul>
      <li><b>Prestressed:</b> the slenderness table of the concept gives 15 to 20 for a prestressed highway bridge, that is, a shallower girder for the same span.</li>
      <li>For 20 m prestressed girders, the design report cites passive reinforcement ratios of 80 to 130 kg/m³; the reinforced L1 has 173.6 kg/m³, without the 15% margin.</li>
    </ul>
  </div>
</div>

<!--
[Appendix · Fabio]

**Appendix slide** · answered by: Fabio

The girder is precast reinforced concrete, not prestressed. Precast because the valley floods and the girder is placed by a launching truss, without shoring. Reinforced because it is what the assignment requires, and the 23-meter span fits the slenderness range of reinforced concrete. I-section to save concrete and house the bars in the bottom bulb. From the literature, a prestressed girder would be shallower and would need less passive reinforcement.
-->

---
olho: Appendix · Bearing
title: 30 × 30 cm bearing
apoio: true
quem: Fabio
---

<div class="g" style="grid-template-rows: 216px auto; align-content: center; gap: 10px;">
  <div class="g" style="grid-template-columns: 360px minmax(0,1fr); gap: 20px;">
    <div class="fig"><img src="/img/s-e4-apoio.png" alt="Girder end on the P2 bearing"></div>
    <div class="col">
      <div class="aviso" style="margin-top:0;"><b>Horizontal actions</b> by the method of Lectures 12 and 13.</div>
      <div class="mini"><b>Assumptions adopted, as in class:</b> 3.6 cm of elastomer in the 5 cm of the bearing; modulus of 1 MPa; allowable stress of 11 MPa; 15 °C temperature variation. Limit of 0.5 applied to the total shear strain, on the safe side.</div>
    </div>
  </div>
  <table class="tab fm">
    <thead><tr><th>Quantity</th><th>Formula</th><th class="d">Value</th><th class="d">Limit</th><th class="d">Margin</th></tr></thead>
    <tbody>
      <tr><td>Maximum reaction</td><td><K f="N_{\text{max}} = V_g + \varphi\,V_q" /></td><td class="d">984.8 kN</td><td class="d"></td><td class="d"></td></tr>
      <tr class="gov"><td>Average compression</td><td><K f="\sigma = N_{\text{max}}/(a\,b)" /></td><td class="d">10.9 MPa</td><td class="d">11 MPa</td><td class="d">0.5%</td></tr>
      <tr><td>Slow displacement</td><td><K f="a_{H1} = (\alpha\,\Delta T + \varepsilon_{cs})\,x" /></td><td class="d">0.62 cm</td><td class="d"></td><td class="d"></td></tr>
      <tr><td>Braking per bearing</td><td><K f="R_i = F\,k_i/\textstyle\sum k_i" /></td><td class="d">8.9 kN</td><td class="d"></td><td class="d"></td></tr>
      <tr><td>Temperature and shrinkage per bearing</td><td><K f="R = k_n\,a_{H1}" /></td><td class="d">15.5 kN</td><td class="d"></td><td class="d"></td></tr>
      <tr><td>Total shear strain</td><td><K f="\tan\gamma = (a_{H1} + \delta_{fren})/h" /></td><td class="d">0.27</td><td class="d">0.5</td><td class="d">46%</td></tr>
    </tbody>
  </table>
</div>

<!--
[Appendix · Fabio]

**Appendix slide** · answered by: Fabio

The horizontal actions follow the method of Lecture 13. The 30 by 30 bearing receives 985 kilonewtons from the most loaded girder, which gives 10.9 megapascals, at the limit of the 11 from the class exercise. Horizontally, temperature and shrinkage give 15.5 kilonewtons per bearing at E1 and braking gives 8.9, and the shear strain is 0.27 against a limit of 0.5. Compression is the tightest check of the bearing.
-->

---
olho: Appendix · 8 · Steel at the limit
title: Consumption and cost with less steel
apoio: true
quem: Gustavo
---

<div class="g" style="grid-template-rows: auto auto; align-content: center; gap: 10px;">
  <table class="tab deg">
    <thead><tr><th>Step, cumulative</th><th class="d">kg/m³</th><th class="d">Direct cost</th><th class="d">With BDI</th><th class="d">Saving</th><th>What it costs in return</th></tr></thead>
    <tbody>
      <tr class="gov"><td>Study starting point</td><td class="d">175.0</td><td class="d">R$ 45.4 thousand</td><td class="d">R$ 59.1 thousand</td><td class="d"></td><td></td></tr>
      <tr><td>Without the 18th bar (R$ 220 less)</td><td class="d">173.6</td><td class="d">R$ 45.2 thousand</td><td class="d">R$ 58.8 thousand</td><td class="d">0.5%</td><td>layer with a bar on one side only</td></tr>
      <tr><td>and with 45 cm anchorage</td><td class="d">172.5</td><td class="d">R$ 45.1 thousand</td><td class="d">R$ 58.6 thousand</td><td class="d">0.8%</td><td>bearing farther from the end</td></tr>
      <tr><td>and tighter stirrups</td><td class="d">172.0</td><td class="d">R$ 45.0 thousand</td><td class="d">R$ 58.5 thousand</td><td class="d">1.0%</td><td>more stirrup zones</td></tr>
      <tr><td>and CIA of 1.0 on the girder</td><td class="d">166.3</td><td class="d">R$ 44.0 thousand</td><td class="d">R$ 57.2 thousand</td><td class="d">3.2%</td><td>redo the splice plan</td></tr>
      <tr><td>Theoretical ceiling</td><td class="d">146.0</td><td class="d">R$ 40.6 thousand</td><td class="d">R$ 52.8 thousand</td><td class="d">10.6%</td><td>no commercial bar sizes or spacings</td></tr>
    </tbody>
  </table>
  <ul>
    <li>Direct cost per girder; BDI of 30% (DNIT, special structures). Code minimums and 15% margin kept in all steps.</li>
    <li>The theoretical ceiling uses reinforcement equal to the required at each section, with no commercial bars or spacings.</li>
    <li>Values from the parametric study. The final design has 189 kg/m³ and costs R$ 48 thousand, or R$ 62 thousand with BDI.</li>
  </ul>
</div>

<!--
[Appendix · Gustavo]

**Appendix slide** · answered by: Gustavo

This is the calculation behind the waterfall, done in the parametric study. Without the symmetry bar the cost drops 0.5%; with 45 centimeters of anchorage, 0.8%; with tighter stirrups, 1.0%. With a CIA of 1.0 on the girder it reaches 3.2%, redoing the splice plan; in the design, the P2 joint keeps the CIA. The theoretical ceiling, 10.6%, uses reinforcement exactly equal to the required.
-->

---
olho: Appendix · 8 · Critical analysis
title: Cost of the superstructure and of the whole bridge
apoio: true
quem: Gustavo
---

<div class="g" style="grid-template-rows: auto auto; align-content: center; gap: 10px;">
  <table class="tab">
    <thead><tr><th>Study alternative</th><th class="d">Superstructure</th><th class="d">Whole bridge</th><th>What is lost</th></tr></thead>
    <tbody>
      <tr><td>Same span, 1.50 m girder and larger bottom bulb</td><td class="d">−R$ 47 thousand (−3.2%)</td><td class="d">−R$ 39 thousand (−1.7%)</td><td>needs Ø 12.5 mm stirrups, outside the adopted rule</td></tr>
      <tr><td>Five spans of 18.4 m</td><td class="d">−R$ 117 thousand (−8.1%)</td><td class="d">+R$ 10 thousand to +R$ 175 thousand</td><td>one more pier line, and 2 in the water</td></tr>
      <tr><td>Six spans of 15.3 m</td><td class="d">−R$ 200 thousand (−13.8%)</td><td class="d">+R$ 50 thousand to +R$ 364 thousand</td><td>two more pier lines, and 1 in the water</td></tr>
    </tbody>
  </table>
  <ul>
    <li>Differences in direct cost, for one deck, relative to the adopted design, in the parametric study.</li>
    <li>For the whole bridge, the range goes from a substructure with concrete only to a substructure with formwork and steel, estimated from the concept volumes.</li>
    <li>Four spans of 23 m is the only division with all piers on dry ground. Above 1.95 m of girder depth, the 3.0 m flood clearance does not work.</li>
  </ul>
</div>

<!--
[Appendix · Gustavo]

**Appendix slide** · answered by: Gustavo

The study repeats the checks of Deliverable 4 for other spans, depths and sections. Only the superstructure gets cheaper with shorter spans, but the whole bridge does not, because each extra span brings a pier line, and some fall in the water. In the same span, a 1.5-meter girder with a larger bottom bulb would save 1.7% on the bridge, but needs 12.5 stirrups, outside the rule we adopted. The substructure is estimated from the concept volumes.
-->

---
olho: Appendix · 8 · Parametric study
title: How girder depth affects cost
apoio: true
quem: Gustavo
---

<div class="g" style="grid-template-rows: 400px auto; align-content: center; gap: 6px;">
  <div class="fig grafico-entrada"><img src="/img/s-estudo-mapa.png" alt="Map of the bridge cost per square meter, by span and girder depth"></div>
  <div>R$ per m² of bridge. <b>White:</b> passes. <b>Gray:</b> the 3.0 m clearance does not work. <b>Hatched:</b> fails. <b>Thick border:</b> the adopted design, with a 23 m span. Parametric study.</div>
</div>

<!--
[Appendix · Gustavo]

**Appendix slide** · answered by: Gustavo

Each cell of the map is a combination of span and depth, with six girders and the section from the deliverable. In white, those that pass the checks and respect the 3-meter clearance in the flood. At the 23-meter span only the adopted depth is white: below it the bars do not fit or the stirrup is not enough, and above it the clearance does not work.
-->

---
olho: Appendix · 3 · Construction method
title: Construction stages in 3D
apoio: true
quem: Fabio
---

<div class="g">
  <div class="fig3d"><Ponte3D etapas /></div>
</div>

<!--
[Appendix · Fabio]

**Appendix slide** · answered by: Fabio

The model builds the works in the order of the design report: foundations, columns and pier caps, E1 embankment, launching of the girders span by span, cross girders, precast deck panels and cast-in-place topping, E2 embankment and asphalt surfacing. The PDF shows only the finished works. The girders are launched by the truss from E1.
-->

---
olho: Appendix · 6 · Detailing drawings
title: Bar curtailment and splices
apoio: true
quem: João Victor
---

<div class="g" style="grid-template-columns: 430px minmax(0,1fr); gap: 18px;">
  <div class="fig"><img src="/img/s-e4-escalonamento.png" alt="Shifted moment diagram of the governing half-girder with the 25 mm bars"></div>
  <ol class="didatico">
    <li><b>Required</b> (dashed): the reinforcement the moment calls for at each section. <b>Shifted</b> (red): the same curve shifted toward the support by <i>a</i>ℓ = 1.53 m next to P2 and 1.62 m next to P1; the envelope of the two halves governs. <b>Available</b> (black): the steps of the bars that exist.</li>
    <li>Each <b>band below</b> is a group of Ø 25, measured from the support axis: 10 running end to end and pairs of 19.9, 17.9, 13.4 and 8.6 m, starting at 1.55, 2.55, 4.80 and 7.20 m.</li>
    <li><b>Why there:</b> the end of each pair lies ℓb = 69 cm beyond point B, where the remaining bars suffice, rounded by 5 cm toward the support.</li>
    <li><b>The check:</b> the step of the available curve always stays above the shifted one; the smallest margin is 2.2 cm², at 7.2 m.</li>
    <li><b>Lap splices:</b> ℓ0t = 125 cm, staggered between neighboring bars, up to 36% of the bars per section (limit 50%).</li>
  </ol>
</div>

<!--
[Appendix · João Victor]

**Appendix slide** · answered by: João Victor

For whoever answers about this diagram: the red line is the required reinforcement shifted 1.53 meters toward the support, and the black one is what exists. Each pair of bars ends 69 centimeters beyond the point where the remaining ones suffice, and the black line never crosses the red one: the smallest margin is 2.2 square centimeters, at 7.2 meters. The splices are 125 centimeters long, with up to 36% of the bars per section.
-->

---
olho: Appendix · Documents
title: Report and drawing sheets
apoio: true
quem: João Victor
---

<VisorPdf :docs="[{ nome: 'Folha de detalhamento (A1)', arquivo: 'Entrega4-Folha-Detalhamento.pdf' }, { nome: 'Folha de forma (A2)', arquivo: 'Entrega4-Folha-Forma.pdf' }, { nome: 'Relatório (pacote)', arquivo: 'entrega4-rev3-pacote.pdf' }]" />

<!--
[Appendix · João Victor]

**Appendix slide** · answered by: João Victor

The two sheets and the report, to show details during the questions: mouse wheel or pinch to zoom, drag to move, arrows on the bar to change pages.
-->
