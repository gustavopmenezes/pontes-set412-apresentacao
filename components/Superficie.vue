<script setup lang="ts">
// Superfície de custo do estudo paramétrico: custo da ponte por m² de tabuleiro (com montagem e infraestrutura por
// hipótese) em função do vão e da altura da longarina, com 6 longarinas e a seção da entrega. Mesmo recorte do mapa
// public/img/s-estudo-mapa.png. Dados em components/superficie/dados.json (figuras-slide/superficie_dados.py).
//
// Uso no slide:  <div style="width:600px; height:400px;"><Superficie /></div>
// O contêiner define o tamanho; o componente ocupa 100% dele.
//
// Gira sozinho, devagar, de um lado para o outro; ao arrastar com o mouse a rotação automática para e o arraste manda.
// Rótulos, legenda e a chamada do ponto adotado são HTML/SVG por cima do canvas, com 18 px lógicos.
// No PDF e nas miniaturas entra a imagem estática public/img/superficie.png (mesma superfície, mesmos rótulos).
// O WebGL só existe no slide ativo: ao sair dele o contexto é liberado; ao voltar, religa.
import { DPR_LEVE, LEVE } from './leve'
import { computed, onBeforeUnmount, onMounted, ref, shallowRef, watch } from 'vue'
import { useIsSlideActive, useNav, useSlideContext } from '@slidev/client'
import * as THREE from 'three'
import { OrbitControls } from 'three/examples/jsm/controls/OrbitControls.js'
import { CENTRO, criaCena, D, fmt, RAIO, type Cena } from './superficie/cena'

const { isPrintMode } = useNav()
const { $renderContext } = useSlideContext()
const ativo = useIsSlideActive()
const base = import.meta.env.BASE_URL
const estatico = computed(() => isPrintMode.value || !['slide', 'presenter'].includes($renderContext.value))

const caixa = ref<HTMLDivElement>()
const tela = ref<HTMLCanvasElement>()
const pronto = ref(false)
const semWebgl = ref(false)
const geracao = ref(0)
interface RotTela { x: number, y: number, texto: string, classe: string }
const sobre = shallowRef<{ rot: RotTela[], ax: number, ay: number, cx: number, cy: number, w: number, h: number }>({ rot: [], ax: 0, ay: 0, cx: 0, cy: 0, w: 1, h: 1 })
const caixaChamada = ref<HTMLDivElement>()

const A = D.adotado
const chamada = `adotado: ${fmt(A.vao, 2)} m, ${fmt(A.h, 2)} m, R$ ${fmt(Math.round(A.custo!))}/m²`

let renderer: THREE.WebGLRenderer | undefined
let camera: THREE.PerspectiveCamera | undefined
let cena: Cena | undefined
let controles: OrbitControls | undefined
let observador: ResizeObserver | undefined
let quadro = 0
let relogio = 0
let anterior = 0
let automatico = true
let azFixo: number | undefined
const AZ0 = 14           // graus: câmera à frente e um pouco à direita
const EL0 = 27
const RAD = Math.PI / 180
// a câmera mira um pouco à direita do centro (x menor = direita da tela): o gráfico fica à esquerda e sobra canto para a legenda
const ALVO = CENTRO.clone().add(new THREE.Vector3(-1.0, 0, 0.3))

function posiciona(az: number, el: number) {
  if (!camera) return
  const d = RAIO / Math.sin(camera.fov * RAD / 2) * 0.95
  camera.position.set(
    ALVO.x + d * Math.sin(az * RAD) * Math.cos(el * RAD),
    ALVO.y + d * Math.sin(el * RAD),
    ALVO.z - d * Math.cos(az * RAD) * Math.cos(el * RAD),
  )
  camera.lookAt(ALVO)
}

function projeta() {
  if (!camera || !cena || !caixa.value) return
  const w = caixa.value.clientWidth
  const h = caixa.value.clientHeight
  const v = new THREE.Vector3()
  const tela2 = (p: THREE.Vector3) => { v.copy(p).project(camera!); return [(v.x + 1) / 2 * w, (1 - v.y) / 2 * h] }
  const lim = (x: number, a: number, b: number) => Math.min(b, Math.max(a, x))
  const rot = cena.rotulos.map((r) => {
    const [x, y] = tela2(r.pos)
    // largura aproximada do texto a 18 px (9,5 px por caractere), para o rótulo não sair do contêiner
    const lw = r.texto.length * 9.5
    const x0 = r.classe.includes('esq') ? 4 : r.classe.includes('dir') ? lw + 4 : lw / 2 + 4
    const x1 = r.classe.includes('esq') ? w - lw - 4 : r.classe.includes('dir') ? w - 4 : w - lw / 2 - 4
    return { x: lim(x, x0, x1), y: lim(y, 12, h - 12), texto: r.texto, classe: r.classe }
  })
  const [ax, ay] = tela2(cena.adotado)
  const ch = caixaChamada.value
  const cx = ch ? ch.offsetLeft + 22 : w / 2
  const cy = ch ? ch.offsetTop + ch.offsetHeight : 40
  sobre.value = { rot, ax, ay, cx, cy, w, h }
}

function desenha() {
  if (!renderer || !camera || !cena) return
  if (automatico) {
    const az = azFixo ?? AZ0 + 14 * Math.sin(relogio * 2 * Math.PI / 24)
    posiciona(az, EL0)
    controles?.target.copy(ALVO)
  }
  else {
    controles?.update()
  }
  renderer.render(cena.cena, camera)
  projeta()
}

function laco(agora: number) {
  quadro = 0
  if (!ativo.value || estatico.value) return
  relogio += Math.min(0.1, (agora - anterior) / 1000)
  anterior = agora
  desenha()
  quadro = requestAnimationFrame(laco)
}

function ajusta() {
  if (!renderer || !camera || !caixa.value) return
  const w = caixa.value.clientWidth
  const h = caixa.value.clientHeight
  if (!w || !h) return
  const escala = caixa.value.getBoundingClientRect().width / w || 1
  const dpr = Math.min(window.devicePixelRatio || 1, 1.5) * escala
  renderer.setPixelRatio(LEVE ? Math.min(DPR_LEVE, dpr) : Math.max(1, Math.min(dpr, Math.sqrt(2.4e6 / (w * h)))))
  renderer.setSize(w, h, false)
  camera.aspect = w / h
  camera.updateProjectionMatrix()
  desenha()
}

function inicia() {
  if (renderer || estatico.value || !ativo.value || !tela.value) return
  try {
    renderer = new THREE.WebGLRenderer({ canvas: tela.value, antialias: true, powerPreference: 'low-power' })
  }
  catch {
    renderer = undefined
    semWebgl.value = true
    return
  }
  renderer.outputColorSpace = THREE.SRGBColorSpace
  camera = new THREE.PerspectiveCamera(30, 1.5, 0.5, 200)
  cena = criaCena()
  automatico = true
  posiciona(AZ0, EL0)
  controles = new OrbitControls(camera, tela.value)
  controles.target.copy(ALVO)
  controles.enableZoom = false
  controles.enablePan = false
  controles.enableDamping = false
  controles.minPolarAngle = 30 * RAD
  controles.maxPolarAngle = 72 * RAD
  // giro limitado a 35° para cada lado da vista de frente: além disso os eixos ficam ilegíveis
  controles.minAzimuthAngle = Math.PI - 35 * RAD
  controles.maxAzimuthAngle = Math.PI + 35 * RAD
  controles.addEventListener('start', () => { automatico = false })
  observador = new ResizeObserver(ajusta)
  observador.observe(caixa.value!)
  ajusta()
  pronto.value = true
  anterior = performance.now()
  quadro = requestAnimationFrame(laco)
  // para gerar a imagem estática: window.__superficie.fixa(14) e captura do elemento
  ;(window as any).__superficie = {
    fixa(az?: number) { azFixo = az; automatico = true; desenha() },
    relogio: () => relogio,
    automatico: () => automatico,
  }
}

function encerra() {
  if (quadro) cancelAnimationFrame(quadro)
  quadro = 0
  observador?.disconnect()
  observador = undefined
  controles?.dispose()
  controles = undefined
  cena?.descarta()
  cena = undefined
  if (renderer) {
    renderer.dispose()
    renderer.forceContextLoss()
    renderer = undefined
    geracao.value++       // contexto perdido não volta no mesmo canvas
  }
  camera = undefined
  pronto.value = false
}

onMounted(inicia)
onBeforeUnmount(encerra)
watch(ativo, (v) => { if (v) requestAnimationFrame(inicia); else encerra() })
watch(estatico, (v) => { if (v) encerra(); else requestAnimationFrame(inicia) })
</script>

<template>
  <div ref="caixa" class="superficie">
    <img v-if="estatico || semWebgl || !pronto" class="estatica" :src="`${base}img/superficie.png`"
      alt="Superfície do custo da ponte por metro quadrado em função do vão e da altura da longarina">
    <template v-if="!estatico && !semWebgl">
      <canvas :key="geracao" v-show="pronto" ref="tela" />
      <template v-if="pronto">
        <div v-for="(r, i) in sobre.rot" :key="i" class="rot" :class="r.classe" :style="{ left: `${r.x}px`, top: `${r.y}px` }">{{ r.texto }}</div>
        <svg class="chamada-linha" :viewBox="`0 0 ${sobre.w} ${sobre.h}`" preserveAspectRatio="none">
          <polyline :points="`${sobre.cx},${sobre.cy} ${sobre.ax},${sobre.ay}`" />
          <circle :cx="sobre.ax" :cy="sobre.ay" r="5" />
        </svg>
        <div ref="caixaChamada" class="chamada">{{ chamada }}</div>
        <div class="legenda">
          <div><i class="viavel" />viável</div>
          <div><i class="gabarito" />gabarito não fecha</div>
          <div><i class="nao" />não passa</div>
        </div>
      </template>
    </template>
  </div>
</template>

<style scoped>
.superficie { position: relative; width: 100%; height: 100%; min-height: 0; overflow: hidden; background: #fff; }
.superficie canvas { display: block; width: 100%; height: 100%; cursor: grab; }
.superficie canvas:active { cursor: grabbing; }
.estatica { display: block; width: 100%; height: 100%; object-fit: contain; }
.rot {
  position: absolute; transform: translate(-50%, -50%); pointer-events: none; white-space: nowrap;
  font-size: 18px; line-height: 1; color: #1f2a37;
  text-shadow: 0 0 3px #fff, 0 0 3px #fff, 0 0 2px #fff;
}
.rot.titulo { font-weight: 600; }
.rot.esq { transform: translate(0, -50%); }
.rot.dir { transform: translate(-100%, -50%); }
.chamada-linha { position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none; overflow: visible; }
.chamada-linha polyline { fill: none; stroke: #1f2a37; stroke-width: 1.5; }
.chamada-linha circle { fill: #1f2a37; stroke: #fff; stroke-width: 2; }
.chamada, .legenda { animation: entra 0.5s ease-out both; }
.chamada {
  position: absolute; right: 6px; top: 6px; pointer-events: none; white-space: nowrap;
  font-size: 18px; line-height: 1.2; padding: 3px 9px; color: #fff; background: #1f2a37; border-radius: 2px;
}
.legenda {
  position: absolute; left: 6px; top: 6px; pointer-events: none; font-size: 18px; line-height: 1.25; color: #1f2a37;
  background: rgba(255, 255, 255, 0.88); padding: 2px 4px;
}
.legenda i { display: inline-block; width: 16px; height: 13px; margin-right: 6px; vertical-align: -1px; border: 1px solid #6b7280; }
.legenda i.viavel { background: linear-gradient(90deg, #4a6680, #dbe3ea); }
.legenda i.gabarito { background: #cbc3b2; }
.legenda i.nao { background: repeating-linear-gradient(135deg, #fff 0 3px, #8e949b 3px 4.5px); }
@keyframes entra { from { opacity: 0; transform: translateY(-6px); } to { opacity: 1; transform: none; } }
.rot.lam { color: #c0392b; font-weight: 700; }
</style>
