<script setup lang="ts">
// Custo da ponte por m² × vão, uma curva por altura de viga (estudo paramétrico, mesmos dados da superfície):
// os pontos entram um a um e as linhas os ligam, para mostrar que são curvas (a perspectiva da superfície engana).
// Em cinza tracejado, as alturas em que o gabarito na cheia não fecha. O adotado (23 m, 1,95 m) em destaque.
// No PDF: tudo desenhado, sem animação.
import { computed, ref } from 'vue'
import { useIsSlideActive, useNav, useSlideContext } from '@slidev/client'
import D from './superficie/dados.json'

const { isPrintMode } = useNav()
const { $renderContext } = useSlideContext()
const ativo = useIsSlideActive()
const anima = computed(() => ativo.value && !isPrintMode.value && ['slide', 'presenter'].includes($renderContext.value))

const W = 600, H = 400
const M = { e: 74, d: 150, t: 18, b: 56 }
const X0 = 10, X1 = 24
// eixo y troca entre 4 grandezas do mesmo estudo (botões só ao vivo; no PDF, o custo por m²)
const METRICAS = [
  { k: 'custo', nome: 'R$/m²', eixo: 'R$ por m² de tabuleiro', y0: 1550, y1: 2600, ticks: [1600, 2000, 2400], fmt: (v: number) => `R$ ${br(v)}` },
  { k: 'taxa', nome: 'kg/m³', eixo: 'aço da longarina, kg/m³', y0: 115, y1: 185, ticks: [120, 150, 180], fmt: (v: number) => `${br(v)} kg/m³` },
  { k: 'esp', nome: 'cm', eixo: 'espessura média, cm', y0: 58, y1: 86, ticks: [60, 70, 80], fmt: (v: number) => `${br(v, 1)} cm` },
  { k: 'custo_m', nome: 'R$/m', eixo: 'R$ por metro de longarina', y0: 1400, y1: 2150, ticks: [1500, 1800, 2100], fmt: (v: number) => `R$ ${br(v)}/m` },
] as const
const mi = ref(0)
const met = computed(() => METRICAS[isPrintMode.value ? 0 : mi.value])
const x = (v: number) => M.e + (v - X0) / (X1 - X0) * (W - M.e - M.d)
const y = (c: number) => H - M.b - (c - met.value.y0) / (met.value.y1 - met.value.y0) * (H - M.t - M.b)
const ALT = [1.5, 1.65, 1.8, 1.95, 2.55]
const ROTULO: Record<number, string> = { 1.5: 'h 1,50', 2.55: 'h 2,55' }
type Pt = { vao: number, custo: number }
const curvas = computed(() => ALT.map((h) => {
  const pts = (D.celulas as any[]).filter(c => c.h === h && c.custo != null && c.passa && c.vao <= 23).map(c => ({ vao: c.vao, custo: c[met.value.k] })) as Pt[]
  pts.sort((a, b) => b.vao - a.vao)
  const viavel = (D.celulas as any[]).some(c => c.h === h && c.viavel)
  return { h, pts, viavel }
}))
let k = 0
const atrasos = curvas.value.map(c => c.pts.map(() => 0.15 + 0.22 * k++))
const br = (v: number, d = 0) => v.toLocaleString('pt-BR', { minimumFractionDigits: d, maximumFractionDigits: d })
const caminho = (pts: Pt[]) => pts.map((p, i) => `${i ? 'L' : 'M'}${x(p.vao).toFixed(1)},${y(p.custo).toFixed(1)}`).join(' ')
const fimLinhas = 0.15 + 0.22 * k
const ADOT = (D as any).adotado as Record<string, number>
// faixa recomendada de esbeltez L/h de 10 a 15 (Aula 1, slide 81; El Debs e Takeya, Tab. 4.2) para a altura adotada:
// com h = 1,95 m, L de 19,5 a 29 m; o gráfico vai até 24 m, então a faixa segue até a borda
const LMIN = 10 * 1.95
</script>

<template>
  <div class="caixa-curvas">
  <div v-if="!isPrintMode" class="metricas" @click.stop><button v-for="(m, i) in METRICAS" :key="m.k" :class="{ on: i === mi }" @click.stop="mi = i">{{ m.nome }}</button></div>
  <svg class="curvas" :class="{ anima }" :viewBox="`0 0 ${W} ${H}`" role="img"
    aria-label="Custo da ponte por metro quadrado em função do vão, uma curva por altura da viga">
    <g class="eixos">
      <line :x1="M.e" :y1="H - M.b" :x2="W - M.d + 10" :y2="H - M.b" />
      <line :x1="M.e" :y1="M.t" :x2="M.e" :y2="H - M.b" />
      <g v-for="v in [11.5, 15.3, 18.4, 23]" :key="v">
        <line :x1="x(v)" :x2="x(v)" :y1="H - M.b" :y2="H - M.b + 5" />
        <text :x="x(v)" :y="H - M.b + 24" class="t">{{ br(v, v === 23 ? 0 : 1) }}</text>
      </g>
      <text :x="(M.e + W - M.d) / 2" :y="H - 6" class="t">vão (m)</text>
      <g v-for="c in met.ticks" :key="c">
        <line :x1="M.e - 5" :x2="W - M.d" :y1="y(c)" :y2="y(c)" class="grade" />
        <text :x="M.e - 8" :y="y(c) + 6" class="t fim">{{ br(c) }}</text>
      </g>
      <text :x="M.e + 6" :y="M.t + 4" class="t ini">{{ met.eixo }}</text>
    </g>
    <g class="lambda" :style="{ animationDelay: `${fimLinhas + 0.5}s` }">
      <rect :x="x(LMIN)" :y="M.t + 26" :width="x(X1) - x(LMIN)" :height="H - M.b - M.t - 26" />
      <line :x1="x(LMIN)" :x2="x(LMIN)" :y1="M.t + 26" :y2="H - M.b" />
      <text :x="x(LMIN) + 6" :y="M.t + 50" class="t ini lam">10 ≤ L/h ≤ 15</text>
      <text :x="x(LMIN) + 6" :y="M.t + 72" class="t ini lam2">Aula 1; com h 1,95: L ≥ 19,5 m</text>
    </g>
    <g v-for="(c, i) in curvas" :key="c.h" :class="['curva', { inviavel: !c.viavel, nossa: c.h === 1.95 }]">
      <path :d="caminho(c.pts)" pathLength="1" :style="{ animationDelay: `${fimLinhas + 0.1 * i}s` }" />
      <circle v-for="(p, j) in c.pts" :key="j" :cx="x(p.vao)" :cy="y(p.custo)" r="4.5" :style="{ animationDelay: `${atrasos[i][j]}s` }" />
      <text v-if="ROTULO[c.h]" :x="x(c.pts[0].vao) + 8" :y="y(c.pts[0].custo) + (c.h === 1.5 ? 28 : 6)" class="t ini rot" :style="{ animationDelay: `${fimLinhas + 0.1 * i}s` }">{{ ROTULO[c.h] }}</text>
    </g>
    <g class="adotado" :style="{ animationDelay: `${fimLinhas + 0.9}s` }">
      <circle :cx="x(23)" :cy="y(ADOT[met.k])" r="9" />
      <text :x="x(23) + 14" :y="y(ADOT[met.k]) + 6" class="t ini forte">h 1,95: {{ met.fmt(ADOT[met.k]) }}</text>
    </g>
  </svg>
  </div>
</template>

<style scoped>
.caixa-curvas { position: relative; width: 100%; height: 100%; }
.curvas { width: 100%; height: 100%; display: block; }
.metricas { position: absolute; right: 0; bottom: 2px; display: flex; gap: 4px; z-index: 2; }
.metricas button { font: 600 13px 'Source Sans 3', sans-serif; padding: 2px 7px; border: 1px solid #c9ced6; border-radius: 3px; background: #fff; color: #4b5563; cursor: pointer; }
.metricas button.on { background: #1f2a37; color: #fff; border-color: #1f2a37; }
.t { font-size: 18px; fill: #1f2a37; text-anchor: middle; font-family: 'Source Sans 3', sans-serif; }
.t.fim { text-anchor: end; }
.t.ini { text-anchor: start; }
.t.forte { font-weight: 700; fill: #c0392b; }
.eixos line { stroke: #1f2a37; stroke-width: 1.2; }
.eixos line.grade { stroke: #e3e6ea; }
.curva path { fill: none; stroke: #1f2a37; stroke-width: 2.2; }
.curva circle { fill: #1f2a37; }
.curva.inviavel path { stroke: #9aa3ad; stroke-dasharray: 0.02 0.012; }
.curva.inviavel circle { fill: #9aa3ad; }
.curva.inviavel .rot { fill: #8a929c; }
.curva.nossa path { stroke: #c0392b; stroke-width: 3; }
.curva.nossa circle { fill: #c0392b; }
.curva.nossa .rot { fill: #c0392b; font-weight: 700; }
.lambda rect { fill: #c0392b; opacity: 0.08; }
.lambda line { stroke: #c0392b; stroke-width: 1.5; stroke-dasharray: 5 4; }
.lambda .lam { fill: #c0392b; font-weight: 700; }
.lambda .lam2 { fill: #c0392b; font-size: 15px; }
.anima .lambda { animation: some 0.6s ease-in both; }
.adotado circle { fill: none; stroke: #c0392b; stroke-width: 2.5; }
.anima .curva circle { animation: aparece 0.35s ease-out both; }
.anima .curva path { stroke-dasharray: 1; animation: traca 1.2s ease-in-out both; }
.anima .curva.inviavel path { stroke-dasharray: 0.02 0.012; animation: some 0.8s ease-in both; }
.anima .curva .rot, .anima .adotado { animation: some 0.6s ease-in both; }
@keyframes aparece { from { opacity: 0; transform: translateY(-14px); } to { opacity: 1; transform: none; } }
@keyframes traca { from { stroke-dashoffset: 1; } to { stroke-dashoffset: 0; } }
@keyframes some { from { opacity: 0; } to { opacity: 1; } }
.curva circle { transform-box: fill-box; transform-origin: center; }
</style>
