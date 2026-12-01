<script setup lang="ts">
// Visor de PDF para as perguntas (pdf.js empacotado localmente, sem CDN): abas por documento, páginas,
// zoom pela roda, por pinça ou pelos botões +/−, e arrastar com a mão para mover. Os PDFs ficam em public/.
// No PDF do deck: só a lista dos documentos.
import { computed, nextTick, onBeforeUnmount, ref, shallowRef, watch } from 'vue'
import { useIsSlideActive, useNav, useSlideContext } from '@slidev/client'
import * as pdfjs from 'pdfjs-dist'
import workerUrl from 'pdfjs-dist/build/pdf.worker.min.mjs?url'
import { raizSite, tr } from './i18n'

pdfjs.GlobalWorkerOptions.workerSrc = workerUrl

const props = defineProps<{ docs: { nome: string, arquivo: string }[] }>()
const { isPrintMode } = useNav()
const { $renderContext } = useSlideContext()
const ativo = useIsSlideActive()
const vivo = computed(() => ativo.value && !isPrintMode.value && ['slide', 'presenter'].includes($renderContext.value))
const base = raizSite()

const aba = ref(0)
const pagina = ref(1)
const nPaginas = ref(0)
const zoom = ref(1)               // 1 = página inteira na largura do visor
const dx = ref(0)
const dy = ref(0)
const carregando = ref(false)
const caixa = ref<HTMLDivElement>()
const tela = ref<HTMLCanvasElement>()
const doc = shallowRef<any>()
let tarefa: any
let espera: ReturnType<typeof setTimeout> | undefined

async function abre() {
  carregando.value = true
  try {
    doc.value?.destroy?.()
    doc.value = await pdfjs.getDocument(`${base}${props.docs[aba.value].arquivo}`).promise
    nPaginas.value = doc.value.numPages
    pagina.value = 1
    zoom.value = 1
    dx.value = dy.value = 0
    await desenha()
  }
  finally { carregando.value = false }
}

async function desenha() {
  if (!doc.value || !tela.value || !caixa.value) return
  const pg = await doc.value.getPage(pagina.value)
  const v1 = pg.getViewport({ scale: 1 })
  const larg = caixa.value.clientWidth
  const alt = caixa.value.clientHeight
  const ajuste = Math.min(larg / v1.width, alt / v1.height)
  const escalaTela = caixa.value.getBoundingClientRect().width / larg || 1
  const dpr = Math.min(3, (window.devicePixelRatio || 1) * escalaTela)
  const vp = pg.getViewport({ scale: ajuste * zoom.value * dpr })
  const c = tela.value
  c.width = Math.floor(vp.width)
  c.height = Math.floor(vp.height)
  c.style.width = `${vp.width / dpr}px`
  c.style.height = `${vp.height / dpr}px`
  tarefa?.cancel?.()
  tarefa = pg.render({ canvasContext: c.getContext('2d')!, viewport: vp })
  try { await tarefa.promise } catch { /* cancelado */ }
}
function redesenha() { if (espera) clearTimeout(espera); espera = setTimeout(desenha, 120) }

function zoomEm(f: number, px?: number, py?: number) {
  const z0 = zoom.value
  const z1 = Math.min(12, Math.max(0.5, z0 * f))
  if (caixa.value && px !== undefined && py !== undefined) {
    // mantém o ponto sob o cursor no lugar
    dx.value = px - (px - dx.value) * (z1 / z0)
    dy.value = py - (py - dy.value) * (z1 / z0)
  }
  zoom.value = z1
  redesenha()
}
function roda(e: WheelEvent) {
  e.preventDefault()
  e.stopPropagation()
  const r = caixa.value!.getBoundingClientRect()
  const k = r.width / caixa.value!.clientWidth || 1
  zoomEm(e.deltaY < 0 ? 1.15 : 1 / 1.15, (e.clientX - r.left) / k, (e.clientY - r.top) / k)
}
// arrastar com a mão e pinça (dois dedos)
const toques = new Map<number, { x: number, y: number }>()
let distPinca = 0
function desce(e: PointerEvent) {
  (e.target as HTMLElement).setPointerCapture?.(e.pointerId)
  toques.set(e.pointerId, { x: e.clientX, y: e.clientY })
  if (toques.size === 2) { const [a, b] = [...toques.values()]; distPinca = Math.hypot(a.x - b.x, a.y - b.y) }
  e.stopPropagation()
}
function move(e: PointerEvent) {
  const ant = toques.get(e.pointerId)
  if (!ant) return
  const k = caixa.value!.getBoundingClientRect().width / caixa.value!.clientWidth || 1
  if (toques.size === 1) { dx.value += (e.clientX - ant.x) / k; dy.value += (e.clientY - ant.y) / k }
  toques.set(e.pointerId, { x: e.clientX, y: e.clientY })
  if (toques.size === 2) {
    const [a, b] = [...toques.values()]
    const d = Math.hypot(a.x - b.x, a.y - b.y)
    if (distPinca) zoomEm(d / distPinca)
    distPinca = d
  }
}
function sobe(e: PointerEvent) { toques.delete(e.pointerId); distPinca = 0 }
function vai(n: number) { pagina.value = Math.min(nPaginas.value, Math.max(1, pagina.value + n)); dx.value = dy.value = 0; zoom.value = 1; desenha() }
function reinicia() { zoom.value = 1; dx.value = dy.value = 0; desenha() }

watch(aba, () => { if (vivo.value) abre() })
watch(vivo, async (v) => { if (v) { await nextTick(); abre() } }, { immediate: true })
onBeforeUnmount(() => { tarefa?.cancel?.(); doc.value?.destroy?.() })
</script>

<template>
  <div class="visor">
    <template v-if="vivo">
      <div class="barra">
        <button v-for="(d, i) in docs" :key="d.arquivo" class="aba" :class="{ on: i === aba }" @click.stop="aba = i">{{ d.nome }}</button>
        <span class="esp" />
        <button @click.stop="vai(-1)" :disabled="pagina <= 1">‹</button>
        <span class="pag">{{ pagina }} / {{ nPaginas }}</span>
        <button @click.stop="vai(1)" :disabled="pagina >= nPaginas">›</button>
        <button @click.stop="zoomEm(1 / 1.3)">−</button>
        <span class="pag">{{ Math.round(zoom * 100) }}%</span>
        <button @click.stop="zoomEm(1.3)">+</button>
        <button @click.stop="reinicia">inteira</button>
      </div>
      <div ref="caixa" class="area" @wheel="roda" @pointerdown="desce" @pointermove="move" @pointerup="sobe" @pointercancel="sobe"
        @keydown.stop>
        <canvas ref="tela" :style="{ transform: `translate(${dx}px, ${dy}px)` }" />
        <div v-if="carregando" class="aviso">abrindo…</div>
      </div>
    </template>
    <ul v-else class="lista">
      <li v-for="d in docs" :key="d.arquivo"><b>{{ d.nome }}</b>: abre ao vivo, com zoom e arrastar ({{ d.arquivo }})</li>
    </ul>
  </div>
</template>

<style scoped>
.visor { display: flex; flex-direction: column; width: 100%; height: 100%; min-height: 0; }
.barra { display: flex; align-items: center; gap: 6px; padding-bottom: 6px; font-size: 18px; }
.barra button { font: inherit; font-size: 18px; padding: 2px 10px; border: 1.5px solid #c9ced6; background: #fafbfc; color: #1f2a37; cursor: pointer; border-radius: 3px; }
.barra button:disabled { opacity: 0.4; cursor: default; }
.barra .aba.on { background: #1f2a37; color: #fff; border-color: #1f2a37; }
.barra .esp { flex: 1 1 auto; }
.barra .pag { min-width: 56px; text-align: center; font-variant-numeric: tabular-nums; }
.area { position: relative; flex: 1 1 0; min-height: 0; overflow: hidden; background: #e9ecef; cursor: grab; touch-action: none; }
.area:active { cursor: grabbing; }
.area canvas { position: absolute; left: 0; top: 0; box-shadow: 0 1px 4px rgba(0, 0, 0, 0.25); background: #fff; }
.aviso { position: absolute; left: 8px; top: 8px; font-size: 18px; color: #3b4452; }
.lista { font-size: 20px; }
</style>
