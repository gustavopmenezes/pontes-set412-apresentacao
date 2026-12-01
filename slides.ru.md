---
theme: none
title: Железобетонные мосты · Профиль 4 / Сечение E0
titleTemplate: "%s"
info: Итоговая презентация практической работы по SET 412 «Железобетонные мосты» (EESC-USP, 2026/2). Группа Fabio, Gustavo и João Victor.
author: Fabio Camargo Rodrigues, Gustavo Paixão Menezes e João Victor dos Santos Mendonça
favicon: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%231f2a37'/%3E%3Cpath d='M8 26h48M14 26v22M32 26v22M50 26v22' fill='none' stroke='%23faf9f6' stroke-width='5' stroke-linecap='round'/%3E%3C/svg%3E"
lang: ru
seoMeta:
  ogTitle: Железобетонные мосты · Профиль 4 / Сечение E0
  ogDescription: "Итоговая презентация по SET 412 (EESC-USP, 2026/2): мост длиной 92 m из 4 пролётов по 23 m, сборные железобетонные балки."
  ogImage: https://gustavopmenezes.github.io/pontes-set412-apresentacao/og.jpg
  ogUrl: https://gustavopmenezes.github.io/pontes-set412-apresentacao/ru/
  twitterCard: summary_large_image
  twitterImage: https://gustavopmenezes.github.io/pontes-set412-apresentacao/og.jpg
htmlAttrs:
  lang: ru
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
olho: SET 412 Железобетонные мосты · EESC-USP · 2026/2 · Профиль 4, Сечение E0
titulo: Автодорожный мост из сборных железобетонных балок
quem: Fabio
tempo: 12
---

<div class="capa-linha">
  <div class="capa-nums"><b>92 m</b> в 4 пролётах по 23 m · 6 двутавровых балок на пролётное строение · железобетон</div>
  <div class="capa-nomes">Fabio Camargo Rodrigues · Gustavo Paixão Menezes · João Victor dos Santos Mendonça</div>
</div>

<!--
[Fabio · 0:12 · всего 0:12]

**Говорит: Fabio** · время 0:12 · всего 0:12

Добрый день. Мы Fabio, Gustavo и João Victor. Наш проект: железобетонный мост длиной 92 метра на Профиле 4.

**Переход:** продолжает Fabio. На словах «на Профиле 4» переключите на вступление.
-->

---
olho: 1 · Исходные данные
title: От дороги к мосту
titulos: ["Сечение E0", "Сечение E0", "Профиль 4"]
quem: Fabio
tempo: 46
clicks: 6
mostrar: "сечение, пролётные строения, профиль, паводок, устои и пролёты; на последнем клике камера поворачивается и появляется движение"
---

<div class="g" style="grid-template-rows: minmax(0,1fr); align-items: center;">
  <div style="width:920px; height:400px;"><Abertura /></div>
</div>

<!--
[Fabio · 0:46 · всего 0:58]

**Говорит: Fabio** · время 0:46 · всего 0:58

Мы получили сечение E0: три полосы движения и две обочины, 15,15 метра на пролётное строение. [клик] Это два парных пролётных строения, по одному на каждое направление: 30,40 метра. [клик] По Профилю 4 мы увидели, где дорога пересекает долину. [клик] В паводок вода поднимается с 4,65 до 8,87 и покрывает 82 метра. [клик] Устои стоят на пикетах 0 и 92, на сухом месте. [клик] Четыре равных пролёта по 23 метра: одна длина балки и опоры на сухом месте. [клик] Камера поворачивается, и появляется движение в обоих направлениях.

**Переход:** продолжает Fabio. Шесть кликов, по одному на каждую отметку. На последнем шаге дайте камере закончить поворот и покажите машины, прежде чем переходить к разнесённому виду.
-->

---
olho: 2 · Концепция
title: Перекрывая пролёт
quem: Fabio
tempo: 8
mostrar: "мимоходом: продольный разрез и сечение, с четырьмя числами концепции"
---

<div class="g s3" style="grid-template-columns: 540px minmax(0,1fr); grid-template-rows: minmax(0,1fr) minmax(0,1fr); gap: 6px 18px;">
  <div class="fig"><img src="/img/s3-longitudinal.png" alt="Вид моста сбоку на Профиле 4, с пролётами и деформационными швами"></div>
  <div class="nums" style="grid-row: 1 / span 2; grid-column: 2; grid-template-columns: 1fr; align-content: space-between; gap: 7px;">
    <div class="n"><div class="v">4 × 23 = 92 m</div><div class="r">опоры на сухом месте, одна балка; балочная схема, так как сплошная плита перекрывает лишь до 20 m (Leonhardt, с. 72)</div></div>
    <div class="n"><div class="v">высота 1,95 m</div><div class="r">L/h = 11,8: диапазон от 10 до 15 (Лекция 1; пособие, табл. 4.2)</div></div>
    <div class="n"><div class="v">6 с шагом 2,83 m</div><div class="r">стенка 20 cm; Leonhardt: от 2 до 3,5 m и стенка от 16 до 20 cm (цит. по El Debs и Takeya, с. 79)</div></div>
    <div class="n"><div class="v">3 диафрагмы</div><div class="r">на пролёт: на опорах и в середине пролёта</div></div>
    <div class="n"><div class="v">швы в E1, P2, E2</div><div class="r">плита неразрезная над P1 и P3; балки разрезные</div></div>
  </div>
  <div class="fig"><img src="/img/s3-secao.png" alt="Поперечный разрез пролётного строения в середине пролёта"></div>
</div>

<!--
[Fabio · 0:08 · всего 1:06]

**Говорит: Fabio** · время 0:08 · всего 1:06

Переходный слайд. Кратко: четыре пролёта по 23 метра, балки высотой 1,95 метра, по шесть на пролётное строение.

**Переход:** продолжает Fabio. Переходный слайд: покажите и идите дальше. На словах «по шесть на пролётное строение» переключите на элементы.
-->

---
olho: 2 · Сечение и конструктивная схема
title: Элементы пролёта
quem: Fabio
tempo: 28
clicks: 1
anim: 12
mostrar: "карточки элементов и проезжающий TB-450; на клике элементы расходятся, со скобками пролётного и нижнего строения"
---

<div class="g s3" style="grid-template-columns: 350px 34px minmax(0,1fr); gap: 8px;">
  <div class="cartoes-pecas">
    <div class="grupo">
      <div class="cp"><div class="v">25 cm</div><div class="r">плита: плита-опалубка 6 + монолитный слой 19</div></div>
      <div class="cp"><div class="v">6 × I</div><div class="r">L1–L6 с шагом 2,83 m; h 1,95 m</div></div>
      <div class="cp"><div class="v">3 × 40 × 170</div><div class="r">диафрагмы на пролёт (cm)</div></div>
      <div class="cp"><div class="v">4 cm</div><div class="r">швы в E1, P2 и E2</div></div>
    </div>
    <div class="grupo">
      <div class="cp"><div class="v">30 × 30 cm</div><div class="r">неопреновые опорные части</div></div>
      <div class="cp"><div class="v">100 × 160</div><div class="r">ригели (cm)</div></div>
      <div class="cp"><div class="v">Ø 100 / Ø 80</div><div class="r">колонны и сваи (cm)</div></div>
      <div class="cp tb"><div class="v">TB-450</div><div class="r">6 колёс по 75 kN на 6,0 × 3,0 m, + 5 kN/m²</div></div>
    </div>
  </div>
  <div class="chaves" v-click="1">
    <div class="chave" style="flex: 0 0 41%;"><span>пролётное строение</span></div>
    <div class="chave" style="flex: 0 0 52%;"><span>опорные части и нижнее строение</span></div>
  </div>
  <div style="width:100%; height:100%; min-height:0;"><Ponte3D explodida /></div>
</div>

<!--
[Fabio · 0:28 · всего 1:34]

**Говорит: Fabio** · время 0:28 · всего 1:34

В пролёте плита толщиной 25 сантиметров лежит на шести двутавровых главных балках с шагом 2,83 метра, высотой 1,95. Сверху проезжает TB-450. [клик] Выше опорных частей находится пролётное строение; ниже ригели, колонны, ростверки и сваи. Плита неразрезная над P1 и P3, швы только на устоях и на P2.

**Переход:** продолжает Fabio. Один клик, он разводит элементы. На словах «на устоях и на P2» переключите на метод строительства.
-->

---
olho: 3 · Этапы строительства
title: Метод строительства
quem: Fabio
tempo: 32
anim: 33
mostrar: "циклический монтаж; карточки следуют за этапом; тёплым тоном сборные элементы, холодным монолитные"
---

<MetodoConstrutivo />

<!--
[Fabio · 0:32 · всего 2:06]

**Говорит: Fabio** · время 0:32 · всего 2:06

Тёплым тоном показаны сборные элементы: главные балки по 437 килоньютонов приходят готовыми, и монтажная ферма длиной 48 метров устанавливает их пролёт за пролётом. Холодным тоном монолит, который растёт в опалубке. Балки опираются на неопрен 30 на 30 на 5 сантиметров, на подферменниках. Мы оценили срок в 22 недели, с испытанием нагрузкой в конце. João Victor покажет нагрузки.

**Переход:** передаёт слово João Victor. Услышав «покажет нагрузки», João Victor переключает слайд и начинает.
-->

---
olho: 4 · Расчётная нагрузка и огибающие
title: Нагрузки и усилия в L1
quem: João Victor
tempo: 40
clicks: 2
anim: 3
mostrar: "расчёт постоянной нагрузки; на 1-м клике TB-450 на проезжей части (план и вид) и схема нагрузки; на 2-м строятся огибающие"
---

<div class="s5">
  <div v-click-hide="1" class="s5-a col" style="justify-content: space-evenly; align-items: center;">
    <div class="tit2">Постоянная нагрузка на главную балку (пролётное строение, делённое на 6 балок)</div>
    <table class="tab cargas grande">
      <tbody>
        <tr><td>балка</td><td><K f="0{,}762 \times 25" /></td><td class="d">19,1 kN/m</td></tr>
        <tr><td>плита 25 cm</td><td><K f="0{,}25 \times 15{,}15 \times 25 \div 6" /></td><td class="d">15,8 kN/m</td></tr>
        <tr><td>ограждения, асфальтобетон и доп. слой покрытия</td><td><K f="(10{,}72 + 10{,}33 + 28{,}70) \div 6" /></td><td class="d">8,3 kN/m</td></tr>
        <tr class="gov"><td>g, распределённая нагрузка</td><td><K f="258{,}74 \div 6" /></td><td class="d">43,1 kN/m</td></tr>
        <tr><td>средняя диафрагма, сосредоточенная</td><td><K f="2{,}63 \times 1{,}70 \times 0{,}40 \times 25 \div 2" /></td><td class="d">22,4 kN</td></tr>
      </tbody>
    </table>
  </div>
  <div v-click="[1, 2]" class="s5-b g" style="grid-template-columns: 509px 380px; justify-content: space-between;">
    <div class="col" style="justify-content: center;"><img src="/img/s-tb450-planta.png" style="width: 509px;" alt="План пролётного строения с 3 полосами, обочинами и TB-450 у ограждения со стороны L1, с размерами нагрузки"></div>
    <div class="col" style="justify-content: space-between;">
      <img src="/img/s-tb450-vista.png" style="width: 380px;" alt="Вид сбоку на TB-450 с 3 осями через 1,5 m и равномерной нагрузкой">
      <img src="/img/s-e2-trem-tipo.png" style="width: 380px;" alt="Полная и упрощённая схема нагрузки на главную балку L1">
      <div class="mini">1-е колесо в 0,50 m от ограждения: <K f="Q = 75\,(0{,}504 + 0{,}403)\,\varphi = 68{,}0\,\varphi" /> kN на ось</div>
    </div>
  </div>
  <div v-click="2" class="s5-env">
    <div class="g" style="grid-template-columns: 450px 450px; justify-content: space-between; align-items: center;">
      <div class="env"><img src="/img/s-e3-envM-base.png" alt="Огибающая изгибающих моментов L1"><img class="linhas" src="/img/s-e3-envM-linhas.png" alt=""></div>
      <div class="env"><img src="/img/s-e3-envV-base.png" alt="Огибающая поперечных сил L1"><img class="linhas" src="/img/s-e3-envV-linhas.png" alt=""></div>
    </div>
    <div class="nums" style="grid-template-columns: repeat(4, 1fr);">
      <div class="n"><div class="v">1,23</div><div class="r">динамический коэф. <K f="\varphi" /> в пролёте</div></div>
      <div class="n"><div class="v">1,53</div><div class="r">с CIA, у P2</div></div>
      <div class="n"><div class="v">7 282 <small>kN·m</small></div><div class="r">расчётное, в пролёте</div></div>
      <div class="n"><div class="v">1 401 <small>kN</small></div><div class="r">расчётное, на P2</div></div>
    </div>
    <p class="mini">Серая полоса: на 5 m у шва P2 вводится CIA (дополнительный коэффициент динамичности) = 1,25; при x = 18 m коэффициент <K f="\varphi" /> растёт с 1,23 до 1,53, а <K f="M_d" /> скачком растёт с 4 917 до 5 473 kN·m. Графики: нормативные огибающие, <K f="g + \varphi\,q" />.</p>
  </div>
</div>

<!--
[João Victor · 0:40 · всего 2:46]

**Говорит: João Victor** · время 0:40 · всего 2:46

Постоянная нагрузка на одну главную балку составляет 43,1 килоньютона на метр, плюс 22,4 от диафрагмы. [клик] Сильнее всего L1 нагружает TB-450, прижатый к ограждению: 68 φ на ось. [клик] Скачок на 18 метрах вызван CIA, с 1,23 до 1,53. В пролёте расчётный момент 7 282 килоньютон-метра; на P2 поперечная сила 1 401.

**Переход:** продолжает João Victor. Два клика. На словах «1 401» переключите на таблицу проверок.
-->

---
olho: 5 · Результаты проверок
title: Усталость хомутов даёт наименьший запас
quem: João Victor
tempo: 30
mostrar: "столбец формул и столбец запаса; две строки усталости стержней; в конце выделенная строка хомутов"
---

<div class="g" style="grid-template-rows: auto auto; align-content: center; gap: 10px;">
  <table class="tab fm">
    <thead><tr><th>Проверка главной балки L1</th><th>Применённая формула</th><th class="d">Значение</th><th class="d">Предел</th><th class="d">Запас</th><th style="width:64px;">Загр.</th></tr></thead>
    <tbody>
      <tr><td>Прочность на изгиб</td><td><K f="A_s = M_d/(f_{yd}\,z)" /></td><td class="d">81,3 cm²</td><td class="d">88,4 cm²</td><td class="d">8%</td><td><div class="barra"><i style="width:92%"></i></div></td></tr>
      <tr><td>Сжатая полоса</td><td><K f="V_{Rd2} = 0{,}27\,\alpha_{v2}\,f_{cd}\,b_w\,d" /></td><td class="d">1 401 kN</td><td class="d">2 718 kN</td><td class="d">48%</td><td><div class="barra"><i style="width:52%"></i></div></td></tr>
      <tr><td>Хомуты, прочность, у P2</td><td><K f="A_{sw}/s = (V_d - V_{c0})/(0{,}9\,d\,f_{ywd})" /></td><td class="d">11,7 cm²/m</td><td class="d">15,7 cm²/m</td><td class="d">26%</td><td><div class="barra"><i style="width:74%"></i></div></td></tr>
      <tr><td>Усталость стержней, Лекция 8</td><td><K f="\Delta\sigma_s = \Delta M/(z\,A_s)" /> и стадия II</td><td class="d">67,8 и 67,4 MPa</td><td class="d">175 MPa</td><td class="d">61%</td><td><div class="barra"><i style="width:39%"></i></div></td></tr>
      <tr><td>Усталость бетона</td><td><K f="\eta_c\,\gamma_f\,\sigma_{c2} \le 0{,}45\,f_{cd}" /></td><td class="d">4,14 MPa</td><td class="d">12,9 MPa</td><td class="d">68%</td><td><div class="barra"><i style="width:32%"></i></div></td></tr>
      <tr class="gov"><td>Усталость хомутов, на 19,55 m</td><td><K f="\Delta\sigma_{sw} = \Delta V/(0{,}9\,d\,A_{sw}/s)" /></td><td class="d">84,2 MPa</td><td class="d">85 MPa</td><td class="d">1%</td><td><div class="barra"><i style="width:99%"></i></div></td></tr>
      <tr><td>Раскрытие трещин</td><td><K f="w_k = \min(w_1;\,w_2)" /></td><td class="d">0,146 mm</td><td class="d">0,3 mm</td><td class="d">51%</td><td><div class="barra"><i style="width:49%"></i></div></td></tr>
      <tr><td>Анкеровка на опоре</td><td><K f="\ell_{b,nec} = \alpha\,\ell_b\,A_{s,calc}/A_{s,ef}" /></td><td class="d">33,0 cm</td><td class="d">35,0 cm</td><td class="d">6%</td><td><div class="barra"><i style="width:94%"></i></div></td></tr>
    </tbody>
  </table>
  <div class="evita">
    <div class="evita-tit">Чего позволяют избежать самые жёсткие критерии</div>
    <ul>
      <li><b>Усталость хомутов, 84 из 85 MPa:</b> наклонные трещины у P2 растут с каждым грузовиком, пока хомут не разорвётся на загибе (NBR 6118, бразильская норма по бетонным конструкциям, п. 23.5).</li>
      <li><b>Анкеровка, 33 из 35 cm:</b> проскальзывание стержней на конце балки, над опорной частью (NBR 6118, п. 9.4).</li>
      <li><b>Изгиб, 18 Ø 25 (по расчёту 17):</b> раскрытые трещины от изгиба и больший прогиб в середине пролёта.</li>
    </ul>
  </div>
</div>

<!--
[João Victor · 0:30 · всего 3:16]

**Говорит: João Victor** · время 0:30 · всего 3:16

Все проверки выполняются. На изгиб расчёт требует 17 стержней диаметром 25, мы приняли 18. Усталость стержней даёт 67 мегапаскалей обоими способами Лекции 8, с запасом 61%. Самое напряжённое место: хомут у P2, на 19,55 метра: 84 мегапаскаля при пределе 85.

**Переход:** продолжает João Victor. На словах «при пределе 85» переключите на горизонтальные силы.
-->

---
olho: 5 · Результаты проверок
title: Горизонтальные силы на опорах
quem: João Victor
tempo: 12
mostrar: "мимоходом: жёсткость и доля каждой опоры, центр жёсткости и две проверки неопрена"
---

<div class="g s-horiz-g" style="grid-template-rows: 280px auto auto auto; align-content: space-between; gap: 2px;">
  <div class="fig"><img src="/img/s-horiz.ru.png" alt="Неразрезной участок E1-P1-P2 с торможением 165 kN, центром жёсткости в 20,7 m от E1 и силой на каждой опоре: E1 146 kN, P1 90 kN, P2 115 kN"></div>
  <table class="tab fm">
    <thead><tr><th>Опора участка E1-P2</th><th class="d">Жёсткость <K f="k" /></th><th class="d">Доля</th><th class="d">Торможение</th><th class="d">Температура</th><th class="d">Итого</th><th class="d">Неопрен</th></tr></thead>
    <tbody>
      <tr><td>E1: 6 опорных частей</td><td class="d">15 000 kN/m</td><td class="d">32%</td><td class="d">53 kN</td><td class="d">93 kN</td><td class="d">146 kN</td><td class="d"><K f="\gamma" /> = 0,27 из 0,5</td></tr>
      <tr><td>P1: 12 опорных частей + 3 колонны</td><td class="d">21 200 kN/m</td><td class="d">46%</td><td class="d">75 kN</td><td class="d">15 kN</td><td class="d">90 kN</td><td class="d"></td></tr>
      <tr><td>P2: 6 опорных частей + 3 колонны</td><td class="d">10 300 kN/m</td><td class="d">22%</td><td class="d">37 kN</td><td class="d">78 kN</td><td class="d">115 kN</td><td class="d">σ = 10,9 из 11 MPa</td></tr>
    </tbody>
  </table>
  <div class="xce"><K f="x_{CE} = \sum k_i\,x_i \,/\, \sum k_i = (15\,000 \cdot 0 + 21\,200 \cdot 23 + 10\,300 \cdot 46) \,/\, 46\,500 = 20{,}7\ \text{m}" /></div>
  <p class="mini">Жёсткость (Задание 3): опорная часть <K f="G\,A/h" /> последовательно со стойками <K f="3EI/L^3" />; температура и усадка действуют от упругого центра и уравновешиваются (93 = 15 + 78).</p>
</div>

<!--
[João Victor · 0:12 · всего 3:28]

**Говорит: João Victor** · время 0:12 · всего 3:28

По горизонтали сила торможения 165 килоньютонов распределяется пропорционально жёсткости опор; угол сдвига неопрена 0,27 при пределе 0,5.

**Переход:** продолжает João Victor. Переходный слайд. На словах «при пределе 0,5» переключите на форму балки.
-->

---
olho: 6 · Рабочие чертежи (1 из 3)
title: Форма главной балки
anim: 3
quem: João Victor
tempo: 30
clicks: 4
mostrar: "разрез A-A и фасад; внизу вместе вид спереди и перспектива: уложенная арматура; на каждом клике опалубка, бетонирование, распалубка и вся балка"
---

<div class="g" style="grid-template-columns: 300px minmax(0,1fr); gap: 20px;">
  <div class="fig"><img src="/img/s-e4-forma-corte.png" alt="Разрез A-A главной балки, размеры в сантиметрах"></div>
  <div class="col">
    <div class="fig" style="flex: 0 0 154px;"><img src="/img/s-e4-forma-elev.png" alt="Фасад главной балки с опорными частями; диафрагмы и плита показаны пунктиром"></div>
    <div style="flex: 1 1 0; min-height: 215px;"><VigaArmada forma /></div>
    <p class="leg">балка <b>23 m</b> × <b>195 cm</b>; полка 100 × 16, стенка 20, нижний пояс 60 × 25, вуты 30 и 21, неопрен 30 × 30 в 23 от торца (cm). <b>Единая металлическая опалубка</b>, используется для всех 48 главных балок; в смете 20 оборотов (SICRO) и 119 m² на балку.</p>
  </div>
</div>

<!--
[João Victor · 0:30 · всего 3:58]

**Говорит: João Victor** · время 0:30 · всего 3:58

Форма балки: полка 100 на 16, стенка 20 и нижний пояс 60 на 25. Сначала арматура: стержни диаметром 25 в нижнем поясе, хомуты, боковая арматура и полка. [клик] Опалубка металлическая, одна на все 48 главных балок: 119 квадратных метров на балку. [клик] Бетонирование, [клик] распалубка, [клик] и балка длиной 23 метра и высотой 195 сантиметров.

**Переход:** продолжает João Victor. Четыре клика, по одному на этап. На словах «195 сантиметров» переключите на хомуты.
-->

---
olho: 6 · Рабочие чертежи (2 из 3)
title: "Конструирование: хомуты"
quem: João Victor
tempo: 9
mostrar: "мимоходом: N7, N8 и N11 отдельно, с участками и углами; деталь конца N8"
---

<div class="g" style="grid-template-rows: 330px auto; align-content: space-evenly; gap: 10px;">
  <div class="fig"><img src="/img/s-e4-estribos-soltos.png" alt="Хомуты N7, N8 и N11 отдельно, с размерами участков в сантиметрах и углами крюков"></div>
  <p class="leg">Размеры по осям, в cm. У N8 146° это внутренний угол загиба между наклонной ветвью и концом: стержень поворачивается на 34°. В образце Лекции 12 угол 136°, так как он следует наклону вута. Концы по 10 cm, оправка 3 Ø.</p>
</div>

<!--
[João Victor · 0:09 · всего 4:07]

**Говорит: João Victor** · время 0:09 · всего 4:07

Хомуты: N7 в форме J, N8 по вуту, с загибом 146 градусов, и N11 в полке.

**Переход:** продолжает João Victor. Переходный слайд. На словах «N11 в полке» переключите на разрезы.
-->

---
olho: 6 · Рабочие чертежи (3 из 3)
title: "Конструирование: арматура"
quem: João Victor
tempo: 27
mostrar: "в разрезах стержни от опоры до середины пролёта; в детали N7 в форме J и N8 по вуту"
---

<div class="g" style="grid-template-columns: 470px minmax(0,1fr); gap: 16px;">
  <div class="fig">
    <img src="/img/s-e4-secoes.png" alt="Разрезы A-A, B-B и C-C главной балки, с исправленными хомутами">
    <p class="leg">18 Ø 25 в середине пролёта · 16 в B-B · 10 на опоре</p>
  </div>
  <div class="fig">
    <img src="/img/s-e4-estribo.png" alt="Исправленные хомуты: N7 в форме J, два стержня на позицию, и N8 по вуту">
    <p class="leg">N7: 269 cm, конец 17,5 cm в плите · N8: 233 cm, крюки 146°</p>
  </div>
</div>

<!--
[João Victor · 0:27 · всего 4:34]

**Говорит: João Victor** · время 0:27 · всего 4:34

В исправленном армировании хомут стенки открытый: два стержня в форме J, концы которых заходят в плиту на 17,5 сантиметра. Хомут нижнего пояса следует вуту, с крюками 146 градусов. В разрезах 18 стержней диаметром 25 в середине пролёта, 16 в B-B и 10 на опоре. Gustavo покажет расходы и стоимость.

**Переход:** передаёт слово Gustavo. Услышав «расходы и стоимость», Gustavo переключает слайд и начинает.
-->

---
olho: 7 · Расход стали и приведённая толщина
title: Сколько стали и бетона мы использовали
quem: Gustavo
tempo: 26
mostrar: "три крупных числа; внизу шкала с L1 среди других проектов"
---

<div class="g s9" style="grid-template-rows: auto minmax(0,1fr) auto; gap: 12px;">
  <div class="nums" style="grid-template-columns: repeat(3, 1fr); gap: 8px 22px;">
    <div class="n g3"><div class="v">189 <small>kg/m³</small></div><div class="r">3 313 kg ÷ 17,5 m³ бетона балки, с запасом 15%</div></div>
    <div class="n g3"><div class="v">63,4 <small>cm</small></div><div class="r">приведённая толщина: бетон одного пролёта ÷ площадь пролётного строения, эквивалентная сплошная плита</div></div>
    <div class="n g3"><div class="v">57 <small>kg/m²</small></div><div class="r">сталь 6 главных балок ÷ площадь пролётного строения</div></div>
  </div>
  <div class="g" style="grid-template-columns: minmax(0,1.3fr) minmax(0,1fr); gap: 26px; align-content: center;">
    <div>
      <div class="tit2">Сталь одной главной балки: 2 881 kg без запаса</div>
      <div class="comp">
        <div>Стержни Ø 25 на изгиб</div><div class="barra"><i style="width:100%"></i></div><div class="q">1 343 kg · 47%</div>
        <div>Хомуты Ø 10, N7 и N8</div><div class="barra"><i style="width:59.1%"></i></div><div class="q">794 kg · 28%</div>
        <div>Конструктивная арматура</div><div class="barra"><i style="width:23.5%"></i></div><div class="q">316 kg · 11%</div>
        <div>Боковая арматура Ø 10</div><div class="barra"><i style="width:21.0%"></i></div><div class="q">283 kg · 10%</div>
        <div>Верхняя арматура 4 Ø 16</div><div class="barra"><i style="width:10.8%"></i></div><div class="q">145 kg · 5%</div>
      </div>
    </div>
    <div>
      <div class="tit2">Бетон одного пролёта: 221 m³</div>
      <div class="comp">
        <div>6 главных балок</div><div class="barra"><i style="width:100%"></i></div><div class="q">105 m³</div>
        <div>Плита 25 cm</div><div class="barra"><i style="width:83%"></i></div><div class="q">87,1 m³</div>
        <div>3 диафрагмы</div><div class="barra"><i style="width:27.5%"></i></div><div class="q">28,9 m³</div>
      </div>
    </div>
  </div>
  <div class="regua">
    <div class="regua-tit">Это много или мало? Расход стали главной балки (kg/m³)</div>
    <div class="regua-trilho">
      <div class="faixa" style="left:7.4%; width:18.5%;"></div>
      <div class="marca" style="left:25.6%;"></div><div class="rot ano n0 dir" style="right:74.8%;">2020</div>
      <div class="marca" style="left:28.1%;"></div><div class="rot ano n0 dir" style="left:28.5%;">2019</div>
      <div class="marca" style="left:65.9%;"></div><div class="rot ano n0" style="left:65.9%;">2018</div>
      <div class="marca" style="left:94.4%;"></div><div class="rot ano n0 dir" style="right:5.6%;">Путепровод 1: 315</div>
      <div class="marca nossa" style="left:42.2%;"></div><div class="rot topo nossa dir" style="right:58.4%;">L1: 174, та же база</div>
      <div class="marca nossa" style="left:47.8%;"></div><div class="rot topo nossa" style="left:48.4%;">L1: 189, с запасом 15%</div>
      <div class="tick" style="left:14.8%;">100</div>
      <div class="tick" style="left:33.3%;">150</div>
      <div class="tick" style="left:51.9%;">200</div>
      <div class="tick" style="left:70.4%;">250</div>
      <div class="tick" style="left:88.9%;">300</div>
    </div>
    <p class="mini">Годы: команды прошлых лет; они и Путепровод 1 курса посчитаны без запаса и со стыками внахлёст, как 174 у L1; 189 это расход по заданию, с запасом 15%. Серая полоса: преднапряжённые балки 20 m, от 80 до 130 ненапрягаемой арматуры (Coelho, 2023).</p>
  </div>
</div>

<!--
[Gustavo · 0:26 · всего 5:00]

**Говорит: Gustavo** · время 0:26 · всего 5:00

Одна главная балка требует 3 313 килограммов стали с запасом 15%: 189 килограммов на кубический метр. Приведённая толщина 63,4 сантиметра, и 57 килограммов на квадратный метр. На той же базе, что и другие проекты, без запаса, L1 даёт 174, ниже 315 у Путепровода 1.

**Переход:** продолжает Gustavo. На словах «315 у Путепровода 1» переключите на стоимость.
-->

---
olho: 7 · Расход материалов и стоимость (оценка)
title: Сколько стоит главная балка
anim: 12
quem: Gustavo
tempo: 26
mostrar: "строка итога; затем балка и числа справа"
---

<div class="g s11" style="grid-template-columns: minmax(0,1fr) 300px; gap: 20px;">
  <div>
    <table class="tab custo">
      <thead><tr><th>Позиция, на балку</th><th class="d">Количество</th><th class="d">Цена ед.</th><th class="d">Итого</th></tr></thead>
      <tbody>
        <tr><td>Арматура CA-50 Ø 25</td><td class="d">1 545 kg</td><td class="d">8,71 R$</td><td class="d">13,5 тыс. R$</td></tr>
        <tr><td>Арматура CA-50 Ø 16</td><td class="d">166 kg</td><td class="d">7,92 R$</td><td class="d">1,3 тыс. R$</td></tr>
        <tr><td>Арматура CA-50 Ø 10</td><td class="d">1 435 kg</td><td class="d">10,1 R$</td><td class="d">14,5 тыс. R$</td></tr>
        <tr><td>Арматура CA-50 Ø 8</td><td class="d">168 kg</td><td class="d">11,6 R$</td><td class="d">2,0 тыс. R$</td></tr>
        <tr><td>Бетон C40, с укладкой</td><td class="d">17,5 m³</td><td class="d">665 R$</td><td class="d">11,6 тыс. R$</td></tr>
        <tr><td>Металлическая опалубка</td><td class="d">119 m²</td><td class="d">43,2 R$</td><td class="d">5,1 тыс. R$</td></tr>
        <tr class="gov"><td>Прямая стоимость одной главной балки</td><td class="d"></td><td class="d"></td><td class="d">48,0 тыс. R$</td></tr>
      </tbody>
    </table>
    <div class="aviso"><b>Оценка прямой стоимости готовой балки на стройплощадке.</b> Сталь: 65% стоимости. Цены Сан-Паулу, без льготы по налогу на фонд оплаты труда: SINAPI (бразильский справочник цен) за 10/2026 и, для опалубки, SICRO за 07/2026. Материалы: 84%. Труд: 16%. <b>BDI:</b> (накладные расходы и прибыль) от 21% (TCU, Решение 2622/2013, среднее) до 30% (DNIT, искусственные сооружения), то есть от 58 тыс. R$ до 62 тыс. R$ на балку.</div>
  </div>
  <div class="col">
    <div class="fig3d" style="flex: 1 1 0;"><VigaArmada /></div>
    <div class="nums" style="grid-template-columns: 1fr; gap: 6px;">
      <div class="n"><div class="v">826 R$ <small>за m²</small></div><div class="r">пролётного строения; 1 074 R$ с BDI 30%</div></div>
      <div class="n" v-click><div class="v">62 тыс. R$</div><div class="r">с BDI 30% (DNIT)</div></div>
    </div>
  </div>
</div>

<!--
[Gustavo · 0:26 · всего 5:26]

**Говорит: Gustavo** · время 0:26 · всего 5:26

По октябрьскому SINAPI прямая стоимость одной главной балки около 48 тысяч реалов, и 65% из них приходится на сталь. Это 826 реалов за квадратный метр. [клик] С BDI DNIT, 30%, получается 62 тысячи; с BDI TCU, 58 тысяч.

**Переход:** продолжает Gustavo. На этом слайде один клик, он показывает цену с BDI. Источники: DNIT, эталонный BDI SICRO для искусственных сооружений, средний масштаб, 30%; TCU, Решение 2622/2013, автомобильные и железные дороги, среднее 21% (адреса в PRECOS.md). На словах «с BDI TCU, 58 тысяч» переключите на критический анализ.
-->

---
olho: 8 · Критический анализ (1 из 2)
title: Что меняется при другом пролёте или высоте
anim: 4
quem: Gustavo
tempo: 30
clicks: 1
titulos: ["Стоимость за m² × пролёт: это кривые", "Что меняется при другом пролёте или высоте"]
mostrar: "в 2D кривые по высотам строятся точка за точкой; на клике поверхность в 3D"
---

<div class="g" style="grid-template-columns: 600px minmax(0,1fr); gap: 20px;">
  <div style="position: relative; width:600px; height:400px;">
    <div v-click-hide="1" style="position:absolute; inset:0;"><CurvasCusto /></div>
    <div v-click="1" style="position:absolute; inset:0;"><Superficie /></div>
  </div>
  <div class="col" style="justify-content: center; gap: 14px;">
    <div class="frase">Больше пролёт: балка дороже, но меньше опор. Допустимый минимум: 23&nbsp;m и 1,95&nbsp;m, 1 658&nbsp;R$ за m².</div>
    <div class="mini">Прямая стоимость моста на m² пролётного строения, без BDI, с оценкой нижнего строения. Пролёты: целые делители 92 m. Бежевым: габарит не обеспечен; штриховкой: не проходит проверки. При 5 пролётах две опоры попадают в воду. Кривые: высоты от 1,50 до 1,95 m с шагом 0,15; серый пунктир: габарит не обеспечен. Параметрическое исследование.</div>
  </div>
</div>

<!--
[Gustavo · 0:30 · всего 5:56]

**Говорит: Gustavo** · время 0:30 · всего 5:56

Можно ли было сделать лучше? В концепции нет. Каждая высота балки даёт кривую: больший пролёт делает балку дороже, но убирает опоры, ростверки и сваи, и стоимость квадратного метра падает до 23 метров. [клик] На поверхности видно, что дальше балка не проходит. Самая низкая допустимая точка наша: 1 658 реалов за квадратный метр.

**Переход:** продолжает Gustavo. На словах «за квадратный метр» переключите на сталь.
-->

---
olho: 8 · Критический анализ (2 из 2)
title: Сколько стали можно сэкономить
quem: Gustavo
tempo: 26
mostrar: "каскад в тыс. R$ на главную балку; затем два вывода внизу"
---

<div class="g" style="grid-template-rows: 262px auto auto; align-content: space-between; gap: 8px;">
  <div class="fig grafico-entrada"><img src="/img/s-estudo-cascata.png" alt="Прямая стоимость одной главной балки, в тыс. R$, при ступенчатом сокращении стали от принятого варианта до теоретического предела"></div>
  <div class="nums" style="grid-template-columns: 1.3fr 1fr 1fr;">
    <div class="n"><div class="v">1,0%</div><div class="r">без 18-го стержня, с анкеровкой 45 cm и уточнёнными хомутами</div></div>
    <div class="n"><div class="v">3,2%</div><div class="r">если бы CIA балки был 1,0; шов P2 сохраняет CIA</div></div>
    <div class="n"><div class="v">10,6%</div><div class="r">теоретический предел: арматура равна требуемой, без сортаментных стержней</div></div>
  </div>
  <div class="g" style="grid-template-columns: 1fr 1fr; gap: 20px;">
    <div class="frase" style="font-size: 21px;"><b>Концепция</b> (пролёт, высота, число балок): принятый вариант самый дешёвый из допустимых в исследовании.</div>
    <div class="frase" style="font-size: 21px;"><b>Конструирование</b>, та же геометрия: около 1% стали; L1 со 174 kg/m³ против 315 у Путепровода 1.</div>
  </div>
</div>

<!--
[Gustavo · 0:26 · всего 6:22]

**Говорит: Gustavo** · время 0:26 · всего 6:22

Выводов два. В концепции принятый вариант самый дешёвый из допустимых. В конструировании, при той же геометрии, мы убрали 1% стали; 3,2%, если бы CIA балки был 1,0. Теоретический предел, 10,6%, предполагает арматуру, равную требуемой.

**Переход:** продолжает Gustavo. На словах «равную требуемой» переключите на стоимость моста.
-->

---
olho: 7 · Стоимость строительства (оценка)
title: Сколько стоит мост
quem: Gustavo
tempo: 22
mostrar: "таблица расчёт и оценка; внизу выделен итог с BDI; сразу под ним фраза"
---

<div class="g" style="grid-template-rows: auto auto auto auto; align-content: space-between; gap: 8px;">
  <table class="tab custo-ponte">
    <thead><tr><th>Составляющая, два пролётных строения по 92 m</th><th>Источник</th><th class="d">Прямая стоимость</th></tr></thead>
    <tbody>
      <tr><td>48 главных балок по 48 тыс. R$</td><td>расчёт</td><td class="d">2,30 млн R$</td></tr>
      <tr><td>Плита и диафрагмы</td><td>оценка</td><td class="d">0,73 млн R$</td></tr>
      <tr><td>Монтаж: установка и опорные части</td><td>оценка</td><td class="d">0,44 млн R$</td></tr>
      <tr><td>Нижнее строение</td><td>оценка</td><td class="d">от 0,39 до 1,27 млн R$</td></tr>
    </tbody>
  </table>
  <div class="total-ponte">
    <div class="lado"><b>от 3,9 до 4,7 млн R$</b><span>прямая стоимость</span></div>
    <div class="centro"><div class="v">от 5 до 6 млн R$ · ≈ 5 месяцев</div><div class="r">мост с BDI 30% (DNIT), от 5,0 до 6,2 млн R$; расчётный срок 22 недели</div></div>
    <div class="lado"><b>от 1,8 до 2,2 тыс. R$</b><span>за m² пролётного строения, с BDI</span></div>
  </div>
  <div class="frase grande">Это капитал, на доход с которого от 2 до 3 семей из 4 человек могут жить по стандарту DIEESE.</div>
  <p class="mini">С BDI 21% (TCU): от 4,7 до 5,7 млн R$. Необходимая минимальная зарплата (DIEESE, бразильский межпрофсоюзный институт статистики, май 2026): 8,0 тыс. R$ в месяц, 96 тыс. R$ в год; при реальном изъятии 4% в год около 2,4 млн R$ на семью. Оценки: объёмы Этапа 1 и цены SINAPI и SICRO, как в параметрическом исследовании.</p>
</div>

<!--
[Gustavo · 0:22 · всего 6:44]

**Говорит: Gustavo** · время 0:22 · всего 6:44

Складывая рассчитанные главные балки и оценку остального, мост стоит от 5 до 6 миллионов реалов с BDI DNIT, от 1,8 до 2,2 тысячи реалов за квадратный метр, примерно за 5 месяцев строительства. Для масштаба: это капитал, на доход с которого две или три семьи могут жить по стандарту DIEESE. Спасибо.

**Переход:** конец презентации. После «спасибо» переключите один раз: заключительный слайд остаётся открытым все 3 минуты вопросов. Следующие слайды составляют Приложение, и отвечает тот, кто представлял тему.
-->

---
layout: obrigado
title: Спасибо!
apoio: true
quem: Gustavo
---

<div class="obr-titulo">Спасибо!</div>
<div class="obr-nomes">Fabio Camargo Rodrigues · Gustavo Paixão Menezes · João Victor dos Santos Mendonça</div>

<!--
[Приложение · Gustavo]

**Слайд приложения** · отвечает: Gustavo

Заключение. Остаётся открытым во время вопросов: мост в работе, вид с берега, сменяются день и ночь, движение в обоих направлениях. Чтобы ответить, переходите сразу к вспомогательному слайду по теме.
-->

---
olho: Приложение
title: Материалы презентации
apoio: true
quem: Gustavo
---

<div class="links">
  <a href="https://gustavopmenezes.github.io/pontes-set412-apresentacao/BRIEFING.pdf" target="_blank" rel="noopener"><span class="ic">📋</span><b>Брифинг</b><em>одна страница: кто что говорит и вероятные вопросы</em></a>
  <a href="https://gustavopmenezes.github.io/pontes-set412-apresentacao/apresentacao-final-COM-NOTAS.pdf" target="_blank" rel="noopener"><span class="ic">🗣️</span><b>Тексты</b><em>слайды с заметками каждого</em></a>
  <a href="https://gustavopmenezes.github.io/pontes-set412-apresentacao/entrega4-rev3-pacote.pdf" target="_blank" rel="noopener"><span class="ic">📘</span><b>Итоговый отчёт</b><em>пакет исправленного Этапа 4, с Этапами 1, 2 и 3</em></a>
  <a href="https://gustavopmenezes.github.io/pontes-set412-apresentacao/Entrega4-Folha-Detalhamento.pdf" target="_blank" rel="noopener"><span class="ic">📐</span><b>Лист армирования (A1)</b><em>армирование главной балки</em></a>
  <a href="https://gustavopmenezes.github.io/pontes-set412-apresentacao/Entrega4-Folha-Forma.pdf" target="_blank" rel="noopener"><span class="ic">📏</span><b>Опалубочный лист (A2)</b><em>форма главной балки</em></a>
  <a href="https://gustavopmenezes.github.io/pontes-set412-apresentacao/apresentacao-final.pdf" target="_blank" rel="noopener"><span class="ic">🖨️</span><b>Слайды в PDF</b><em>эта презентация</em></a>
  <a href="https://github.com/gustavopmenezes/pontes-set412-apresentacao" target="_blank" rel="noopener"><span class="ic">💻</span><b>Репозиторий</b><em>код слайдов, рисунков и проверки чисел</em></a>
</div>

<!--
[Приложение · Gustavo]

**Слайд приложения** · отвечает: Gustavo

Ссылки на материалы: брифинг, тексты выступления, итоговый отчёт, два листа чертежей, слайды в PDF и репозиторий. Открываются в новой вкладке.
-->

---
olho: Приложение · 8 · Критический анализ
title: Почему стоимость за m² минимальна при 23 m
apoio: true
quem: Gustavo
---

<div class="g" style="grid-template-rows: auto 360px auto; gap: 8px;">
  <div class="frase">Больше пролёт: балка дороже, но меньше опор; допустимый минимум при 23 m, 1 658&nbsp;R$ за m².</div>
  <div class="fig"><img src="/img/s-estudo-parcelas.png" alt="Прямая стоимость квадратного метра по составляющим в зависимости от пролёта и от высоты балки для трёх пролётов"></div>
  <div class="mini">Слева для каждого пролёта самый дешёвый проходящий вариант среди сечений исследования; нижнее строение по оценке. Справа залитые: допустимые; пустые: габарит не обеспечен. Пролёты: делители 92 m; при 46 m ничего не проходит. Параметрическое исследование.</div>
</div>

<!--
[Приложение · Gustavo]

**Слайд приложения** · отвечает: Gustavo

Стоимость квадратного метра складывается из трёх составляющих. Пролётное строение дорожает с ростом пролёта, потому что балка перекрывает больше. Монтаж и нижнее строение дешевеют, потому что меньше опор, ростверков и свай. Сумма имеет минимум, и наименьший допустимый вариант наш: 23 метра, 1 658 реалов за квадратный метр. Справа: в каждом из трёх пролётов более высокая балка стоит дороже.
-->

---
olho: Приложение · Для вопросов
title: Что есть в приложении
apoio: true
quem: Gustavo
---

<div class="g" style="grid-template-columns: minmax(0,1.2fr) minmax(0,1fr); gap: 30px; align-content: center;">
  <div class="col">
    <div class="tit2">Что дальше</div>
    <ol style="font-size:19px;">
      <li>Полная таблица 13 проверок</li>
      <li>Усталость стержней: два способа Лекции 8</li>
      <li>Почему сборная, железобетонная и двутавровая</li>
      <li>Неопреновая опорная часть и горизонтальная сила</li>
      <li>Сталь на пределе, ступень за ступенью</li>
      <li>Есть ли вариант дешевле?</li>
      <li>А если изменить высоту? (карта пролёт × высота)</li>
      <li>Этапы строительства в 3D-модели</li>
      <li>Обрыв стержней и стыки, шаг за шагом</li>
      <li>Отчёт и чертежи, с масштабированием</li>
    </ol>
  </div>
  <div class="col">
    <div class="tit2">Как пользоваться</div>
    <p style="font-size:20px;">Приложение не входит в 7 минут и служит для 3 минут вопросов: кто представлял тему, сразу переходит к нужному слайду.</p>
  </div>
</div>

<!--
[Приложение · Gustavo]

**Слайд приложения** · отвечает: Gustavo

Оглавление приложения. Переходите сюда, только если этого требует вопрос.
-->

---
olho: Приложение · 5 · Результаты проверок
title: Проверки L1 · Таблица 19 расчётной записки
apoio: true
quem: João Victor
---

<div class="g">
  <div>
    <table class="tab gr">
      <thead><tr><th>Проверка</th><th>Сечение</th><th class="d">Действующее</th><th class="d">Предел</th><th class="d">Отношение</th><th style="width:110px;"></th></tr></thead>
      <tbody>
        <tr><td>Прочность на изгиб</td><td>середина пролёта</td><td class="d">81,3 cm²</td><td class="d">88,4 cm²</td><td class="d">0,92</td><td><div class="barra"><i style="width:92%"></i></div></td></tr>
        <tr><td>Покрытие сдвинутой эпюры</td><td>в 7,2 m от опоры</td><td class="d">76,4 cm²</td><td class="d">78,5 cm²</td><td class="d">0,97</td><td><div class="barra"><i style="width:97%"></i></div></td></tr>
        <tr><td>Сжатая полоса</td><td>P2</td><td class="d">1 401 kN</td><td class="d">2 718 kN</td><td class="d">0,52</td><td><div class="barra"><i style="width:52%"></i></div></td></tr>
        <tr class="gov"><td>Хомуты (прочность и усталость)</td><td>19,55 m</td><td class="d">12,4 cm²/m</td><td class="d">12,6 cm²/m</td><td class="d">0,99</td><td><div class="barra"><i style="width:99%"></i></div></td></tr>
        <tr class="gov"><td>Усталость хомутов</td><td>19,55 m</td><td class="d">84,2 MPa</td><td class="d">85 MPa</td><td class="d">0,99</td><td><div class="barra"><i style="width:99%"></i></div></td></tr>
        <tr><td>Усталость продольных стержней</td><td>18 m</td><td class="d">67,4 MPa</td><td class="d">175 MPa</td><td class="d">0,39</td><td><div class="barra"><i style="width:39%"></i></div></td></tr>
        <tr><td>Усталость бетона</td><td>середина пролёта</td><td class="d">4,14 MPa</td><td class="d">12,9 MPa</td><td class="d">0,32</td><td><div class="barra"><i style="width:32%"></i></div></td></tr>
        <tr><td>Раскрытие трещин</td><td>18 m</td><td class="d">0,146 mm</td><td class="d">0,3 mm</td><td class="d">0,49</td><td><div class="barra"><i style="width:49%"></i></div></td></tr>
        <tr><td>Раскрытие трещин у боковой арматуры</td><td>середина пролёта</td><td class="d">0,057 mm</td><td class="d">0,3 mm</td><td class="d">0,19</td><td><div class="barra"><i style="width:19%"></i></div></td></tr>
        <tr><td>Связь полки со стенкой (сжатая полоса)</td><td>P2</td><td class="d">1,87 MPa</td><td class="d">6,48 MPa</td><td class="d">0,29</td><td><div class="barra"><i style="width:29%"></i></div></td></tr>
        <tr><td>Анкеровка на опоре</td><td>P2</td><td class="d">33,0 cm</td><td class="d">35,0 cm</td><td class="d">0,94</td><td><div class="barra"><i style="width:94%"></i></div></td></tr>
        <tr><td>Стыки в одном сечении</td><td>от 4,6 до 5,9 m</td><td class="d">36%</td><td class="d">50%</td><td class="d">0,71</td><td><div class="barra"><i style="width:71%"></i></div></td></tr>
        <tr><td>Поперечная арматура полки</td><td>консоль</td><td class="d">2,9 cm²/m</td><td class="d">3,35 cm²/m</td><td class="d">0,87</td><td><div class="barra"><i style="width:87%"></i></div></td></tr>
      </tbody>
    </table>
  </div>
</div>

<!--
[Приложение · João Victor]

**Слайд приложения** · отвечает: João Victor

Если спросят о проверке, которой нет на слайде 6, она здесь, с сечением и отношением действующего значения к пределу. Две выделенные строки самые напряжённые: хомуты у P2, с отношением 0,99.
-->

---
olho: Приложение · 5 · Усталость продольной арматуры
title: Усталость стержней двумя методами Лекции 8
apoio: true
quem: João Victor
---

<div class="g" style="grid-template-rows: auto auto; align-content: center; gap: 12px;">
  <div class="g" style="grid-template-columns: minmax(0,1fr) minmax(0,1fr); gap: 28px;">
    <div class="col">
      <div class="tit2">1 · Упрощённый (Лекция 8, слайды с 20 по 22)</div>
      <p class="fx"><K f="\Delta\sigma_s = \dfrac{\Delta M}{z\,A_s} \qquad z \approx d - \dfrac{h_f}{2}" /></p>
      <p class="fx"><K f="\dfrac{925{,}8 \cdot 100}{198{,}7 \cdot 68{,}7} \cdot 10 = 67{,}8\ \text{MPa}" /></p>
      <div class="nums" style="grid-template-columns: 1fr 1fr;">
        <div class="n"><div class="v">67,8 <small>MPa</small></div><div class="r">в сечении 18,00 m</div></div>
        <div class="n"><div class="v">61%</div><div class="r">запас до 175 MPa</div></div>
      </div>
    </div>
    <div class="col">
      <div class="tit2">2 · Стадия II (упражнение лекции и расчётная записка)</div>
      <p class="fx"><K f="\Delta\sigma_s = \alpha_e\,\dfrac{\Delta M\,(d - x_2)}{I_2} \qquad \alpha_e = 10" /></p>
      <p class="fx"><K f="212{,}7 - 145{,}3 = 67{,}4\ \text{MPa} \qquad x_2 = 36{,}3\ \text{cm}" /></p>
      <div class="nums" style="grid-template-columns: 1fr 1fr;">
        <div class="n"><div class="v">67,4 <small>MPa</small></div><div class="r">в сечении 18,00 m</div></div>
        <div class="n"><div class="v">61%</div><div class="r">запас до 175 MPa</div></div>
      </div>
    </div>
  </div>
  <div class="mini">Одинаковые данные в обоих: <K f="\Delta M" /> = 925,8 kN·m, 14 Ø 25 заанкерены (68,7 cm²), рабочая высота 211 cm. Для отогнутых стержней в зоне стыков предел 95 MPa, запас 29%. В середине пролёта оба дают 62,3 MPa.</div>
</div>

<!--
[Приложение · João Victor]

**Слайд приложения** · отвечает: João Victor

Лекция 8 даёт два способа определить напряжение в стержнях. Упрощённый использует приближённое плечо внутренней пары, рабочую высоту минус половину плиты, и даёт 67,8 мегапаскаля. Полный вычисляет нейтральную ось и момент инерции в стадии 2 и даёт 67,4. Разница мала, и оба проходят с запасом 61% до предела 175. Для отогнутых стержней в зоне стыков предел 95, и запас ещё 29%.
-->

---
olho: Приложение · 2 · Сечение и конструктивная схема
title: Почему мы приняли сборные двутавровые главные балки
apoio: true
quem: Fabio
---

<div class="g" style="grid-template-columns: minmax(0,1fr) minmax(0,1fr); gap: 28px; align-content: center;">
  <div class="col">
    <div class="tit2">Что говорят этапы работы</div>
    <ul>
      <li><b>Сборная:</b> долина затапливается в паводок; балку устанавливает монтажная ферма, без подмостей и крана под пролётом, и все балки одной длины.</li>
      <li><b>Железобетон:</b> этого требует задание. При пролёте 23 m L/h = 11,8, в диапазоне от 10 до 15 Лекции 1.</li>
      <li><b>Двутавровое сечение:</b> экономит бетон в высокой балке и размещает стержни в нижнем поясе; полка 100 cm принимает плиту-опалубку.</li>
    </ul>
  </div>
  <div class="col">
    <div class="tit2">Другие решения по литературе</div>
    <ul>
      <li><b>Преднапряжённая:</b> таблица гибкости из концепции даёт от 15 до 20 для преднапряжённого автодорожного моста, то есть более низкую балку при том же пролёте.</li>
      <li>Для преднапряжённых главных балок 20 m расчётная записка приводит расход ненапрягаемой арматуры от 80 до 130 kg/m³; у железобетонной L1 173,6 kg/m³ без запаса 15%.</li>
    </ul>
  </div>
</div>

<!--
[Приложение · Fabio]

**Слайд приложения** · отвечает: Fabio

Главная балка сборная железобетонная, без преднапряжения. Сборная, потому что долина затапливается и балку устанавливает монтажная ферма, без подмостей. Железобетонная, потому что этого требует задание, и пролёт 23 метра укладывается в диапазон гибкости железобетона. Двутавровое сечение, чтобы экономить бетон и размещать стержни в нижнем поясе. По литературе преднапряжённая балка была бы ниже и требовала бы меньше ненапрягаемой арматуры.
-->

---
olho: Приложение · Опорная часть
title: Опорная часть 30 × 30 cm
apoio: true
quem: Fabio
---

<div class="g" style="grid-template-rows: 216px auto; align-content: center; gap: 10px;">
  <div class="g" style="grid-template-columns: 360px minmax(0,1fr); gap: 20px;">
    <div class="fig"><img src="/img/s-e4-apoio.png" alt="Конец главной балки на опорной части P2"></div>
    <div class="col">
      <div class="aviso" style="margin-top:0;"><b>Горизонтальные воздействия</b> по методу Лекций 12 и 13.</div>
      <div class="mini"><b>Принятые допущения, как на лекции:</b> 3,6 cm эластомера в 5 cm опорной части; модуль 1 MPa; допускаемое напряжение 11 MPa; перепад температуры 15 °C. Предел 0,5 применён к полному углу сдвига, в запас надёжности.</div>
    </div>
  </div>
  <table class="tab fm">
    <thead><tr><th>Величина</th><th>Формула</th><th class="d">Значение</th><th class="d">Предел</th><th class="d">Запас</th></tr></thead>
    <tbody>
      <tr><td>Максимальная реакция</td><td><K f="N_{\text{max}} = V_g + \varphi\,V_q" /></td><td class="d">984,8 kN</td><td class="d"></td><td class="d"></td></tr>
      <tr class="gov"><td>Среднее сжатие</td><td><K f="\sigma = N_{\text{max}}/(a\,b)" /></td><td class="d">10,9 MPa</td><td class="d">11 MPa</td><td class="d">0,5%</td></tr>
      <tr><td>Медленное смещение</td><td><K f="a_{H1} = (\alpha\,\Delta T + \varepsilon_{cs})\,x" /></td><td class="d">0,62 cm</td><td class="d"></td><td class="d"></td></tr>
      <tr><td>Торможение на опорную часть</td><td><K f="R_i = F\,k_i/\textstyle\sum k_i" /></td><td class="d">8,9 kN</td><td class="d"></td><td class="d"></td></tr>
      <tr><td>Температура и усадка на опорную часть</td><td><K f="R = k_n\,a_{H1}" /></td><td class="d">15,5 kN</td><td class="d"></td><td class="d"></td></tr>
      <tr><td>Полный угол сдвига</td><td><K f="\tan\gamma = (a_{H1} + \delta_{fren})/h" /></td><td class="d">0,27</td><td class="d">0,5</td><td class="d">46%</td></tr>
    </tbody>
  </table>
</div>

<!--
[Приложение · Fabio]

**Слайд приложения** · отвечает: Fabio

Горизонтальные воздействия считаются по методу Лекции 13. Опорная часть 30 на 30 получает 985 килоньютонов от самой нагруженной балки, что даёт 10,9 мегапаскаля, на пределе 11 из упражнения лекции. По горизонтали температура и усадка дают 15,5 килоньютона на опорную часть в E1, торможение даёт 8,9, и угол сдвига составляет 0,27 при пределе 0,5. Сжатие является самой жёсткой проверкой опорной части.
-->

---
olho: Приложение · 8 · Сталь на пределе
title: Расход и стоимость при меньшем количестве стали
apoio: true
quem: Gustavo
---

<div class="g" style="grid-template-rows: auto auto; align-content: center; gap: 10px;">
  <table class="tab deg">
    <thead><tr><th>Ступень, накопительно</th><th class="d">kg/m³</th><th class="d">Прямая стоимость</th><th class="d">С BDI</th><th class="d">Выигрыш</th><th>Чем за это платим</th></tr></thead>
    <tbody>
      <tr class="gov"><td>Исходный вариант исследования</td><td class="d">175,0</td><td class="d">45,4 тыс. R$</td><td class="d">59,1 тыс. R$</td><td class="d"></td><td></td></tr>
      <tr><td>Без 18-го стержня (на 220 R$ меньше)</td><td class="d">173,6</td><td class="d">45,2 тыс. R$</td><td class="d">58,8 тыс. R$</td><td class="d">0,5%</td><td>слой со стержнем только с одной стороны</td></tr>
      <tr><td>и анкеровка 45 cm</td><td class="d">172,5</td><td class="d">45,1 тыс. R$</td><td class="d">58,6 тыс. R$</td><td class="d">0,8%</td><td>опорная часть дальше от торца</td></tr>
      <tr><td>и уточнённые хомуты</td><td class="d">172,0</td><td class="d">45,0 тыс. R$</td><td class="d">58,5 тыс. R$</td><td class="d">1,0%</td><td>больше участков хомутов</td></tr>
      <tr><td>и CIA = 1,0 в балке</td><td class="d">166,3</td><td class="d">44,0 тыс. R$</td><td class="d">57,2 тыс. R$</td><td class="d">3,2%</td><td>переделать схему стыков</td></tr>
      <tr><td>Теоретический предел</td><td class="d">146,0</td><td class="d">40,6 тыс. R$</td><td class="d">52,8 тыс. R$</td><td class="d">10,6%</td><td>без сортаментных диаметров и шагов</td></tr>
    </tbody>
  </table>
  <ul>
    <li>Прямая стоимость на главную балку; BDI 30% (DNIT, искусственные сооружения). Нормативные минимумы и запас 15% сохранены на всех ступенях.</li>
    <li>Теоретический предел предполагает арматуру, равную требуемой в каждом сечении, без сортаментных стержней и шагов.</li>
    <li>Значения параметрического исследования. Итоговый проект: 189 kg/m³ и 48 тыс. R$, или 62 тыс. R$ с BDI.</li>
  </ul>
</div>

<!--
[Приложение · Gustavo]

**Слайд приложения** · отвечает: Gustavo

Это расчёт каскада, сделанный в параметрическом исследовании. Без стержня симметрии стоимость падает на 0,5%; с анкеровкой 45 сантиметров на 0,8%; с уточнёнными хомутами на 1,0%. С CIA = 1,0 в балке достигает 3,2%, с переделкой схемы стыков; в проекте шов P2 сохраняет CIA. Теоретический предел, 10,6%, предполагает арматуру, в точности равную требуемой.
-->

---
olho: Приложение · 8 · Критический анализ
title: Стоимость пролётного строения и всего моста
apoio: true
quem: Gustavo
---

<div class="g" style="grid-template-rows: auto auto; align-content: center; gap: 10px;">
  <table class="tab">
    <thead><tr><th>Вариант исследования</th><th class="d">Пролётное строение</th><th class="d">Весь мост</th><th>Чем жертвуем</th></tr></thead>
    <tbody>
      <tr><td>Тот же пролёт, балка 1,50 m и больший нижний пояс</td><td class="d">−47 тыс. R$ (−3,2%)</td><td class="d">−39 тыс. R$ (−1,7%)</td><td>нужен хомут Ø 12,5 mm, вне принятого правила</td></tr>
      <tr><td>Пять пролётов по 18,4 m</td><td class="d">−117 тыс. R$ (−8,1%)</td><td class="d">от +10 до +175 тыс. R$</td><td>на одну ось опор больше, и 2 в воде</td></tr>
      <tr><td>Шесть пролётов по 15,3 m</td><td class="d">−200 тыс. R$ (−13,8%)</td><td class="d">от +50 до +364 тыс. R$</td><td>на две оси опор больше, и 1 в воде</td></tr>
    </tbody>
  </table>
  <ul>
    <li>Разница в прямой стоимости, для одного пролётного строения, относительно принятого проекта, по параметрическому исследованию.</li>
    <li>Для всего моста диапазон идёт от нижнего строения только из бетона до нижнего строения с опалубкой и сталью, по объёмам концепции.</li>
    <li>Четыре пролёта по 23 m единственная разбивка, при которой все опоры на сухом месте. При балке выше 1,95 m габарит 3,0 m в паводок не обеспечен.</li>
  </ul>
</div>

<!--
[Приложение · Gustavo]

**Слайд приложения** · отвечает: Gustavo

Исследование повторяет проверки Этапа 4 для других пролётов, высот и сечений. Только пролётное строение дешевеет при меньших пролётах, а весь мост нет, потому что каждый дополнительный пролёт добавляет ось опор, и некоторые попадают в воду. При том же пролёте балка 1,5 метра с большим нижним поясом сэкономила бы 1,7% на мосту, но требует хомута диаметром 12,5, вне принятого нами правила. Нижнее строение оценено по объёмам концепции.
-->

---
olho: Приложение · 8 · Параметрическое исследование
title: Как высота балки влияет на стоимость
apoio: true
quem: Gustavo
---

<div class="g" style="grid-template-rows: 400px auto; align-content: center; gap: 6px;">
  <div class="fig grafico-entrada"><img src="/img/s-estudo-mapa.png" alt="Карта стоимости моста за квадратный метр по пролёту и высоте главной балки"></div>
  <div>R$ за m² моста. <b>Белый:</b> проходит. <b>Серый:</b> габарит 3,0 m не обеспечен. <b>Штриховка:</b> не проходит. <b>Толстая рамка:</b> принятый вариант, пролёт 23 m. Параметрическое исследование.</div>
</div>

<!--
[Приложение · Gustavo]

**Слайд приложения** · отвечает: Gustavo

Каждая клетка карты это сочетание пролёта и высоты, с шестью главными балками и сечением из задания. Белым показаны те, что проходят проверки и обеспечивают габарит 3 метра в паводок. В пролёте 23 метра белой остаётся только принятая высота: ниже стержни не помещаются или хомута не хватает, а выше габарит не обеспечен.
-->

---
olho: Приложение · 3 · Метод строительства
title: Этапы строительства в 3D
apoio: true
quem: Fabio
---

<div class="g">
  <div class="fig3d"><Ponte3D etapas /></div>
</div>

<!--
[Приложение · Fabio]

**Слайд приложения** · отвечает: Fabio

Модель собирает сооружение в порядке расчётной записки: фундаменты, колонны и ригели, насыпь E1, установка главных балок пролёт за пролётом, диафрагмы, плиты-опалубки и монолитный слой, насыпь E2 и асфальтобетонное покрытие. В PDF показан только готовый мост. Балки устанавливаются фермой со стороны E1.
-->

---
olho: Приложение · 6 · Рабочие чертежи
title: Обрыв стержней и стыки
apoio: true
quem: João Victor
---

<div class="g" style="grid-template-columns: 430px minmax(0,1fr); gap: 18px;">
  <div class="fig"><img src="/img/s-e4-escalonamento.png" alt="Сдвинутая эпюра для расчётной полубалки со стержнями 25 mm"></div>
  <ol class="didatico">
    <li><b>Требуемая</b> (пунктир): арматура, которую требует момент в каждом сечении. <b>Сдвинутая</b> (красная): та же кривая, сдвинутая к опоре на <i>a</i>ℓ = 1,53 m у P2 и 1,62 m у P1; принимается огибающая двух половин. <b>Фактическая</b> (чёрная): ступени имеющихся стержней.</li>
    <li>Каждая <b>полоса внизу</b> соответствует группе Ø 25, отсчёт от оси опоры: 10 стержней на всю длину и пары по 19,9, 17,9, 13,4 и 8,6 m, начинающиеся на 1,55, 2,55, 4,80 и 7,20 m.</li>
    <li><b>Почему там:</b> конец каждой пары заходит на ℓb = 69 cm за точку B, где оставшихся стержней достаточно, с округлением до 5 cm в сторону опоры.</li>
    <li><b>Проверка:</b> ступень фактической всегда выше сдвинутой; минимальный запас 2,2 cm² на 7,2 m.</li>
    <li><b>Стыки внахлёст:</b> ℓ0t = 125 cm, вразбежку между соседними стержнями, не более 36% стержней в сечении (предел 50%).</li>
  </ol>
</div>

<!--
[Приложение · João Victor]

**Слайд приложения** · отвечает: João Victor

Для ответа по этой эпюре: красная линия это требуемая арматура, сдвинутая на 1,53 метра к опоре, а чёрная та, что есть на самом деле. Каждая пара стержней заканчивается на 69 сантиметров дальше точки, где оставшихся достаточно, и чёрная никогда не пересекает красную: минимальный запас 2,2 квадратного сантиметра, на 7,2 метра. Стыки длиной 125 сантиметров, не более 36% стержней в сечении.
-->

---
olho: Приложение · Документы
title: Отчёт и чертежи
apoio: true
quem: João Victor
---

<VisorPdf :docs="[{ nome: 'Лист армирования (A1)', arquivo: 'Entrega4-Folha-Detalhamento.pdf' }, { nome: 'Опалубочный лист (A2)', arquivo: 'Entrega4-Folha-Forma.pdf' }, { nome: 'Отчёт (пакет)', arquivo: 'entrega4-rev3-pacote.pdf' }]" />

<!--
[Приложение · João Victor]

**Слайд приложения** · отвечает: João Victor

Два листа и отчёт, чтобы показывать детали во время вопросов: колесо мыши или щипок для масштаба, перетаскивание для перемещения, стрелки на панели для смены страницы.
-->
