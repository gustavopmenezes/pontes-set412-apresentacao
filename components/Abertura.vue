<script setup lang="ts">
// Abertura narrada: da seção E0 ao perfil, um passo por clique (Slidev: frontmatter `clicks: 6`).
//   a (0) seção E0 sozinha, faixas e acostamentos rotulados, 15,15 m por tabuleiro
//   b (1) seção vai para a esquerda, tabuleiro gêmeo, eixo de simetria, 30,40 m de travessia
//   c (2) perfil do terreno: traçado da linha, depois terra com hachura
//   d (3) água oscilando entre o nível normal (4,65 m) e a cheia (8,87 m); 82 m alagados na cheia
//   e (4) cotas: estacas 0 e 92, 100 m levantados, terreno prolongado nas pontas
//   f (5) solução: P1, P2 e P3 nas estacas 23, 46 e 69, 4 vãos de 23,00 m, tabuleiro no greide
//   g (6) o perfil se alinha ao 3D, a câmera gira e o tráfego entra
// Uso: <Abertura />  (ou <Abertura :passo="5" /> para fixar um passo). No PDF e nas miniaturas: passo f, parado.
// Palco de 920 × 400 px lógicos, escalado para o contêiner. Dados: components/ponte3d/geometria.json.
import { computed, onBeforeUnmount, onMounted, ref } from 'vue'
import { useIsSlideActive, useNav, useSlideContext } from '@slidev/client'
import Ponte3D from './Ponte3D.vue'
import {
  W, H, BASE, X, Y, zTerreno, linhaTerreno, areaTerreno, linhaProlE, linhaProlD, areaProlE, areaProlD,
  acimaTerreno, CMN, CMC, SOBE, xIniPerfil, xFimPerfil, eixos, zPav, zLajeInf, zSof, zApoio, zTravInf,
  blocoTopo, hBloco, encontros, hBarreira, larg, junta, total, xLong, hLaje, viga, nj, SEC_A, SEC_B, eixoX,
  aterroE, aterroD, pistaE, pistaD,
} from './abertura/desenho'

const props = withDefaults(defineProps<{ passo?: number }>(), { passo: undefined })

const { isPrintMode } = useNav()
const { $clicks, $renderContext } = useSlideContext()
const ativo = useIsSlideActive()

// estático: PDF/impressão, miniaturas, e quando o passo vem fixo pela prop (imagem para o PDF)
const estatico = computed(() => isPrintMode.value || !['slide', 'presenter'].includes($renderContext.value) || props.passo !== undefined)
const p = computed(() => {
  if (props.passo !== undefined) return props.passo
  if (estatico.value) return 5 // no PDF: a solução completa, sem o 3D
  return Math.max(0, Math.min(6, Number($clicks.value) || 0))
})
const em = (n: number) => p.value >= n
const so = (n: number) => p.value === n
const entre = (a: number, b: number) => p.value >= a && p.value <= b

// ids únicos (o Slidev monta o mesmo slide mais de uma vez: apresentador, miniaturas)
const uid = `ab${Math.random().toString(36).slice(2, 8)}`

// escala do palco para o contêiner
const caixa = ref<HTMLDivElement>()
const k = ref(1)
const dx = ref(0)
let obs: ResizeObserver | undefined
function ajusta() {
  const el = caixa.value
  if (!el) return
  const w = el.clientWidth || W
  const h = el.clientHeight || H
  k.value = Math.min(w / W, h / H)
  dx.value = (w - W * k.value) / 2
}
onMounted(() => { ajusta(); obs = new ResizeObserver(ajusta); if (caixa.value) obs.observe(caixa.value) })
onBeforeUnmount(() => obs?.disconnect())

// ---------------------------------------------------------------- seção
const sec = computed(() => (p.value === 0 ? SEC_A : SEC_B))
const estiloSec = computed(() => ({ transform: `translate(${sec.value.tx}px, ${sec.value.ty}px) scale(${sec.value.s})` }))
const vigas = xLong.map(viga)
const njExt = nj(0, 1)
const njInt = nj(larg, -1)

// cotas em CAD: linha com traços oblíquos nas pontas
function cota(x1: number, x2: number, y: number): string {
  const t = 4
  return `M ${x1} ${y} H ${x2} M ${x1 - t} ${y + t} L ${x1 + t} ${y - t} M ${x2 - t} ${y + t} L ${x2 + t} ${y - t}`
    + ` M ${x1} ${y - 7} V ${y + 7} M ${x2} ${y - 7} V ${y + 7}`
}
const xa = (m: number) => SEC_A.tx + m * SEC_A.s // posição em px de um ponto da seção no passo a
const cadeiaA = [0.4, 2.9, 6.65, 10.4, 14.15, 14.75].map(xa)
const faixasA = [
  { x: (cadeiaA[0] + cadeiaA[1]) / 2, nome: 'acostamento', v: '2,50' },
  { x: (cadeiaA[1] + cadeiaA[2]) / 2, nome: 'faixa 1', v: '3,75' },
  { x: (cadeiaA[2] + cadeiaA[3]) / 2, nome: 'faixa 2', v: '3,75' },
  { x: (cadeiaA[3] + cadeiaA[4]) / 2, nome: 'faixa 3', v: '3,75' },
]
const xb = (m: number) => SEC_B.tx + m * SEC_B.s

// ---------------------------------------------------------------- perfil e estrutura
const xE = (nome: string) => X(eixos.find(e => e[0] === nome)![1])
const pilares = ['P1', 'P2', 'P3'].map(n => ({
  n, x: xE(n), topo: Y(blocoTopo[n]), base: Y(blocoTopo[n] - hBloco),
}))
const encs = ['E1', 'E2'].map(n => ({ n, x: xE(n), topo: Y(encontros[n].bloco_topo) }))
const vaos = eixos.slice(0, -1).map((e, i) => ({ x1: X(e[1]), x2: X(eixos[i + 1][1]) }))
const yPav = Y(zPav)
const yLaje = Y(zLajeInf)
const ySof = Y(zSof)
const yTravS = Y(zApoio)
const yTravI = Y(zTravInf)
const yBarr = Y(zPav + hBarreira)
const xE1 = xE('E1')
const xE2 = xE('E2')
const xSt = (st: number) => X(st)
const yTer = (st: number) => Y(zTerreno(st))

// ---------------------------------------------------------------- chamadas (estilo vista explodida)
interface Chamada { de: number, ate: number, x: number, y: number, lado: 'e' | 'd' | 'c', texto: string, linhas: number[][][], atraso: number, classe?: string }
const yNormal = Y(CMN)
const yCheia = Y(CMC)
const chamadas: Chamada[] = [
  { de: 0, ate: 0, x: 215, y: 184, lado: 'e', texto: 'barreira 0,40 m', linhas: [[[219, 184], [xa(0.2), 200 - 0.4 * SEC_A.s]]], atraso: 700 },
  { de: 0, ate: 0, x: 215, y: 242, lado: 'e', texto: 'transversina', linhas: [[[219, 242], [xa(1.9), 200 + 1.1 * SEC_A.s]]], atraso: 850 },
  { de: 0, ate: 0, x: 712, y: 204, lado: 'd', texto: 'laje de 25 cm', linhas: [[[708, 204], [xa(larg - 0.15), 200 + 0.12 * SEC_A.s]]], atraso: 1000 },
  { de: 0, ate: 0, x: 712, y: 252, lado: 'd', texto: '6 longarinas I', linhas: [[[708, 252], [xa(xLong[5]) + 2, 200 + 1.5 * SEC_A.s]]], atraso: 1150 },
  { de: 2, ate: 5, x: 430, y: 332, lado: 'c', texto: 'Perfil 4 do terreno', linhas: [[[430, 318], [430, 250], [xSt(10), yTer(10)]]], atraso: 1500 },
  { de: 3, ate: 5, x: 300, y: 205, lado: 'e', texto: 'cheia 8,87 m', linhas: [[[304, 205], [400, 205], [xSt(5), yCheia]]], atraso: 500, classe: 'cheia' },
  { de: 3, ate: 5, x: 300, y: 250, lado: 'e', texto: 'nível normal 4,65 m', linhas: [[[304, 250], [480, 250], [xSt(24.24) + 2, yNormal]]], atraso: 650, classe: 'normal' },
  // uma chamada só para cada par, do lado direito, com seta para os dois lados (E1 e E2)
  { de: 4, ate: 5, x: 912, y: 300, lado: 'e', texto: 'terreno prolongado', linhas: [[[880, 286], [xSt(106), yTer(106)]]], atraso: 900 },
  { de: 5, ate: 5, x: 912, y: 250, lado: 'e', texto: 'aterro de acesso', linhas: [[[860, 236], [xSt(99), yPav + 8]]], atraso: 1100 },
  {
    de: 5, ate: 5, x: 700, y: 332, lado: 'c', texto: 'P1, P2 e P3 no seco no nível normal',
    linhas: pilares.map(pl => [[700, 318], [pl.x, pl.topo + 2]]), atraso: 900,
  },
]
const pts = (l: number[][]) => [...l].reverse().map(q => `${q[0].toFixed(1)},${q[1].toFixed(1)}`).join(' ')
</script>

<template>
  <div ref="caixa" class="abertura" :class="{ estatico, parado: !ativo && !estatico }">
    <div class="palco" :style="{ width: `${W}px`, height: `${H}px`, transform: `translate(${dx}px, 0) scale(${k})`, '--sobe': `${-SOBE}px` }">
      <div class="desenho" :class="{ fora: em(6) }">
        <svg :viewBox="`0 0 ${W} ${H}`" :width="W" :height="H" aria-label="Seção E0 e Perfil 4 com a solução adotada">
          <defs>
            <pattern :id="`${uid}h`" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
              <line x1="0" y1="0" x2="0" y2="9" stroke="#b5a582" stroke-width="1.3" />
            </pattern>
            <pattern :id="`${uid}at`" width="10" height="5" patternUnits="userSpaceOnUse">
              <line x1="0" y1="4.5" x2="10" y2="4.5" stroke="#9c7f52" stroke-width="0.9" />
            </pattern>
            <pattern :id="`${uid}hp`" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
              <line x1="0" y1="0" x2="0" y2="9" stroke="#cdbf9f" stroke-width="1.1" stroke-dasharray="3 3" />
            </pattern>
            <marker :id="`${uid}seta`" markerWidth="7" markerHeight="7" refX="7" refY="3.5" orient="auto-start-reverse">
              <path d="M0 0 L7 3.5 L0 7" fill="#1f2a37" />
            </marker>
            <clipPath :id="`${uid}c`"><path :d="acimaTerreno" /></clipPath>
          </defs>

          <!-- c: terreno levantado (traçado, depois terra) -->
          <g :class="{ on: em(2) }">
            <path class="terra" :d="areaTerreno" fill="#ece3cc" />
            <path class="terra" :d="areaTerreno" :fill="`url(#${uid}h)`" />
          </g>
          <!-- e: terreno prolongado -->
          <g class="vem" :class="{ on: em(4) }">
            <path :d="areaProlE" fill="#f4eee0" /><path :d="areaProlE" :fill="`url(#${uid}hp)`" />
            <path :d="areaProlD" fill="#f4eee0" /><path :d="areaProlD" :fill="`url(#${uid}hp)`" />
            <path :d="linhaProlE" class="lin-terreno prol" /><path :d="linhaProlD" class="lin-terreno prol" />
          </g>

          <!-- d: água, oscilando entre o nível normal e a cheia -->
          <g class="vem" :class="{ on: em(3) }" :clip-path="`url(#${uid}c)`">
            <g class="agua-mov" :class="{ anima: em(3) }">
              <rect :x="xIniPerfil" :y="yNormal" :width="xFimPerfil - xIniPerfil" :height="BASE + 120 - yNormal" fill="#a9cdeb" opacity="0.85" />
              <line :x1="xIniPerfil" :x2="xFimPerfil" :y1="yNormal" :y2="yNormal" stroke="#2c6aa0" stroke-width="2" />
            </g>
            <line :x1="xIniPerfil" :x2="xFimPerfil" :y1="yNormal" :y2="yNormal" class="nivel" />
            <line :x1="xIniPerfil" :x2="xFimPerfil" :y1="yCheia" :y2="yCheia" class="nivel cheia" />
          </g>
          <path class="tracado lin-terreno" :class="{ on: em(2) }" pathLength="1" :d="linhaTerreno" />
          <g class="vem" :class="{ on: em(3) }">
            <path class="cota" :d="cota(xSt(5), xSt(87), 160)" />
            <text :x="553" :y="149" class="t halo">82 m</text>
          </g>

          <!-- e: cotas dos trechos -->
          <g class="vem" :class="{ on: em(4) }">
            <path class="guia" :d="`M ${xE1} ${yTer(0)} V 350 M ${xE2} ${yTer(92)} V 350`" />
            <text :x="xE1" :y="362" class="t">estaca 0</text>
            <text :x="xE2" :y="362" class="t">estaca 92</text>
            <path class="cota" :d="cota(xSt(0), xSt(100), 385)" />
            <text :x="(xSt(0) + xSt(100)) / 2" :y="385" class="t halo">100 m de levantamento</text>
          </g>

          <!-- f: estrutura no perfil, com os aterros de acesso (camadas compactadas) até o greide -->
          <g class="vem" :class="{ on: em(5) }">
            <path :d="aterroE" fill="#d8c29a" stroke="#7a6240" stroke-width="1" /><path :d="aterroE" :fill="`url(#${uid}at)`" />
            <path :d="aterroD" fill="#d8c29a" stroke="#7a6240" stroke-width="1" /><path :d="aterroD" :fill="`url(#${uid}at)`" />
            <path :d="`M ${pistaE[0]} ${yPav} H ${pistaE[1]} M ${pistaD[0]} ${yPav} H ${pistaD[1]}`" stroke="#2b3138" stroke-width="3" />
            <g v-for="pl in pilares" :key="pl.n">
              <path class="estaca" :d="`M ${pl.x - 4} ${pl.base} V ${BASE} M ${pl.x + 4} ${pl.base} V ${BASE}`" />
              <rect :x="pl.x - 8" :y="pl.topo" width="16" :height="pl.base - pl.topo" class="conc2" />
              <rect :x="pl.x - 3" :y="yTravI" width="6" :height="pl.topo - yTravI" class="conc2" />
              <rect :x="pl.x - 6" :y="yTravS" width="12" :height="yTravI - yTravS" class="conc2" />
            </g>
            <g v-for="en in encs" :key="en.n">
              <path class="estaca" :d="`M ${en.x - 4} ${en.topo + 21} V ${BASE} M ${en.x + 4} ${en.topo + 21} V ${BASE}`" />
              <rect :x="en.x - 8" :y="en.topo" width="16" height="21" class="conc2" />
              <rect :x="en.x - 3" :y="yPav" width="6" :height="en.topo - yPav" class="conc2" />
            </g>
            <rect v-for="(v, i) in vaos" :key="`v${i}`" :x="v.x1 + 1" :y="yLaje" :width="v.x2 - v.x1 - 2" :height="ySof - yLaje" class="conc" />
            <rect :x="xE1" :y="yBarr" :width="xE2 - xE1" :height="yPav - yBarr" class="barr" />
            <rect :x="xE1" :y="yPav" :width="xE2 - xE1" :height="yLaje - yPav" class="laje" />
            <text v-for="e in eixos" :key="e[0]" :x="X(e[1])" :y="40" class="t forte">{{ e[0] }}</text>
            <path class="cota" :d="cota(xE1, xE2, 80) + vaos.slice(1).map(v => ` M ${v.x1} 73 V 87`).join('')" />
            <text v-for="(v, i) in vaos" :key="`c${i}`" :x="(v.x1 + v.x2) / 2" :y="67" class="t">23 m</text>
          </g>

          <!-- seção E0 (a: centro; b em diante: esquerda, no greide) -->
          <g class="secao" :style="estiloSec">
            <g>
              <rect :x="xLong[0]" :y="hLaje" :width="xLong[5] - xLong[0]" :height="1.7" class="transv" />
              <polygon v-for="(v, i) in vigas" :key="i" :points="v" class="conc" />
              <rect x="0" y="0" :width="larg" :height="hLaje" class="laje" />
              <rect x="0" y="-0.03" :width="larg" height="0.03" fill="#2b3138" />
              <polygon :points="njExt" class="barr" /><polygon :points="njInt" class="barr" />
            </g>
            <g class="vem" :class="{ on: em(1) }" :transform="`translate(${total} 0) scale(-1 1)`">
              <rect :x="xLong[0]" :y="hLaje" :width="xLong[5] - xLong[0]" :height="1.7" class="transv" />
              <polygon v-for="(v, i) in vigas" :key="i" :points="v" class="conc" />
              <rect x="0" y="0" :width="larg" :height="hLaje" class="laje" />
              <rect x="0" y="-0.03" :width="larg" height="0.03" fill="#2b3138" />
              <polygon :points="njExt" class="barr" /><polygon :points="njInt" class="barr" />
            </g>
          </g>

          <!-- a: faixas, acostamentos e largura de um tabuleiro -->
          <g class="vem" :class="{ on: so(0) }">
            <path class="cota" :d="`M ${cadeiaA[0]} 145 H ${cadeiaA[5]}` + cadeiaA.map(x => ` M ${x} 139 V 151`).join('')" />
            <g v-for="f in faixasA" :key="f.nome">
              <text :x="f.x" :y="104" class="t forte">{{ f.nome }}</text>
              <text :x="f.x" :y="128" class="t">{{ f.v }}</text>
            </g>
            <text :x="cadeiaA[5] + 14" :y="104" class="t forte ini">acostamento interno</text>
            <text :x="cadeiaA[5] + 14" :y="128" class="t ini">0,60</text>
            <path class="cota" :d="cota(xa(0), xa(larg), 290)" />
            <text :x="xa(larg / 2)" :y="312" class="t forte">15,15 m por tabuleiro</text>
          </g>

          <!-- b: eixo de simetria e larguras -->
          <g class="vem" :class="{ on: em(1) }">
            <line :x1="eixoX" :x2="eixoX" y1="34" y2="157" class="eixo" />
            <!-- símbolo de simetria como no desenho da seção do roteiro: duas hastes cruzadas no eixo, cada uma com um triângulo aberto na ponta -->
            <g class="simetria" :transform="`translate(${eixoX} 40)`">
              <line x1="-11" y1="-14" x2="9" y2="12" /><line x1="11" y1="-14" x2="-9" y2="12" />
              <polygon points="-18,-17 -7,-12 -16,-29" /><polygon points="18,-17 7,-12 16,-29" />
            </g>
            <text :x="eixoX + 22" :y="20" class="t ini simetria-rot">simetria</text>
            <path class="cota" :d="cota(xb(0), xb(larg), 80) + cota(xb(larg + junta), xb(total), 80)" />
            <text :x="xb(larg / 2)" :y="67" class="t">15,15 m</text>
            <text :x="xb(larg + junta + larg / 2)" :y="67" class="t">15,15 m</text>
            <path class="cota" :d="cota(xb(0), xb(total), 150)" />
            <text :x="eixoX" :y="170" class="t forte halo">30,40 m de travessia</text>
          </g>

          <!-- linhas de chamada -->
          <g v-for="(c, i) in chamadas" :key="`l${i}`" class="lider" :class="{ on: entre(c.de, c.ate) }" :style="{ '--atraso': `${c.atraso}ms` }">
            <polyline v-for="(l, j) in c.linhas" :key="j" :points="pts(l)" pathLength="1"
              :marker-start="`url(#${uid}seta)`" />
          </g>
        </svg>

        <!-- rótulos das chamadas, em HTML (mesmo estilo do popup de hover do Ponte3D) -->
        <div
          v-for="(c, i) in chamadas" :key="`r${i}`" class="chamada" :class="[`lado-${c.lado}`, { on: entre(c.de, c.ate) }]"
          :style="{ left: `${c.x}px`, top: `${c.y}px`, '--atraso': `${c.atraso + 250}ms` }"
        >
          <div class="caixa-ch" :class="[c.classe, { anima: em(3) && c.classe }]">{{ c.texto }}</div>
        </div>
      </div>

      <!-- g: o 3D -->
      <Transition name="tres">
        <div v-if="em(6) && !estatico" class="tres">
          <Ponte3D destaque />
        </div>
      </Transition>
    </div>
  </div>
</template>

<style scoped>
.abertura { position: relative; width: 100%; height: 100%; min-height: 0; overflow: hidden; }
.palco { position: absolute; left: 0; top: 0; transform-origin: 0 0; }
.desenho { position: absolute; inset: 0; transition: opacity 0.65s ease; }
.desenho.fora { opacity: 0; pointer-events: none; }
.palco svg { position: absolute; left: 0; top: 0; overflow: visible; }

/* aparecer e sumir por passo */
.vem { opacity: 0; transition: opacity 0.45s ease; }
.vem.on { opacity: 1; transition: opacity 0.7s ease 0.15s; }

/* seção: desliza do centro para a esquerda */
.secao { transition: transform 0.9s cubic-bezier(0.45, 0, 0.2, 1); }
.secao * { vector-effect: non-scaling-stroke; }
.conc { fill: #9ba3ad; stroke: #1f2a37; stroke-width: 1.2; }
.conc2 { fill: #8e96a1; stroke: #1f2a37; stroke-width: 1.1; }
.laje { fill: #6d7682; stroke: #1f2a37; stroke-width: 1.2; }
.barr { fill: #d3d7dc; stroke: #1f2a37; stroke-width: 1.1; }
.transv { fill: #d9dde2; stroke: #8e96a1; stroke-width: 1; }

/* terreno: primeiro a linha, depois a terra */
.lin-terreno { fill: none; stroke: #5b4a2f; stroke-width: 2.4; stroke-linejoin: round; }
.lin-terreno.prol { stroke-dasharray: 7 5; stroke-width: 2; }
.tracado { stroke-dasharray: 1; stroke-dashoffset: 1; transition: stroke-dashoffset 0.4s ease; }
.tracado.on { stroke-dashoffset: 0; transition: stroke-dashoffset 1.4s ease 0.1s; }
.terra { opacity: 0; transition: opacity 0.3s ease; }
.on > .terra { opacity: 1; transition: opacity 0.8s ease 1.3s; }

/* água */
.nivel { stroke: #2c6aa0; stroke-width: 1.4; opacity: 0.55; }
.nivel.cheia { stroke-dasharray: 9 6; opacity: 0.9; }
.agua-mov.anima { animation: agua 14s ease-in-out infinite; }
@keyframes agua {
  0%, 28% { transform: translateY(0); }
  45%, 62% { transform: translateY(var(--sobe)); }
  80%, 100% { transform: translateY(0); }
}

/* cotas e textos */
.cota { fill: none; stroke: #1f2a37; stroke-width: 1.1; }
.guia { fill: none; stroke: #6b7280; stroke-width: 1; stroke-dasharray: 4 4; }
.estaca { fill: none; stroke: #6b7280; stroke-width: 1.4; stroke-dasharray: 5 4; }
.eixo { stroke: #1f2a37; stroke-width: 1.3; }
.simetria line, .simetria polygon { fill: none; stroke: #1f2a37; stroke-width: 1.3; stroke-linejoin: round; }
.t { font-size: 18px; font-weight: 500; fill: #1f2a37; text-anchor: middle; dominant-baseline: central; }
.t.forte { font-weight: 700; }
.t.ini { text-anchor: start; }
.t.halo { paint-order: stroke; stroke: #fff; stroke-width: 7px; stroke-linejoin: round; }

/* linhas de chamada: desenham da peça para fora, o rótulo vem depois */
.lider polyline { opacity: 0; fill: none; stroke: #1f2a37; stroke-width: 1.3; stroke-dasharray: 1; stroke-dashoffset: 1; transition: stroke-dashoffset 0.2s ease; }
.lider.on polyline { opacity: 1; stroke-dashoffset: 0; transition: stroke-dashoffset 0.45s ease var(--atraso), opacity 0.12s ease var(--atraso); }
.chamada { position: absolute; pointer-events: none; opacity: 0; transition: opacity 0.2s ease, translate 0.2s ease; translate: 0 5px; }
.chamada.on { opacity: 1; translate: 0 0; transition: opacity 0.35s ease var(--atraso), translate 0.35s ease var(--atraso); }
.chamada.lado-e { transform: translate(-100%, -50%); }
.chamada.lado-d { transform: translate(0, -50%); }
.chamada.lado-c { transform: translate(-50%, -50%); }
.caixa-ch {
  white-space: nowrap; font-size: 18px; line-height: 1.2; padding: 3px 9px;
  color: #fff; background: #1f2a37; border-radius: 2px;
}
/* realce do nível em que a água está (em sincronia com a água) */
.caixa-ch.cheia, .caixa-ch.normal { background: #235f96; }
.caixa-ch.cheia.anima { animation: realce-cheia 14s ease-in-out infinite; }
.caixa-ch.normal.anima { animation: realce-normal 14s ease-in-out infinite; }
@keyframes realce-cheia { 0%, 30% { opacity: 0.5; } 45%, 62% { opacity: 1; } 78%, 100% { opacity: 0.5; } }
@keyframes realce-normal { 0%, 30% { opacity: 1; } 45%, 62% { opacity: 0.5; } 78%, 100% { opacity: 1; } }

/* parado (slide fora da tela) e estático (PDF, miniaturas) */
.parado * { animation-play-state: paused !important; }
.estatico * { transition: none !important; animation: none !important; }

/* 3D */
.tres { position: absolute; inset: 0; }
.tres-enter-active { transition: opacity 0.65s ease; }
.tres-leave-active { transition: opacity 0.3s ease; }
.tres-enter-from, .tres-leave-to { opacity: 0; }
</style>
