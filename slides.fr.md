---
theme: none
title: Ponts en béton · Profil 4 / Section E0
titleTemplate: "%s"
info: Présentation finale du projet pratique de SET 412 Ponts en béton (EESC-USP, 2026/2). Groupe Fabio, Gustavo et João Victor.
author: Fabio Camargo Rodrigues, Gustavo Paixão Menezes et João Victor dos Santos Mendonça
favicon: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%231f2a37'/%3E%3Cpath d='M8 26h48M14 26v22M32 26v22M50 26v22' fill='none' stroke='%23faf9f6' stroke-width='5' stroke-linecap='round'/%3E%3C/svg%3E"
lang: fr
seoMeta:
  ogTitle: Ponts en béton · Profil 4 / Section E0
  ogDescription: "Présentation finale de SET 412 (EESC-USP, 2026/2) : pont de 92 m en 4 travées de 23 m, poutres préfabriquées en béton armé."
  ogImage: https://gustavopmenezes.github.io/pontes-set412-apresentacao/og.jpg
  ogUrl: https://gustavopmenezes.github.io/pontes-set412-apresentacao/fr/
  twitterCard: summary_large_image
  twitterImage: https://gustavopmenezes.github.io/pontes-set412-apresentacao/og.jpg
htmlAttrs:
  lang: fr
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
olho: SET 412 Ponts en béton · EESC-USP · 2026/2 · Profil 4, Section E0
titulo: Pont routier à poutres préfabriquées en béton armé
quem: Fabio
tempo: 12
---

<div class="capa-linha">
  <div class="capa-nums"><b>92 m</b> en 4 travées de 23 m · 6 poutres principales en I par tablier · béton armé</div>
  <div class="capa-nomes">Fabio Camargo Rodrigues · Gustavo Paixão Menezes · João Victor dos Santos Mendonça</div>
</div>

<!--
[Fabio · 0:12 · cumul 0:12]

**Intervenant : Fabio** · durée 0:12 · cumul 0:12

Bonjour. Nous sommes Fabio, Gustavo et João Victor. Notre projet est un pont de 92 mètres en béton armé, sur le Profil 4.

**Repère :** Fabio continue. En disant « sur le Profil 4 », passez à l’ouverture.
-->

---
olho: 1 · Données du problème
title: De la route au pont
titulos: ["Section E0", "Section E0", "Profil 4"]
quem: Fabio
tempo: 46
clicks: 6
mostrar: "section, tabliers, profil, crue, culées et travées ; au dernier clic, la caméra tourne et le trafic arrive"
---

<div class="g" style="grid-template-rows: minmax(0,1fr); align-items: center;">
  <div style="width:920px; height:400px;"><Abertura /></div>
</div>

<!--
[Fabio · 0:46 · cumul 0:58]

**Intervenant : Fabio** · durée 0:46 · cumul 0:58

Nous avons reçu la section E0 : trois voies et deux accotements, soit 15,15 mètres par tablier. [clic] Ce sont deux tabliers jumeaux, un par sens : 30,40 mètres. [clic] Avec le Profil 4, nous avons vu où la route traverse la vallée. [clic] En crue, l’eau monte de 4,65 à 8,87 et couvre 82 mètres. [clic] Les culées sont aux stations 0 et 92, au sec. [clic] Quatre travées égales de 23 mètres : une seule longueur de poutre et les piles au sec. [clic] La caméra tourne et le trafic arrive dans les deux sens.

**Repère :** Fabio continue. Il y a six clics, un à chaque étape. À la dernière étape, laissez la caméra finir sa rotation et montrez les voitures avant de passer à la vue éclatée.
-->

---
olho: 2 · Conception
title: Franchir la brèche
quem: Fabio
tempo: 8
mostrar: "en passant : la vue de côté et la section, avec les quatre chiffres de la conception"
---

<div class="g s3" style="grid-template-columns: 540px minmax(0,1fr); grid-template-rows: minmax(0,1fr) minmax(0,1fr); gap: 6px 18px;">
  <div class="fig"><img src="/img/s3-longitudinal.png" alt="Vue de côté du pont sur le Profil 4, avec les travées et les joints"></div>
  <div class="nums" style="grid-row: 1 / span 2; grid-column: 2; grid-template-columns: 1fr; align-content: space-between; gap: 7px;">
    <div class="n"><div class="v">4 × 23 = 92 m</div><div class="r">piles au sec, une seule poutre ; à poutres, car une dalle pleine ne va que jusqu’à 20 m (Leonhardt, p. 72)</div></div>
    <div class="n"><div class="v">1,95 m de hauteur</div><div class="r">L/h = 11,8 : plage de 10 à 15 (Cours 1 ; polycopié, Tableau 4.2)</div></div>
    <div class="n"><div class="v">6 tous les 2,83 m</div><div class="r">âme de 20 cm ; Leonhardt : 2 à 3,5 m et âme de 16 à 20 cm (apud El Debs et Takeya, p. 79)</div></div>
    <div class="n"><div class="v">3 entretoises</div><div class="r">par travée : sur appuis et à mi-travée</div></div>
    <div class="n"><div class="v">joints en E1, P2, E2</div><div class="r">dalle continue sur P1 et P3 ; poutres isostatiques</div></div>
  </div>
  <div class="fig"><img src="/img/s3-secao.png" alt="Coupe transversale d’un tablier à mi-travée"></div>
</div>

<!--
[Fabio · 0:08 · cumul 1:06]

**Intervenant : Fabio** · durée 0:08 · cumul 1:06

Diapositive de transition. En résumé : quatre travées de 23 mètres, des poutres de 1,95 mètre, six par tablier.

**Repère :** Fabio continue. Diapositive de transition : montrez et enchaînez. En disant « six par tablier », passez aux éléments.
-->

---
olho: 2 · Section et système structurel
title: Les éléments d’une travée
quem: Fabio
tempo: 28
clicks: 1
anim: 12
mostrar: "les cartes des éléments et le TB-450 qui passe ; au clic, les éléments qui se séparent, avec les accolades superstructure et infrastructure"
---

<div class="g s3" style="grid-template-columns: 350px 34px minmax(0,1fr); gap: 8px;">
  <div class="cartoes-pecas">
    <div class="grupo">
      <div class="cp"><div class="v">25 cm</div><div class="r">dalle : prédalle 6 + béton coulé en place 19</div></div>
      <div class="cp"><div class="v">6 × I</div><div class="r">L1 à L6 tous les 2,83 m ; h 1,95 m</div></div>
      <div class="cp"><div class="v">3 × 40 × 170</div><div class="r">entretoises par travée (cm)</div></div>
      <div class="cp"><div class="v">4 cm</div><div class="r">joints en E1, P2 et E2</div></div>
    </div>
    <div class="grupo">
      <div class="cp"><div class="v">30 × 30 cm</div><div class="r">appareils en élastomère</div></div>
      <div class="cp"><div class="v">100 × 160</div><div class="r">chevêtres (cm)</div></div>
      <div class="cp"><div class="v">Ø 100 / Ø 80</div><div class="r">piles et pieux (cm)</div></div>
      <div class="cp tb"><div class="v">TB-450</div><div class="r">6 roues de 75 kN sur 6,0 × 3,0 m, + 5 kN/m²</div></div>
    </div>
  </div>
  <div class="chaves" v-click="1">
    <div class="chave" style="flex: 0 0 41%;"><span>superstructure</span></div>
    <div class="chave" style="flex: 0 0 52%;"><span>appuis et infrastructure</span></div>
  </div>
  <div style="width:100%; height:100%; min-height:0;"><Ponte3D explodida /></div>
</div>

<!--
[Fabio · 0:28 · cumul 1:34]

**Intervenant : Fabio** · durée 0:28 · cumul 1:34

Dans une travée, la dalle de 25 centimètres repose sur six poutres principales en I tous les 2,83 mètres, de 1,95 de hauteur. Par-dessus passe le TB-450. [clic] Au-dessus des appareils d’appui, la superstructure ; en dessous, chevêtres, piles, semelles et pieux. La dalle est continue sur P1 et P3, avec des joints seulement aux culées et en P2.

**Repère :** Fabio continue. Il y a un clic, qui sépare les éléments. En disant « aux culées et en P2 », passez à la méthode de construction.
-->

---
olho: 3 · Phases du chantier
title: Méthode de construction
quem: Fabio
tempo: 32
anim: 33
mostrar: "le montage en boucle ; les cartes suivent la phase ; en teinte chaude le préfabriqué, en teinte froide le coulé en place"
---

<MetodoConstrutivo />

<!--
[Fabio · 0:32 · cumul 2:06]

**Intervenant : Fabio** · durée 0:32 · cumul 2:06

En teinte chaude, le préfabriqué : les poutres principales, de 437 kilonewtons, arrivent terminées et la poutre de lancement de 48 mètres les pose travée par travée. En teinte froide, le coulé en place, qui monte dans le coffrage. Les poutres reposent sur des appareils en élastomère de 30 par 30 par 5 centimètres, sur des bossages. Nous estimons 22 semaines, avec l’épreuve de chargement à la fin. João Victor présente les charges.

**Repère :** la parole passe à João Victor. En entendant « présente les charges », João Victor passe la diapositive et commence.
-->

---
olho: 4 · Convoi type et enveloppes
title: Charges et sollicitations sur L1
quem: João Victor
tempo: 40
clicks: 2
anim: 3
mostrar: "les calculs de la charge permanente ; au 1er clic, le TB-450 sur la chaussée (plan et vue) et le convoi type ; au 2e, les enveloppes qui se dessinent"
---

<div class="s5">
  <div v-click-hide="1" class="s5-a col" style="justify-content: space-evenly; align-items: center;">
    <div class="tit2">Charge permanente par poutre principale (le tablier divisé par les 6 poutres)</div>
    <table class="tab cargas grande">
      <tbody>
        <tr><td>poutre</td><td><K f="0{,}762 \times 25" /></td><td class="d">19,1 kN/m</td></tr>
        <tr><td>dalle de 25 cm</td><td><K f="0{,}25 \times 15{,}15 \times 25 \div 6" /></td><td class="d">15,8 kN/m</td></tr>
        <tr><td>barrières, revêtement et rechargement</td><td><K f="(10{,}72 + 10{,}33 + 28{,}70) \div 6" /></td><td class="d">8,3 kN/m</td></tr>
        <tr class="gov"><td>g, charge répartie</td><td><K f="258{,}74 \div 6" /></td><td class="d">43,1 kN/m</td></tr>
        <tr><td>entretoise centrale, concentrée</td><td><K f="2{,}63 \times 1{,}70 \times 0{,}40 \times 25 \div 2" /></td><td class="d">22,4 kN</td></tr>
      </tbody>
    </table>
  </div>
  <div v-click="[1, 2]" class="s5-b g" style="grid-template-columns: 509px 380px; justify-content: space-between;">
    <div class="col" style="justify-content: center;"><img src="/img/s-tb450-planta.png" style="width: 509px;" alt="Plan du tablier avec les 3 voies, les accotements et le TB-450 contre la barrière du côté de L1, avec les cotes du véhicule"></div>
    <div class="col" style="justify-content: space-between;">
      <img src="/img/s-tb450-vista.png" style="width: 380px;" alt="Vue latérale du TB-450 avec les 3 essieux espacés de 1,5 m et la charge répartie">
      <img src="/img/s-e2-trem-tipo.png" style="width: 380px;" alt="Convoi type complet et simplifié de la poutre principale L1">
      <div class="mini">1re roue à 0,50 m de la barrière : <K f="Q = 75\,(0{,}504 + 0{,}403)\,\varphi = 68{,}0\,\varphi" /> kN par essieu</div>
    </div>
  </div>
  <div v-click="2" class="s5-env">
    <div class="g" style="grid-template-columns: 450px 450px; justify-content: space-between; align-items: center;">
      <div class="env"><img src="/img/s-e3-envM-base.png" alt="Enveloppe du moment fléchissant de L1"><img class="linhas" src="/img/s-e3-envM-linhas.png" alt=""></div>
      <div class="env"><img src="/img/s-e3-envV-base.png" alt="Enveloppe de l’effort tranchant de L1"><img class="linhas" src="/img/s-e3-envV-linhas.png" alt=""></div>
    </div>
    <div class="nums" style="grid-template-columns: repeat(4, 1fr);">
      <div class="n"><div class="v">1,23</div><div class="r">impact <K f="\varphi" /> en travée</div></div>
      <div class="n"><div class="v">1,53</div><div class="r">avec CIA, près de P2</div></div>
      <div class="n"><div class="v">7 282 <small>kN·m</small></div><div class="r">de calcul, en travée</div></div>
      <div class="n"><div class="v">1 401 <small>kN</small></div><div class="r">de calcul, en P2</div></div>
    </div>
    <p class="mini">Bande grise : sur les 5 m près du joint de P2 s’applique le CIA de 1,25 ; en x = 18 m le <K f="\varphi" /> passe de 1,23 à 1,53 et le <K f="M_d" /> saute de 4 917 à 5 473 kN·m. Graphiques : enveloppes caractéristiques, <K f="g + \varphi\,q" />.</p>
  </div>
</div>

<!--
[João Victor · 0:40 · cumul 2:46]

**Intervenant : João Victor** · durée 0:40 · cumul 2:46

La charge permanente d’une poutre principale totalise 43,1 kilonewtons par mètre, plus 22,4 de l’entretoise. [clic] Le TB-450 contre la barrière est ce qui charge le plus L1 : 68 φ par essieu. [clic] Le saut à 18 mètres, c’est le CIA, de 1,23 à 1,53. En travée, le moment de calcul est de 7 282 kilonewtons-mètres ; en P2, l’effort tranchant est de 1 401.

**Repère :** João Victor continue. Il y a deux clics. En disant « 1 401 », passez au tableau des vérifications.
-->

---
olho: 5 · Résultats des vérifications
title: La fatigue des cadres a la plus faible marge
quem: João Victor
tempo: 30
mostrar: "la colonne des formules et celle de la marge ; les deux lignes de la fatigue des barres ; enfin la ligne en gras des cadres"
---

<div class="g" style="grid-template-rows: auto auto; align-content: center; gap: 10px;">
  <table class="tab fm">
    <thead><tr><th>Vérification de la poutre principale L1</th><th>Formule utilisée</th><th class="d">Valeur</th><th class="d">Limite</th><th class="d">Marge</th><th style="width:64px;">Taux</th></tr></thead>
    <tbody>
      <tr><td>Flexion à l’ELU</td><td><K f="A_s = M_d/(f_{yd}\,z)" /></td><td class="d">81,3 cm²</td><td class="d">88,4 cm²</td><td class="d">8%</td><td><div class="barra"><i style="width:92%"></i></div></td></tr>
      <tr><td>Bielle comprimée</td><td><K f="V_{Rd2} = 0{,}27\,\alpha_{v2}\,f_{cd}\,b_w\,d" /></td><td class="d">1 401 kN</td><td class="d">2 718 kN</td><td class="d">48%</td><td><div class="barra"><i style="width:52%"></i></div></td></tr>
      <tr><td>Cadres à l’ELU, en P2</td><td><K f="A_{sw}/s = (V_d - V_{c0})/(0{,}9\,d\,f_{ywd})" /></td><td class="d">11,7 cm²/m</td><td class="d">15,7 cm²/m</td><td class="d">26%</td><td><div class="barra"><i style="width:74%"></i></div></td></tr>
      <tr><td>Fatigue des barres, Cours 8</td><td><K f="\Delta\sigma_s = \Delta M/(z\,A_s)" /> et stade II</td><td class="d">67,8 et 67,4 MPa</td><td class="d">175 MPa</td><td class="d">61%</td><td><div class="barra"><i style="width:39%"></i></div></td></tr>
      <tr><td>Fatigue du béton</td><td><K f="\eta_c\,\gamma_f\,\sigma_{c2} \le 0{,}45\,f_{cd}" /></td><td class="d">4,14 MPa</td><td class="d">12,9 MPa</td><td class="d">68%</td><td><div class="barra"><i style="width:32%"></i></div></td></tr>
      <tr class="gov"><td>Fatigue des cadres, à 19,55 m</td><td><K f="\Delta\sigma_{sw} = \Delta V/(0{,}9\,d\,A_{sw}/s)" /></td><td class="d">84,2 MPa</td><td class="d">85 MPa</td><td class="d">1%</td><td><div class="barra"><i style="width:99%"></i></div></td></tr>
      <tr><td>Ouverture des fissures</td><td><K f="w_k = \min(w_1;\,w_2)" /></td><td class="d">0,146 mm</td><td class="d">0,3 mm</td><td class="d">51%</td><td><div class="barra"><i style="width:49%"></i></div></td></tr>
      <tr><td>Ancrage sur appui</td><td><K f="\ell_{b,nec} = \alpha\,\ell_b\,A_{s,calc}/A_{s,ef}" /></td><td class="d">33,0 cm</td><td class="d">35,0 cm</td><td class="d">6%</td><td><div class="barra"><i style="width:94%"></i></div></td></tr>
    </tbody>
  </table>
  <div class="evita">
    <div class="evita-tit">Ce qu’évitent les critères les plus serrés</div>
    <ul>
      <li><b>Fatigue des cadres, 84 sur 85 MPa :</b> des fissures inclinées près de P2 qui grandissent à chaque camion jusqu’à rompre le cadre au pliage (NBR 6118, norme brésilienne du béton, article 23.5).</li>
      <li><b>Ancrage, 33 sur 35 cm :</b> des barres qui glissent à l’about de la poutre, au-dessus de l’appareil (NBR 6118, article 9.4).</li>
      <li><b>Flexion, 18 Ø 25 (le calcul en demande 17) :</b> des fissures de flexion ouvertes et une flèche plus grande à mi-travée.</li>
    </ul>
  </div>
</div>

<!--
[João Victor · 0:30 · cumul 3:16]

**Intervenant : João Victor** · durée 0:30 · cumul 3:16

Toutes les vérifications passent. En flexion, le calcul demande 17 barres de 25 et nous en avons adopté 18. La fatigue des barres donne 67 mégapascals par les deux méthodes du Cours 8, avec 61% de marge. Le point le plus serré est le cadre près de P2, à 19,55 mètres : 84 mégapascals pour une limite de 85.

**Repère :** João Victor continue. En disant « une limite de 85 », passez aux efforts horizontaux.
-->

---
olho: 5 · Résultats des vérifications
title: Efforts horizontaux sur les appuis
quem: João Victor
tempo: 12
mostrar: "en passant : la rigidité et la part de chaque appui, le centre élastique et les deux vérifications de l’élastomère"
---

<div class="g s-horiz-g" style="grid-template-rows: 280px auto auto auto; align-content: space-between; gap: 2px;">
  <div class="fig"><img src="/img/s-horiz.fr.png" alt="Tronçon continu E1-P1-P2 avec le freinage de 165 kN, le centre élastique à 20,7 m de E1 et l’effort sur chaque appui: E1 146 kN, P1 90 kN, P2 115 kN"></div>
  <table class="tab fm">
    <thead><tr><th>Appui du tronçon E1-P2</th><th class="d">Rigidité <K f="k" /></th><th class="d">Part</th><th class="d">Freinage</th><th class="d">Température</th><th class="d">Total</th><th class="d">Élastomère</th></tr></thead>
    <tbody>
      <tr><td>E1 : 6 appareils</td><td class="d">15 000 kN/m</td><td class="d">32%</td><td class="d">53 kN</td><td class="d">93 kN</td><td class="d">146 kN</td><td class="d"><K f="\gamma" /> = 0,27 sur 0,5</td></tr>
      <tr><td>P1 : 12 appareils + 3 fûts</td><td class="d">21 200 kN/m</td><td class="d">46%</td><td class="d">75 kN</td><td class="d">15 kN</td><td class="d">90 kN</td><td class="d"></td></tr>
      <tr><td>P2 : 6 appareils + 3 fûts</td><td class="d">10 300 kN/m</td><td class="d">22%</td><td class="d">37 kN</td><td class="d">78 kN</td><td class="d">115 kN</td><td class="d">σ = 10,9 sur 11 MPa</td></tr>
    </tbody>
  </table>
  <div class="xce"><K f="x_{CE} = \sum k_i\,x_i \,/\, \sum k_i = (15\,000 \cdot 0 + 21\,200 \cdot 23 + 10\,300 \cdot 46) \,/\, 46\,500 = 20{,}7\ \text{m}" /></div>
  <p class="mini">Rigidité (Activité 3) : appareil <K f="G\,A/h" /> en série avec les fûts <K f="3EI/L^3" /> ; température et retrait partent du centre élastique et s’équilibrent (93 = 15 + 78).</p>
</div>

<!--
[João Victor · 0:12 · cumul 3:28]

**Intervenant : João Victor** · durée 0:12 · cumul 3:28

À l’horizontale, le freinage de 165 kilonewtons se répartit selon la rigidité des appuis ; l’élastomère reste à 0,27 de distorsion, pour 0,5.

**Repère :** João Victor continue. Diapositive de transition. En disant « pour 0,5 », passez au coffrage de la poutre.
-->

---
olho: 6 · Plans d’exécution (1 sur 3)
title: Le coffrage de la poutre principale
anim: 3
quem: João Victor
tempo: 30
clicks: 4
mostrar: "la coupe A-A et l’élévation ; en bas, la face et la perspective côte à côte : les armatures mises en place ; à chaque clic, coffrage, bétonnage, décoffrage et la poutre entière"
---

<div class="g" style="grid-template-columns: 300px minmax(0,1fr); gap: 20px;">
  <div class="fig"><img src="/img/s-e4-forma-corte.png" alt="Coupe A-A de la poutre principale, cotée en centimètres"></div>
  <div class="col">
    <div class="fig" style="flex: 0 0 154px;"><img src="/img/s-e4-forma-elev.png" alt="Élévation de la poutre principale, avec appareils d’appui, entretoises et dalle en pointillés"></div>
    <div style="flex: 1 1 0; min-height: 215px;"><VigaArmada forma /></div>
    <p class="leg">poutre de <b>23 m</b> × <b>195 cm</b> ; table 100 × 16, âme 20, talon 60 × 25, goussets 30 et 21, élastomère 30 × 30 à 23 de l’about (cm). <b>Coffrage métallique unique</b>, réutilisé pour les 48 poutres principales ; dans le coût, 20 réemplois (SICRO) et 119 m² par poutre.</p>
  </div>
</div>

<!--
[João Victor · 0:30 · cumul 3:58]

**Intervenant : João Victor** · durée 0:30 · cumul 3:58

Le coffrage de la poutre : table de 100 par 16, âme de 20 et talon de 60 par 25. D’abord les armatures : barres de 25 dans le talon, cadres, armatures de peau et table. [clic] Le coffrage est métallique, un seul, pour les 48 poutres principales : 119 mètres carrés par poutre. [clic] Bétonnage, [clic] décoffrage, [clic] et la poutre de 23 mètres et 195 centimètres.

**Repère :** João Victor continue. Il y a quatre clics, un par étape. En disant « 195 centimètres », passez aux cadres.
-->

---
olho: 6 · Plans d’exécution (2 sur 3)
title: "Ferraillage : cadres"
quem: João Victor
tempo: 9
mostrar: "en passant : N7, N8 et N11 dessinés à part, avec les segments et les angles ; le détail de l’extrémité du N8"
---

<div class="g" style="grid-template-rows: 330px auto; align-content: space-evenly; gap: 10px;">
  <div class="fig"><img src="/img/s-e4-estribos-soltos.png" alt="Cadres N7, N8 et N11 dessinés à part, avec les segments cotés en centimètres et les angles des crochets"></div>
  <p class="leg">Cotes à l’axe, en cm. Sur le N8, 146° est l’angle intérieur du pliage, entre la branche inclinée et l’extrémité : la barre tourne de 34°. Dans la référence du Cours 12, c’est 136°, car l’angle suit l’inclinaison du gousset. Extrémités de 10 cm, mandrin de 3 Ø.</p>
</div>

<!--
[João Victor · 0:09 · cumul 4:07]

**Intervenant : João Victor** · durée 0:09 · cumul 4:07

Les cadres : le N7 en J, le N8 qui suit le gousset, avec le pliage à 146 degrés, et le N11 de la table.

**Repère :** João Victor continue. Diapositive de transition. En disant « le N11 de la table », passez aux coupes.
-->

---
olho: 6 · Plans d’exécution (3 sur 3)
title: "Ferraillage : armatures"
quem: João Victor
tempo: 27
mostrar: "dans les coupes, les barres de l’appui à mi-travée ; dans le détail, le N7 en J et le N8 qui suit le gousset"
---

<div class="g" style="grid-template-columns: 470px minmax(0,1fr); gap: 16px;">
  <div class="fig">
    <img src="/img/s-e4-secoes.png" alt="Coupes A-A, B-B et C-C de la poutre principale, avec les cadres corrigés">
    <p class="leg">18 Ø 25 à mi-travée · 16 en B-B · 10 sur appui</p>
  </div>
  <div class="fig">
    <img src="/img/s-e4-estribo.png" alt="Cadres corrigés: N7 en J, deux barres par position, et N8 qui suit le gousset">
    <p class="leg">N7 : 269 cm, extrémité de 17,5 cm dans la dalle · N8 : 233 cm, crochets à 146°</p>
  </div>
</div>

<!--
[João Victor · 0:27 · cumul 4:34]

**Intervenant : João Victor** · durée 0:27 · cumul 4:34

Dans le ferraillage corrigé, le cadre de l’âme est ouvert : deux barres en J, dont les extrémités entrent de 17,5 centimètres dans la dalle. Celui du talon suit le gousset, avec des crochets à 146 degrés. Dans les coupes, il y a 18 barres de 25 à mi-travée, 16 en B-B et 10 sur appui. Gustavo présente les ratios et le coût.

**Repère :** la parole passe à Gustavo. En entendant « les ratios et le coût », Gustavo passe la diapositive et commence.
-->

---
olho: 7 · Ratios d’acier et épaisseur moyenne
title: Quantités d’acier et de béton
quem: Gustavo
tempo: 26
mostrar: "les trois grands chiffres ; en bas, la réglette avec L1 parmi les autres projets"
---

<div class="g s9" style="grid-template-rows: auto minmax(0,1fr) auto; gap: 12px;">
  <div class="nums" style="grid-template-columns: repeat(3, 1fr); gap: 8px 22px;">
    <div class="n g3"><div class="v">189 <small>kg/m³</small></div><div class="r">3 313 kg ÷ 17,5 m³ de poutre, avec 15% de marge</div></div>
    <div class="n g3"><div class="v">63,4 <small>cm</small></div><div class="r">épaisseur moyenne : béton d’une travée ÷ surface du tablier, une dalle pleine équivalente</div></div>
    <div class="n g3"><div class="v">57 <small>kg/m²</small></div><div class="r">acier des 6 poutres principales ÷ surface de tablier</div></div>
  </div>
  <div class="g" style="grid-template-columns: minmax(0,1.3fr) minmax(0,1fr); gap: 26px; align-content: center;">
    <div>
      <div class="tit2">Acier d’une poutre principale : 2 881 kg sans marge</div>
      <div class="comp">
        <div>Barres Ø 25 de flexion</div><div class="barra"><i style="width:100%"></i></div><div class="q">1 343 kg · 47%</div>
        <div>Cadres Ø 10, N7 et N8</div><div class="barra"><i style="width:59.1%"></i></div><div class="q">794 kg · 28%</div>
        <div>Aciers de détail</div><div class="barra"><i style="width:23.5%"></i></div><div class="q">316 kg · 11%</div>
        <div>Armatures de peau Ø 10</div><div class="barra"><i style="width:21.0%"></i></div><div class="q">283 kg · 10%</div>
        <div>Armatures supérieures 4 Ø 16</div><div class="barra"><i style="width:10.8%"></i></div><div class="q">145 kg · 5%</div>
      </div>
    </div>
    <div>
      <div class="tit2">Béton d’une travée : 221 m³</div>
      <div class="comp">
        <div>6 poutres principales</div><div class="barra"><i style="width:100%"></i></div><div class="q">105 m³</div>
        <div>Dalle de 25 cm</div><div class="barra"><i style="width:83%"></i></div><div class="q">87,1 m³</div>
        <div>3 entretoises</div><div class="barra"><i style="width:27.5%"></i></div><div class="q">28,9 m³</div>
      </div>
    </div>
  </div>
  <div class="regua">
    <div class="regua-tit">Beaucoup ou peu ? Ratio d’acier de la poutre principale (kg/m³)</div>
    <div class="regua-trilho">
      <div class="faixa" style="left:7.4%; width:18.5%;"></div>
      <div class="marca" style="left:25.6%;"></div><div class="rot ano n0 dir" style="right:74.8%;">2020</div>
      <div class="marca" style="left:28.1%;"></div><div class="rot ano n0 dir" style="left:28.5%;">2019</div>
      <div class="marca" style="left:65.9%;"></div><div class="rot ano n0" style="left:65.9%;">2018</div>
      <div class="marca" style="left:94.4%;"></div><div class="rot ano n0 dir" style="right:5.6%;">Viaduc 1 : 315</div>
      <div class="marca nossa" style="left:42.2%;"></div><div class="rot topo nossa dir" style="right:58.4%;">L1 : 174, même base</div>
      <div class="marca nossa" style="left:47.8%;"></div><div class="rot topo nossa" style="left:48.4%;">L1 : 189, avec 15% de marge</div>
      <div class="tick" style="left:14.8%;">100</div>
      <div class="tick" style="left:33.3%;">150</div>
      <div class="tick" style="left:51.9%;">200</div>
      <div class="tick" style="left:70.4%;">250</div>
      <div class="tick" style="left:88.9%;">300</div>
    </div>
    <p class="mini">Années : équipes précédentes ; elles et le Viaduc 1 du cours sont sans marge et avec recouvrements, comme le 174 de L1 ; le 189 est le ratio des consignes, avec 15% de marge. Bande grise : poutres précontraintes de 20 m, 80 à 130 d’armatures passives (Coelho, 2023).</p>
  </div>
</div>

<!--
[Gustavo · 0:26 · cumul 5:00]

**Intervenant : Gustavo** · durée 0:26 · cumul 5:00

Une poutre principale contient 3 313 kilos d’acier avec la marge de 15% : 189 kilos par mètre cube. L’épaisseur moyenne est de 63,4 centimètres, et on a 57 kilos par mètre carré. Sur la même base que les autres projets, sans marge, L1 est à 174, en dessous des 315 du Viaduc 1.

**Repère :** Gustavo continue. En disant « 315 du Viaduc 1 », passez au coût.
-->

---
olho: 7 · Ratios et coût (estimation)
title: Combien coûte une poutre principale
anim: 12
quem: Gustavo
tempo: 26
mostrar: "la ligne du total ; ensuite la poutre principale et les chiffres de droite"
---

<div class="g s11" style="grid-template-columns: minmax(0,1fr) 300px; gap: 20px;">
  <div>
    <table class="tab custo">
      <thead><tr><th>Poste, par poutre principale</th><th class="d">Quantité</th><th class="d">Prix unit.</th><th class="d">Total</th></tr></thead>
      <tbody>
        <tr><td>Ferraillage CA-50 Ø 25</td><td class="d">1 545 kg</td><td class="d">8,71 R$</td><td class="d">13 500 R$</td></tr>
        <tr><td>Ferraillage CA-50 Ø 16</td><td class="d">166 kg</td><td class="d">7,92 R$</td><td class="d">1 300 R$</td></tr>
        <tr><td>Ferraillage CA-50 Ø 10</td><td class="d">1 435 kg</td><td class="d">10,1 R$</td><td class="d">14 500 R$</td></tr>
        <tr><td>Ferraillage CA-50 Ø 8</td><td class="d">168 kg</td><td class="d">11,6 R$</td><td class="d">2 000 R$</td></tr>
        <tr><td>Béton C40, mise en place comprise</td><td class="d">17,5 m³</td><td class="d">665 R$</td><td class="d">11 600 R$</td></tr>
        <tr><td>Coffrage métallique</td><td class="d">119 m²</td><td class="d">43,2 R$</td><td class="d">5 100 R$</td></tr>
        <tr class="gov"><td>Coût direct d’une poutre principale</td><td class="d"></td><td class="d"></td><td class="d">48 000 R$</td></tr>
      </tbody>
    </table>
    <div class="aviso"><b>Coût direct estimé de la poutre principale terminée sur le chantier.</b> Acier : 65% du coût. Prix de São Paulo, sans exonération de charges : SINAPI (référentiel public de prix brésilien) de 10/2026 et, pour le coffrage, SICRO de 07/2026. Matériaux : 84%. Main-d’œuvre : 16%. <b>BDI :</b> de 21% (TCU, arrêt 2622/2013, moyenne) à 30% (DNIT, ouvrages d’art), soit de 58 000 R$ à 62 000 R$ par poutre principale.</div>
  </div>
  <div class="col">
    <div class="fig3d" style="flex: 1 1 0;"><VigaArmada /></div>
    <div class="nums" style="grid-template-columns: 1fr; gap: 6px;">
      <div class="n"><div class="v">826 R$ <small>par m²</small></div><div class="r">de tablier ; 1 074 R$ avec BDI de 30%</div></div>
      <div class="n" v-click><div class="v">62 000 R$</div><div class="r">avec BDI de 30% (DNIT)</div></div>
    </div>
  </div>
</div>

<!--
[Gustavo · 0:26 · cumul 5:26]

**Intervenant : Gustavo** · durée 0:26 · cumul 5:26

Selon le SINAPI d’octobre, une poutre principale coûte environ 48 000 reais de coût direct, dont 65% d’acier. Cela fait 826 reais par mètre carré. [clic] Avec le BDI (frais généraux et marge) du DNIT, de 30%, on arrive à 62 000 ; avec celui du TCU, 58 000.

**Repère :** Gustavo continue. Il y a un clic sur cette diapositive, qui montre le prix avec BDI. Sources : DNIT, BDI de référence du SICRO pour les ouvrages d’art, taille moyenne, 30% ; TCU, arrêt 2622/2013, routes et voies ferrées, moyenne de 21% (adresses dans PRECOS.md). En disant « avec celui du TCU, 58 000 », passez à l’analyse critique.
-->

---
olho: 8 · Analyse critique (1 sur 2)
title: Ce qui change avec une autre portée ou une autre hauteur
anim: 4
quem: Gustavo
tempo: 30
clicks: 1
titulos: ["Coût par m² × portée : ce sont des courbes", "Ce qui change avec une autre portée ou une autre hauteur"]
mostrar: "en 2D, les courbes par hauteur qui se forment point par point ; au clic, la surface en 3D"
---

<div class="g" style="grid-template-columns: 600px minmax(0,1fr); gap: 20px;">
  <div style="position: relative; width:600px; height:400px;">
    <div v-click-hide="1" style="position:absolute; inset:0;"><CurvasCusto /></div>
    <div v-click="1" style="position:absolute; inset:0;"><Superficie /></div>
  </div>
  <div class="col" style="justify-content: center; gap: 14px;">
    <div class="frase">Portée plus grande : poutre plus chère, mais moins de piles. Le minimum viable est à 23&nbsp;m et 1,95&nbsp;m : 1 658&nbsp;R$ par m².</div>
    <div class="mini">Coût direct du pont par m² de tablier, sans BDI, avec l’infrastructure estimée. Portées : divisions entières des 92 m. En beige, le gabarit n’est pas respecté ; hachuré, ne passe pas. Avec 5 travées, deux piles tombent dans l’eau. Courbes : hauteurs de 1,50 à 1,95 m, par pas de 0,15 ; gris pointillé, le gabarit n’est pas respecté. Étude paramétrique.</div>
  </div>
</div>

<!--
[Gustavo · 0:30 · cumul 5:56]

**Intervenant : Gustavo** · durée 0:30 · cumul 5:56

La solution pourrait-elle être meilleure ? Pour la conception, non. Chaque hauteur de poutre donne une courbe : une portée plus grande rend la poutre plus chère, mais supprime des piles, des semelles et des pieux, et le coût par mètre carré baisse jusqu’à 23 mètres. [clic] Sur la surface, au-delà, la poutre ne passe pas. Le point viable le plus bas est le nôtre, 1 658 reais par mètre carré.

**Repère :** Gustavo continue. En disant « par mètre carré », passez à l’acier.
-->

---
olho: 8 · Analyse critique (2 sur 2)
title: Combien d’acier peut-on économiser ?
quem: Gustavo
tempo: 26
mostrar: "la cascade en milliers de R$ par poutre principale ; ensuite les deux conclusions en bas"
---

<div class="g" style="grid-template-rows: 262px auto auto; align-content: space-between; gap: 8px;">
  <div class="fig grafico-entrada"><img src="/img/s-estudo-cascata.png" alt="Coût direct d’une poutre principale, en milliers de R$, en réduisant l’acier par paliers, de la solution adoptée au plafond théorique"></div>
  <div class="nums" style="grid-template-columns: 1.3fr 1fr 1fr;">
    <div class="n"><div class="v">1,0%</div><div class="r">sans la 18e barre, avec 45 cm d’ancrage et des cadres ajustés</div></div>
    <div class="n"><div class="v">3,2%</div><div class="r">si le CIA de la poutre était de 1,0 ; le joint de P2 maintient le CIA</div></div>
    <div class="n"><div class="v">10,6%</div><div class="r">plafond théorique : armatures égales au nécessaire, sans barres commerciales</div></div>
  </div>
  <div class="g" style="grid-template-columns: 1fr 1fr; gap: 20px;">
    <div class="frase" style="font-size: 21px;"><b>Conception</b> (portée, hauteur, nb de poutres) : la solution adoptée est le point viable le moins cher de l’étude.</div>
    <div class="frase" style="font-size: 21px;"><b>Ferraillage</b>, même géométrie : environ 1% de l’acier ; L1 à 174 kg/m³ contre 315 pour le Viaduc 1.</div>
  </div>
</div>

<!--
[Gustavo · 0:26 · cumul 6:22]

**Intervenant : Gustavo** · durée 0:26 · cumul 6:22

Il y a deux conclusions. Pour la conception, la solution adoptée est le point viable le moins cher. Pour le ferraillage, à géométrie égale, nous gagnons 1% de l’acier ; 3,2% si le CIA de la poutre était de 1,0. Le plafond théorique, de 10,6%, prend des armatures égales au nécessaire.

**Repère :** Gustavo continue. En disant « égales au nécessaire », passez au coût du pont.
-->

---
olho: 7 · Coût de l’ouvrage (estimation)
title: Combien coûte le pont
quem: Gustavo
tempo: 22
mostrar: "le tableau calculé et estimé ; en bas, en évidence, le total avec BDI ; juste en dessous, la phrase"
---

<div class="g" style="grid-template-rows: auto auto auto auto; align-content: space-between; gap: 8px;">
  <table class="tab custo-ponte">
    <thead><tr><th>Poste, deux tabliers de 92 m</th><th>Origine</th><th class="d">Coût direct</th></tr></thead>
    <tbody>
      <tr><td>48 poutres principales à 48 000 R$</td><td>calculé</td><td class="d">2,30 millions R$</td></tr>
      <tr><td>Dalle et entretoises</td><td>estimé</td><td class="d">0,73 million R$</td></tr>
      <tr><td>Montage : lancement et appareils</td><td>estimé</td><td class="d">0,44 million R$</td></tr>
      <tr><td>Infrastructure</td><td>estimé</td><td class="d">0,39 à 1,27 million R$</td></tr>
    </tbody>
  </table>
  <div class="total-ponte">
    <div class="lado"><b>3,9 à 4,7 millions R$</b><span>coût direct</span></div>
    <div class="centro"><div class="v">5 à 6 millions R$ · ≈ 5 mois</div><div class="r">le pont avec BDI de 30% (DNIT), 5,0 à 6,2 millions R$ ; durée estimée de 22 semaines</div></div>
    <div class="lado"><b>1 800 à 2 200 R$</b><span>par m² de tablier, avec BDI</span></div>
  </div>
  <div class="frase grande">C’est le capital qui permettrait à 2 ou 3 familles de 4 personnes de vivre de leurs rentes au niveau du DIEESE.</div>
  <p class="mini">Avec le BDI de 21% (TCU), 4,7 à 5,7 millions R$. Salaire minimum nécessaire (DIEESE, institut syndical brésilien, mai 2026) : 8 000 R$ par mois, 96 000 R$ par an ; avec un retrait réel de 4% par an, environ 2,4 millions R$ par famille. Estimés : volumes du Rendu 1 et prix SINAPI et SICRO, comme dans l’étude paramétrique.</p>
</div>

<!--
[Gustavo · 0:22 · cumul 6:44]

**Intervenant : Gustavo** · durée 0:22 · cumul 6:44

En additionnant les poutres principales calculées et le reste estimé, le pont coûte de 5 à 6 millions de reais avec le BDI du DNIT, entre 1 800 et 2 200 reais par mètre carré, pour environ 5 mois de chantier. Pour donner l’échelle : c’est le capital qui permettrait à deux ou trois familles de vivre de leurs rentes au niveau du DIEESE. Merci.

**Repère :** fin de la présentation. Après le « merci », avancez une fois : la diapositive de clôture reste affichée pendant les 3 minutes de questions. Les diapositives suivantes forment l’annexe, et c’est celui qui a présenté le sujet qui répond.
-->

---
layout: obrigado
title: Merci !
apoio: true
quem: Gustavo
---

<div class="obr-titulo">Merci !</div>
<div class="obr-nomes">Fabio Camargo Rodrigues · Gustavo Paixão Menezes · João Victor dos Santos Mendonça</div>

<!--
[Annexe · Gustavo]

**Diapositive de l’annexe** · répond : Gustavo

Clôture. Reste affichée pendant les questions : le pont en service, vu de la rive, avec le jour et la nuit qui passent et le trafic dans les deux sens. Pour répondre, allez directement à la diapositive d’appui du sujet.
-->

---
olho: Annexe
title: Supports de la présentation
apoio: true
quem: Gustavo
---

<div class="links">
  <a href="https://gustavopmenezes.github.io/pontes-set412-apresentacao/BRIEFING.pdf" target="_blank" rel="noopener"><span class="ic">📋</span><b>Briefing</b><em>une page : qui dit quoi et les questions probables</em></a>
  <a href="https://gustavopmenezes.github.io/pontes-set412-apresentacao/apresentacao-final-COM-NOTAS.pdf" target="_blank" rel="noopener"><span class="ic">🗣️</span><b>Textes oraux</b><em>les diapositives avec les notes de chacun</em></a>
  <a href="https://gustavopmenezes.github.io/pontes-set412-apresentacao/entrega4-rev3-pacote.pdf" target="_blank" rel="noopener"><span class="ic">📘</span><b>Rapport final</b><em>dossier du Rendu 4 corrigé, avec les Rendus 1 à 3</em></a>
  <a href="https://gustavopmenezes.github.io/pontes-set412-apresentacao/Entrega4-Folha-Detalhamento.pdf" target="_blank" rel="noopener"><span class="ic">📐</span><b>Plan de ferraillage (A1)</b><em>ferraillage de la poutre principale</em></a>
  <a href="https://gustavopmenezes.github.io/pontes-set412-apresentacao/Entrega4-Folha-Forma.pdf" target="_blank" rel="noopener"><span class="ic">📏</span><b>Plan de coffrage (A2)</b><em>coffrage de la poutre principale</em></a>
  <a href="https://gustavopmenezes.github.io/pontes-set412-apresentacao/apresentacao-final.pdf" target="_blank" rel="noopener"><span class="ic">🖨️</span><b>Diapositives en PDF</b><em>cette présentation</em></a>
  <a href="https://github.com/gustavopmenezes/pontes-set412-apresentacao" target="_blank" rel="noopener"><span class="ic">💻</span><b>Dépôt</b><em>le code des diapositives, des figures et du vérificateur de chiffres</em></a>
</div>

<!--
[Annexe · Gustavo]

**Diapositive de l’annexe** · répond : Gustavo

Liens vers les supports : briefing, textes oraux, rapport final, les deux plans, les diapositives en PDF et le dépôt. Ils s’ouvrent dans un nouvel onglet.
-->

---
olho: Annexe · 8 · Analyse critique
title: Pourquoi le coût par m² a un minimum à 23 m
apoio: true
quem: Gustavo
---

<div class="g" style="grid-template-rows: auto 360px auto; gap: 8px;">
  <div class="frase">Portée plus grande : poutre plus chère, mais moins de piles ; minimum viable à 23 m, 1 658&nbsp;R$ par m².</div>
  <div class="fig"><img src="/img/s-estudo-parcelas.png" alt="Coût direct par mètre carré décomposé en postes selon la portée, et selon la hauteur de poutre pour trois portées"></div>
  <div class="mini">À gauche, pour chaque portée, le cas le moins cher qui passe parmi les sections de l’étude ; infrastructure estimée. À droite, plein : viable ; vide : le gabarit n’est pas respecté. Portées : divisions des 92 m ; avec 46 m rien ne passe. Étude paramétrique.</div>
</div>

<!--
[Annexe · Gustavo]

**Diapositive de l’annexe** · répond : Gustavo

Le coût par mètre carré additionne trois postes. La superstructure devient plus chère quand la portée augmente, car la poutre franchit davantage. Le montage et l’infrastructure deviennent moins chers, car il y a moins de piles, de semelles et de pieux. La somme a un minimum, et le plus bas viable est le nôtre, 23 mètres, avec 1 658 reais par mètre carré. À droite, pour chacune des trois portées, une poutre plus haute coûte plus cher.
-->

---
olho: Annexe · Pour les questions
title: Contenu de l’annexe
apoio: true
quem: Gustavo
---

<div class="g" style="grid-template-columns: minmax(0,1.2fr) minmax(0,1fr); gap: 30px; align-content: center;">
  <div class="col">
    <div class="tit2">Ce qui suit</div>
    <ol style="font-size:19px;">
      <li>Tableau complet des 13 vérifications</li>
      <li>Fatigue des barres : les deux méthodes du Cours 8</li>
      <li>Pourquoi préfabriquée, en béton armé et en I</li>
      <li>Appareil en élastomère et effort horizontal</li>
      <li>L’acier au plus juste, palier par palier</li>
      <li>Existe-t-il une variante moins chère ?</li>
      <li>Et si la hauteur changeait ? (carte portée × hauteur)</li>
      <li>Phases du chantier sur le modèle 3D</li>
      <li>Arrêt des barres et recouvrements, pas à pas</li>
      <li>Rapport et plans, avec zoom</li>
    </ol>
  </div>
  <div class="col">
    <div class="tit2">Mode d’emploi</div>
    <p style="font-size:20px;">L’annexe est hors des 7 minutes et sert aux 3 minutes de questions : celui qui a présenté le sujet va directement à la diapositive.</p>
  </div>
</div>

<!--
[Annexe · Gustavo]

**Diapositive de l’annexe** · répond : Gustavo

Sommaire de l’annexe. N’avancez ici que si la question l’exige.
-->

---
olho: Annexe · 5 · Résultats des vérifications
title: Vérifications de L1 · Tableau 19 de la note de calculs
apoio: true
quem: João Victor
---

<div class="g">
  <div>
    <table class="tab gr">
      <thead><tr><th>Vérification</th><th>Section</th><th class="d">Sollicitation</th><th class="d">Limite</th><th class="d">Rapport</th><th style="width:110px;"></th></tr></thead>
      <tbody>
        <tr><td>Flexion à l’ELU</td><td>mi-travée</td><td class="d">81,3 cm²</td><td class="d">88,4 cm²</td><td class="d">0,92</td><td><div class="barra"><i style="width:92%"></i></div></td></tr>
        <tr><td>Couverture du diagramme décalé</td><td>à 7,2 m de l’appui</td><td class="d">76,4 cm²</td><td class="d">78,5 cm²</td><td class="d">0,97</td><td><div class="barra"><i style="width:97%"></i></div></td></tr>
        <tr><td>Bielle comprimée</td><td>P2</td><td class="d">1 401 kN</td><td class="d">2 718 kN</td><td class="d">0,52</td><td><div class="barra"><i style="width:52%"></i></div></td></tr>
        <tr class="gov"><td>Cadres (ELU et fatigue)</td><td>19,55 m</td><td class="d">12,4 cm²/m</td><td class="d">12,6 cm²/m</td><td class="d">0,99</td><td><div class="barra"><i style="width:99%"></i></div></td></tr>
        <tr class="gov"><td>Fatigue des cadres</td><td>19,55 m</td><td class="d">84,2 MPa</td><td class="d">85 MPa</td><td class="d">0,99</td><td><div class="barra"><i style="width:99%"></i></div></td></tr>
        <tr><td>Fatigue des barres longitudinales</td><td>18 m</td><td class="d">67,4 MPa</td><td class="d">175 MPa</td><td class="d">0,39</td><td><div class="barra"><i style="width:39%"></i></div></td></tr>
        <tr><td>Fatigue du béton</td><td>mi-travée</td><td class="d">4,14 MPa</td><td class="d">12,9 MPa</td><td class="d">0,32</td><td><div class="barra"><i style="width:32%"></i></div></td></tr>
        <tr><td>Ouverture des fissures</td><td>18 m</td><td class="d">0,146 mm</td><td class="d">0,3 mm</td><td class="d">0,49</td><td><div class="barra"><i style="width:49%"></i></div></td></tr>
        <tr><td>Ouverture des fissures en peau</td><td>mi-travée</td><td class="d">0,057 mm</td><td class="d">0,3 mm</td><td class="d">0,19</td><td><div class="barra"><i style="width:19%"></i></div></td></tr>
        <tr><td>Liaison table-âme (bielle)</td><td>P2</td><td class="d">1,87 MPa</td><td class="d">6,48 MPa</td><td class="d">0,29</td><td><div class="barra"><i style="width:29%"></i></div></td></tr>
        <tr><td>Ancrage sur appui</td><td>P2</td><td class="d">33,0 cm</td><td class="d">35,0 cm</td><td class="d">0,94</td><td><div class="barra"><i style="width:94%"></i></div></td></tr>
        <tr><td>Recouvrements dans une même section</td><td>4,6 à 5,9 m</td><td class="d">36%</td><td class="d">50%</td><td class="d">0,71</td><td><div class="barra"><i style="width:71%"></i></div></td></tr>
        <tr><td>Armatures transversales de la table</td><td>encorbellement</td><td class="d">2,9 cm²/m</td><td class="d">3,35 cm²/m</td><td class="d">0,87</td><td><div class="barra"><i style="width:87%"></i></div></td></tr>
      </tbody>
    </table>
  </div>
</div>

<!--
[Annexe · João Victor]

**Diapositive de l’annexe** · répond : João Victor

Si l’on demande une vérification qui n’est pas sur la diapositive 6, elle est ici, avec la section et le rapport entre la sollicitation et la limite. Les deux lignes en gras sont les plus serrées : les cadres près de P2, avec un rapport de 0,99.
-->

---
olho: Annexe · 5 · Fatigue des barres de flexion
title: Fatigue des barres par les deux méthodes du Cours 8
apoio: true
quem: João Victor
---

<div class="g" style="grid-template-rows: auto auto; align-content: center; gap: 12px;">
  <div class="g" style="grid-template-columns: minmax(0,1fr) minmax(0,1fr); gap: 28px;">
    <div class="col">
      <div class="tit2">1 · Simplifiée (Cours 8, diapositives 20 à 22)</div>
      <p class="fx"><K f="\Delta\sigma_s = \dfrac{\Delta M}{z\,A_s} \qquad z \approx d - \dfrac{h_f}{2}" /></p>
      <p class="fx"><K f="\dfrac{925{,}8 \cdot 100}{198{,}7 \cdot 68{,}7} \cdot 10 = 67{,}8\ \text{MPa}" /></p>
      <div class="nums" style="grid-template-columns: 1fr 1fr;">
        <div class="n"><div class="v">67,8 <small>MPa</small></div><div class="r">dans la section à 18,00 m</div></div>
        <div class="n"><div class="v">61%</div><div class="r">de marge pour 175 MPa</div></div>
      </div>
    </div>
    <div class="col">
      <div class="tit2">2 · Stade II (exercice du cours et note de calculs)</div>
      <p class="fx"><K f="\Delta\sigma_s = \alpha_e\,\dfrac{\Delta M\,(d - x_2)}{I_2} \qquad \alpha_e = 10" /></p>
      <p class="fx"><K f="212{,}7 - 145{,}3 = 67{,}4\ \text{MPa} \qquad x_2 = 36{,}3\ \text{cm}" /></p>
      <div class="nums" style="grid-template-columns: 1fr 1fr;">
        <div class="n"><div class="v">67,4 <small>MPa</small></div><div class="r">dans la section à 18,00 m</div></div>
        <div class="n"><div class="v">61%</div><div class="r">de marge pour 175 MPa</div></div>
      </div>
    </div>
  </div>
  <div class="mini">Mêmes données dans les deux : <K f="\Delta M" /> de 925,8 kN·m, 14 Ø 25 ancrées (68,7 cm²) et hauteur utile de 211 cm. Pour les barres déviées des recouvrements, la limite est de 95 MPa, et la marge est de 29%. À mi-travée, les deux donnent 62,3 MPa.</div>
</div>

<!--
[Annexe · João Victor]

**Diapositive de l’annexe** · répond : João Victor

Le Cours 8 présente deux méthodes pour la contrainte dans les barres. La simplifiée utilise le bras de levier approché, la hauteur utile moins la moitié de la dalle, et donne 67,8 mégapascals. La complète calcule l’axe neutre et l’inertie au stade 2 et donne 67,4. L’écart est faible, et les deux passent avec 61% de marge pour la limite de 175. Pour les barres déviées des recouvrements, la limite est de 95, et il reste encore 29%.
-->

---
olho: Annexe · 2 · Section et système structurel
title: Pourquoi des poutres principales en I préfabriquées
apoio: true
quem: Fabio
---

<div class="g" style="grid-template-columns: minmax(0,1fr) minmax(0,1fr); gap: 28px; align-content: center;">
  <div class="col">
    <div class="tit2">Ce que disent les rendus</div>
    <ul>
      <li><b>Préfabriquée :</b> la vallée est inondée en crue ; la poutre est posée par poutre de lancement, sans étaiement ni grue sous la travée, et toutes ont la même longueur.</li>
      <li><b>Béton armé :</b> c’est ce que demande le projet. Avec 23 m de portée, L/h = 11,8, dans la plage de 10 à 15 du Cours 1.</li>
      <li><b>Section en I :</b> économise du béton dans une poutre haute et loge les barres dans le talon ; la table de 100 cm reçoit la prédalle.</li>
    </ul>
  </div>
  <div class="col">
    <div class="tit2">Autres solutions, selon la littérature</div>
    <ul>
      <li><b>Précontrainte :</b> le tableau d’élancement de la conception donne 15 à 20 pour un pont routier précontraint, c’est-à-dire une poutre plus basse pour la même portée.</li>
      <li>Pour des poutres principales précontraintes de 20 m, la note de calculs cite des ratios d’armatures passives de 80 à 130 kg/m³ ; L1, en béton armé, a 173,6 kg/m³, sans la marge de 15%.</li>
    </ul>
  </div>
</div>

<!--
[Annexe · Fabio]

**Diapositive de l’annexe** · répond : Fabio

La poutre principale est préfabriquée en béton armé, non précontrainte. Préfabriquée parce que la vallée est inondée et que la poutre est posée par poutre de lancement, sans étaiement. En béton armé parce que c’est ce que demande le projet, et la portée de 23 mètres entre dans la plage d’élancement du béton armé. Section en I pour économiser du béton et loger les barres dans le talon. Selon la littérature, la poutre précontrainte serait plus basse et demanderait moins d’armatures passives.
-->

---
olho: Annexe · Appareil d’appui
title: Appareil d’appui de 30 × 30 cm
apoio: true
quem: Fabio
---

<div class="g" style="grid-template-rows: 216px auto; align-content: center; gap: 10px;">
  <div class="g" style="grid-template-columns: 360px minmax(0,1fr); gap: 20px;">
    <div class="fig"><img src="/img/s-e4-apoio.png" alt="About de la poutre principale sur l’appareil d’appui de P2"></div>
    <div class="col">
      <div class="aviso" style="margin-top:0;"><b>Actions horizontales</b> selon la méthode des Cours 12 et 13.</div>
      <div class="mini"><b>Hypothèses adoptées, comme en cours :</b> 3,6 cm d’élastomère dans les 5 cm de l’appareil ; module de 1 MPa ; contrainte admissible de 11 MPa ; variation de température de 15 °C. Limite de 0,5 appliquée à la distorsion totale, du côté de la sécurité.</div>
    </div>
  </div>
  <table class="tab fm">
    <thead><tr><th>Grandeur</th><th>Formule</th><th class="d">Valeur</th><th class="d">Limite</th><th class="d">Marge</th></tr></thead>
    <tbody>
      <tr><td>Réaction maximale</td><td><K f="N_{\text{max}} = V_g + \varphi\,V_q" /></td><td class="d">984,8 kN</td><td class="d"></td><td class="d"></td></tr>
      <tr class="gov"><td>Compression moyenne</td><td><K f="\sigma = N_{\text{max}}/(a\,b)" /></td><td class="d">10,9 MPa</td><td class="d">11 MPa</td><td class="d">0,5%</td></tr>
      <tr><td>Déplacement lent</td><td><K f="a_{H1} = (\alpha\,\Delta T + \varepsilon_{cs})\,x" /></td><td class="d">0,62 cm</td><td class="d"></td><td class="d"></td></tr>
      <tr><td>Freinage par appareil</td><td><K f="R_i = F\,k_i/\textstyle\sum k_i" /></td><td class="d">8,9 kN</td><td class="d"></td><td class="d"></td></tr>
      <tr><td>Température et retrait par appareil</td><td><K f="R = k_n\,a_{H1}" /></td><td class="d">15,5 kN</td><td class="d"></td><td class="d"></td></tr>
      <tr><td>Distorsion totale</td><td><K f="\tan\gamma = (a_{H1} + \delta_{fren})/h" /></td><td class="d">0,27</td><td class="d">0,5</td><td class="d">46%</td></tr>
    </tbody>
  </table>
</div>

<!--
[Annexe · Fabio]

**Diapositive de l’annexe** · répond : Fabio

Les actions horizontales suivent la méthode du Cours 13. L’appareil de 30 par 30 reçoit 985 kilonewtons de la poutre la plus chargée, ce qui donne 10,9 mégapascals, à la limite des 11 de l’exercice du cours. À l’horizontale, température et retrait donnent 15,5 kilonewtons par appareil en E1 et le freinage 8,9, et la distorsion reste à 0,27 pour une limite de 0,5. La compression est la vérification la plus serrée de l’appareil.
-->

---
olho: Annexe · 8 · L’acier au plus juste
title: Consommation et coût avec moins d’acier
apoio: true
quem: Gustavo
---

<div class="g" style="grid-template-rows: auto auto; align-content: center; gap: 10px;">
  <table class="tab deg">
    <thead><tr><th>Palier, cumulé</th><th class="d">kg/m³</th><th class="d">Coût direct</th><th class="d">Avec BDI</th><th class="d">Gain</th><th>Contrepartie</th></tr></thead>
    <tbody>
      <tr class="gov"><td>Point de départ de l’étude</td><td class="d">175,0</td><td class="d">45 400 R$</td><td class="d">59 100 R$</td><td class="d"></td><td></td></tr>
      <tr><td>Sans la 18e barre (220 R$ de moins)</td><td class="d">173,6</td><td class="d">45 200 R$</td><td class="d">58 800 R$</td><td class="d">0,5%</td><td>lit avec une barre d’un seul côté</td></tr>
      <tr><td>et avec 45 cm d’ancrage</td><td class="d">172,5</td><td class="d">45 100 R$</td><td class="d">58 600 R$</td><td class="d">0,8%</td><td>appareil plus loin de l’about</td></tr>
      <tr><td>et cadres plus ajustés</td><td class="d">172,0</td><td class="d">45 000 R$</td><td class="d">58 500 R$</td><td class="d">1,0%</td><td>plus de zones de cadres</td></tr>
      <tr><td>et CIA de 1,0 sur la poutre</td><td class="d">166,3</td><td class="d">44 000 R$</td><td class="d">57 200 R$</td><td class="d">3,2%</td><td>refaire le plan de recouvrements</td></tr>
      <tr><td>Plafond théorique</td><td class="d">146,0</td><td class="d">40 600 R$</td><td class="d">52 800 R$</td><td class="d">10,6%</td><td>sans diamètres ni espacements commerciaux</td></tr>
    </tbody>
  </table>
  <ul>
    <li>Coût direct par poutre principale ; BDI de 30% (DNIT, ouvrages d’art). Minimums réglementaires et marge de 15% conservés à tous les paliers.</li>
    <li>Le plafond théorique prend des armatures égales au nécessaire dans chaque section, sans barres ni espacements commerciaux.</li>
    <li>Valeurs de l’étude paramétrique. Le projet final a 189 kg/m³ et coûte 48 000 R$, ou 62 000 R$ avec BDI.</li>
  </ul>
</div>

<!--
[Annexe · Gustavo]

**Diapositive de l’annexe** · répond : Gustavo

Voici le calcul de la cascade, fait dans l’étude paramétrique. Sans la barre de symétrie, le coût baisse de 0,5% ; avec 45 centimètres d’ancrage, de 0,8% ; avec des cadres plus ajustés, de 1,0%. Avec un CIA de 1,0 sur la poutre, on arrive à 3,2%, en refaisant le plan de recouvrements ; dans le projet, le joint de P2 maintient le CIA. Le plafond théorique, de 10,6%, prend des armatures exactement égales au nécessaire.
-->

---
olho: Annexe · 8 · Analyse critique
title: Coût de la superstructure et du pont entier
apoio: true
quem: Gustavo
---

<div class="g" style="grid-template-rows: auto auto; align-content: center; gap: 10px;">
  <table class="tab">
    <thead><tr><th>Variante de l’étude</th><th class="d">Superstructure</th><th class="d">Pont entier</th><th>Ce que l’on perd</th></tr></thead>
    <tbody>
      <tr><td>Même portée, poutre de 1,50 m et talon plus grand</td><td class="d">−47 000 R$ (−3,2%)</td><td class="d">−39 000 R$ (−1,7%)</td><td>demande des cadres Ø 12,5 mm, hors de la règle adoptée</td></tr>
      <tr><td>Cinq travées de 18,4 m</td><td class="d">−117 000 R$ (−8,1%)</td><td class="d">+10 000 à +175 000 R$</td><td>une file de piles en plus, et 2 dans l’eau</td></tr>
      <tr><td>Six travées de 15,3 m</td><td class="d">−200 000 R$ (−13,8%)</td><td class="d">+50 000 à +364 000 R$</td><td>deux files de piles en plus, et 1 dans l’eau</td></tr>
    </tbody>
  </table>
  <ul>
    <li>Écarts de coût direct, pour un tablier, par rapport au projet adopté, dans l’étude paramétrique.</li>
    <li>Pour le pont entier, la fourchette va de l’infrastructure en béton seul à l’infrastructure avec coffrage et acier, estimée d’après les volumes de la conception.</li>
    <li>Quatre travées de 23 m est la seule division avec toutes les piles au sec. Au-delà de 1,95 m de poutre, le gabarit de 3,0 m en crue n’est pas respecté.</li>
  </ul>
</div>

<!--
[Annexe · Gustavo]

**Diapositive de l’annexe** · répond : Gustavo

L’étude reprend les vérifications du Rendu 4 pour d’autres portées, hauteurs et sections. Seule la superstructure devient moins chère avec des portées plus courtes, mais pas le pont entier, car chaque travée supplémentaire ajoute une file de piles, et certaines tombent dans l’eau. À portée égale, une poutre de 1,5 mètre avec un talon plus grand économiserait 1,7% sur le pont, mais demande des cadres de 12,5, hors de la règle que nous avons adoptée. L’infrastructure est estimée d’après les volumes de la conception.
-->

---
olho: Annexe · 8 · Étude paramétrique
title: Influence de la hauteur de poutre sur le coût
apoio: true
quem: Gustavo
---

<div class="g" style="grid-template-rows: 400px auto; align-content: center; gap: 6px;">
  <div class="fig grafico-entrada"><img src="/img/s-estudo-mapa.png" alt="Carte du coût du pont par mètre carré, selon la portée et la hauteur de la poutre principale"></div>
  <div>R$ par m² de pont. <b>Blanc :</b> passe. <b>Gris :</b> le gabarit de 3,0 m n’est pas respecté. <b>Hachuré :</b> ne passe pas. <b>Bord épais :</b> la solution adoptée, avec une portée de 23 m. Étude paramétrique.</div>
</div>

<!--
[Annexe · Gustavo]

**Diapositive de l’annexe** · répond : Gustavo

Chaque case de la carte est une combinaison de portée et de hauteur, avec six poutres principales et la section du rendu. En blanc, celles qui passent les vérifications et respectent le gabarit de 3 mètres en crue. Pour la portée de 23 mètres, seule la hauteur adoptée est en blanc : en dessous, les barres ne tiennent pas ou les cadres ne suffisent pas, et au-dessus le gabarit n’est pas respecté.
-->

---
olho: Annexe · 3 · Méthode de construction
title: Phases du chantier en 3D
apoio: true
quem: Fabio
---

<div class="g">
  <div class="fig3d"><Ponte3D etapas /></div>
</div>

<!--
[Annexe · Fabio]

**Diapositive de l’annexe** · répond : Fabio

Le modèle monte l’ouvrage dans l’ordre de la note de calculs : fondations, piles et chevêtres, remblai de E1, lancement des poutres principales travée par travée, entretoises, prédalles et béton coulé en place, remblai de E2 et revêtement. Dans le PDF n’apparaît que l’ouvrage terminé. Les poutres sont posées par la poutre de lancement depuis E1.
-->

---
olho: Annexe · 6 · Plans d’exécution
title: Arrêt des barres et recouvrements
apoio: true
quem: João Victor
---

<div class="g" style="grid-template-columns: 430px minmax(0,1fr); gap: 18px;">
  <div class="fig"><img src="/img/s-e4-escalonamento.png" alt="Diagramme décalé de la demi-poutre déterminante avec les barres de 25 mm"></div>
  <ol class="didatico">
    <li><b>Nécessaire</b> (pointillés) : les armatures que le moment demande dans chaque section. <b>Décalée</b> (rouge) : la même courbe décalée vers l’appui de <i>a</i>ℓ = 1,53 m près de P2 et 1,62 m près de P1 ; on retient l’enveloppe des deux moitiés. <b>Disponible</b> (noire) : les paliers des barres existantes.</li>
    <li>Chaque <b>bande du bas</b> est un groupe de Ø 25, mesuré depuis l’axe de l’appui : 10 filantes d’un bout à l’autre et des paires de 19,9, 17,9, 13,4 et 8,6 m, qui commencent à 1,55, 2,55, 4,80 et 7,20 m.</li>
    <li><b>Pourquoi là :</b> l’extrémité de chaque paire est à ℓb = 69 cm au-delà du point B, où les barres restantes suffisent, arrondie à 5 cm du côté de l’appui.</li>
    <li><b>La vérification :</b> le palier de la disponible reste toujours au-dessus de la décalée ; la plus petite marge est de 2,2 cm², à 7,2 m.</li>
    <li><b>Recouvrements :</b> ℓ0t = 125 cm, alternés entre barres voisines, jusqu’à 36% des barres par section (limite 50%).</li>
  </ol>
</div>

<!--
[Annexe · João Victor]

**Diapositive de l’annexe** · répond : João Victor

Pour qui répond sur ce diagramme : la ligne rouge est l’armature nécessaire décalée de 1,53 mètre vers l’appui, et la noire, celle qui existe. Chaque paire de barres s’arrête 69 centimètres au-delà du point où les restantes suffisent, et la noire ne croise jamais la rouge : la plus petite marge est de 2,2 centimètres carrés, à 7,2 mètres. Les recouvrements font 125 centimètres, avec jusqu’à 36% des barres par section.
-->

---
olho: Annexe · Documents
title: Rapport et plans
apoio: true
quem: João Victor
---

<VisorPdf:docs="[{ nome: 'Folha de detalhamento (A1)', arquivo: 'Entrega4-Folha-Detalhamento.pdf' }, { nome: 'Folha de forma (A2)', arquivo: 'Entrega4-Folha-Forma.pdf' }, { nome: 'Relatório (pacote)', arquivo: 'entrega4-rev3-pacote.pdf' }]" />

<!--
[Annexe · João Victor]

**Diapositive de l’annexe** · répond : João Victor

Les deux plans et le rapport, pour montrer des détails pendant les questions : molette de la souris ou pincement pour zoomer, glisser pour déplacer, flèches de la barre pour changer de page.
-->
