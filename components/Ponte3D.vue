<script setup lang="ts">
// Ponte em 3D (three.js do pacote npm local, sem rede), com a geometria da Entrega 1.
//
// Uso no slide:   <Ponte3D etapas />            apoio: monta a obra uma vez e identifica cada etapa
//                 <Ponte3D />                   obra pronta, só a órbita lenta
//                 <Ponte3D :etapa="4" />        parada no fim da etapa 4 (0 a 8), para o slide do método construtivo
//                 <Ponte3D :orbita="false" />   câmera parada
//                 <Ponte3D vistas />            vista de frente (seção E0) que gira até a vista de lado (perfil), em laço
//                 <Ponte3D viga />              uma longarina isolada, com a seção em destaque e as cotas
//                 <Ponte3D destaque />          encaixa no perfil 2D, gira para 3/4 e mostra o tráfego nos dois sentidos
//                 <Ponte3D explodida />         tramo 2 e apoios P1/P2; as camadas se separam uma vez por slide
// O contêiner define o tamanho: o componente ocupa 100% dele.
//
// A água segue o perfil do terreno. A montagem e a vista de abertura ficam no nível normal.
//
// Rótulos e cotas são desenhados por cima do 3D com 18 px lógicos (o slide tem 980 px de largura), nunca menos.
//
// No PDF (export) e nas miniaturas (visão geral, próximo slide do apresentador) não há WebGL: entram as imagens
// estáticas do mesmo modelo em public/img: capa3d.png, capa3d-etapa-N.png, vista-frontal.png + vista-lateral.png
// (lado a lado), viga3d.png, destaque.png e explodida.png.
// O WebGL só existe no slide ativo: ao sair dele o contexto é liberado e volta a imagem estática.
import { DPR_LEVE, LEVE } from './leve'
import { computed, onBeforeUnmount, onMounted, ref, shallowRef, useId, watch } from 'vue'
import { useIsSlideActive, useNav, useSlideContext } from '@slidev/client'
import * as THREE from 'three'
import { W, H, X, Y, zPav } from './abertura/desenho'
import { criaTB450, criaTrafego } from './ponte3d/trafego'
import { criaProva, DURACAO_PROVA } from './ponte3d/prova'
import {
  aplicaTempo, criaModelo, criaViga, DURACAO, ETAPAS, etapaEm, fimDaEtapa,
  type Grupo, type Modelo, NIVEL_CHEIA, NIVEL_NORMAL, X_CORTE,
} from './ponte3d/modelo'
import {
  aplicaExplodida, caixaExplodida, type Chamada, chamadasDestaqueEstatico, chamadasExplodida,
  type ChamadaTela, comprimento, dispoe, estado, EXPLODIDA, type Explodida, passosDestaque,
  preparaExplodida, realce, X_EXPLODIDA,
} from './ponte3d/chamadas'

const props = withDefaults(defineProps<{
  etapas?: boolean
  orbita?: boolean
  etapa?: number
  rotulo?: boolean
  vistas?: boolean
  viga?: boolean
  destaque?: boolean
  explodida?: boolean
  laco?: boolean
  cargas?: string[]
  fabricacao?: boolean
  prova?: boolean
  marca?: boolean
  perto?: number
}>(), {
  etapas: false,
  orbita: true,
  etapa: undefined,
  rotulo: true,
  vistas: false,
  viga: false,
  destaque: false,
  explodida: false,
  laco: false,
  cargas: undefined,
  fabricacao: false,
  prova: false,
  marca: false,
  perto: 1,
})
const emit = defineEmits<{ etapa: [n: number], marca: [p: { x: number, y: number } | null], prova: [f: string] }>()
let prova: ReturnType<typeof criaProva> | undefined
let ultimaFase = ''
let ultimaMarca = ''
let ultimaEtapa = -1

const { isPrintMode } = useNav()
const { $renderContext, $clicks } = useSlideContext()
const ativo = useIsSlideActive()

const modo = computed(() => props.viga ? 'viga' : props.vistas ? 'vistas' : props.destaque ? 'destaque' : props.explodida ? 'explodida' : 'padrao')
const base = import.meta.env.BASE_URL
const imagens = computed(() => {
  if (modo.value === 'viga') return [`${base}img/viga3d.png`]
  if (modo.value === 'destaque') return [`${base}img/destaque.png`]
  if (modo.value === 'explodida') return [`${base}img/explodida.png`]
  if (modo.value === 'vistas') return [`${base}img/vista-frontal.png`, `${base}img/vista-lateral.png`]
  return [`${base}img/${props.etapa === undefined ? 'capa3d' : `capa3d-etapa-${props.etapa}`}.png`]
})
const estatico = computed(() => isPrintMode.value || !['slide', 'presenter'].includes($renderContext.value))

interface RotuloTela { x: number, y: number, texto: string, alfa: number, forte: boolean, ancora: string, agua: boolean }
interface CotaTela { x1: number, y1: number, x2: number, y2: number, estilo: string, alfa: number, agua: boolean }

const caixa = ref<HTMLDivElement>()
const tela = ref<HTMLCanvasElement>()
const nomeEtapa = ref('')
const cargaEtapa = ref('')
const dica = ref({ texto: '', x: 0, y: 0 })
const sobre = shallowRef<{ rot: RotuloTela[], cot: CotaTela[], w: number, h: number }>({ rot: [], cot: [], w: 1, h: 1 })
const chamadasTela = shallowRef<ChamadaTela[]>([])
let passos: ReturnType<typeof passosDestaque> = []
let expl: Explodida | undefined
let trafego: ReturnType<typeof criaTrafego> | undefined
let tb450: ReturnType<typeof criaTB450> | undefined
// explodida: depois de remontar, o tráfego passa em laço e o TB-450 aparece sobre a laje
const FIM_REMONTA = EXPLODIDA.remonta + EXPLODIDA.durRemonta
// entrada do slide 3: começa no enquadramento do fim da abertura (ponte inteira, 3/4) e entra no corte até o tramo
const ENTRADA = 4.2
// explodida: as peças se separam no clique do slide; antes dele, o tráfego e o TB-450 passam em laço
let tClique = -1               // relógio no instante do clique (−1: ainda sem clique)
let tTrafego = 0               // tempo do tráfego (corre sempre, independente da explosão)
const PARADO = EXPLODIDA.inicio - 0.5   // instante da explosão em que o tramo ainda está montado
const idSeta = useId()
const TEMPO_GIRO = 3.2
const PAUSA_LACO = 3.5      // s com a obra pronta antes de recomeçar o laço
const ENTRA_TRAFEGO = TEMPO_GIRO + 0.25
let chamadasFixas: Chamada[] | undefined     // capturas: lista fixa de chamadas, todas já desenhadas

let renderer: THREE.WebGLRenderer | undefined
let camera: THREE.PerspectiveCamera | THREE.OrthographicCamera | undefined
let modelo: Modelo | undefined
let quadro = 0
let relogio = 0          // s de animação acumulados (só conta com o slide ativo)
let anterior = 0
let observador: ResizeObserver | undefined
let aspecto = 3
let nivel = NIVEL_NORMAL
let giro = 0             // modo vistas: 0 = de frente, 1 = de lado
const raio = new THREE.Raycaster()
const suave = (p: number) => p * p * (3 - 2 * p)
const limita = (v: number) => Math.min(1, Math.max(0, v))
const RAD = Math.PI / 180

// ---------- câmeras ----------
function miraOrbita(az: number, el: number, dFixo?: number, alvo?: number[]) {
  const cam = camera as THREE.PerspectiveCamera
  const meioV = cam.fov * Math.PI / 360
  const meioH = Math.atan(Math.tan(meioV) * cam.aspect)
  // meia largura e meia altura da cena vistas da câmera, mais a profundidade que fica na frente do centro
  const meiaLarg = 71 * Math.abs(Math.cos(az)) + 21 * Math.abs(Math.sin(az))
  const meiaAlt = 13 + 19 * Math.sin(el)
  const d = dFixo ?? (Math.max(meiaLarg / Math.tan(meioH), meiaAlt / Math.tan(meioV)) + 19 * Math.abs(Math.cos(az)) + 32 * Math.abs(Math.sin(az))) * props.perto
  const c = alvo ? new THREE.Vector3(...alvo) : modelo!.centro
  cam.position.set(c.x + d * Math.sin(az) * Math.cos(el), c.y + d * Math.sin(el), c.z + d * Math.cos(az) * Math.cos(el))
  cam.lookAt(c)
}

const QUADRO_FRENTE = { w: 34, h: 19, c: new THREE.Vector3(X_CORTE, 10.6, 0) }
const QUADRO_LADO = { w: 116, h: 33, c: new THREE.Vector3(47, 11.6, 0) }
// desenhos estáticos do slide 3 (só nas capturas, a partir de uma instância no modo vistas)
const DESENHOS = {
  s3l: { w: 114, h: 37, c: new THREE.Vector3(46, 14.7, 0), az: 0 },
  s3s: { w: 23.8, h: 7.5, c: new THREE.Vector3(X_CORTE, 13.45, 8.2), az: 90 },
}
let desenho: keyof typeof DESENHOS | '' = ''

function miraVistas(s: number) {
  const w = Math.exp(Math.log(QUADRO_FRENTE.w) * (1 - s) + Math.log(QUADRO_LADO.w) * s)
  const h = Math.exp(Math.log(QUADRO_FRENTE.h) * (1 - s) + Math.log(QUADRO_LADO.h) * s)
  const c = QUADRO_FRENTE.c.clone().lerp(QUADRO_LADO.c, s)
  miraQuadro(w, h, c, (1 - s) * 90 * RAD, 11 * Math.sin(Math.PI * s) * RAD)
}

/** Câmera ortográfica enquadrando w × h (m) em torno de c; az = 90° olha de frente (ao longo da ponte). */
function miraQuadro(w: number, h: number, c: THREE.Vector3, az: number, el: number, escalaPerfil = 0) {
  const cam = camera as THREE.OrthographicCamera
  const mh = Math.max(h / 2, w / 2 / aspecto)
  const meiaLargura = THREE.MathUtils.lerp(mh * aspecto, w / 2, escalaPerfil)
  const meiaAltura = THREE.MathUtils.lerp(mh, h / 2, escalaPerfil)
  cam.left = -meiaLargura
  cam.right = meiaLargura
  cam.top = meiaAltura
  cam.bottom = -meiaAltura
  cam.updateProjectionMatrix()
  const d = 300
  cam.position.set(c.x - d * Math.sin(az) * Math.cos(el), c.y + d * Math.sin(el), c.z + d * Math.cos(az) * Math.cos(el))
  cam.lookAt(c)
}

function miraViga(fi: number, el: number) {
  const cam = camera as THREE.PerspectiveCamera
  const meioV = cam.fov * Math.PI / 360
  const meioH = Math.atan(Math.tan(meioV) * cam.aspect)
  // vista em escorço a partir da ponta com a seção em destaque: a seção fica grande e a viga foge para o fundo
  const d = Math.max(7.5 / Math.tan(meioH), 3.5 / Math.tan(meioV))
  const c = modelo!.centro
  cam.position.set(c.x - d * Math.cos(fi) * Math.cos(el), c.y + d * Math.sin(el), c.z + d * Math.sin(fi) * Math.cos(el))
  cam.lookAt(c)
}

// ---------- estado da cena no instante t ----------
function nivelDaAgua(t: number): number {
  // normal, sobe, cheia, desce (s)
  const fase = (tt: number, espera: number) => {
    const sobe = 6
    const fica = 4.5
    if (tt < espera) return 0
    if (tt < espera + sobe) return suave((tt - espera) / sobe)
    if (tt < espera + sobe + fica) return 1
    if (tt < espera + 2 * sobe + fica) return 1 - suave((tt - espera - sobe - fica) / sobe)
    return 0
  }
  if (modo.value !== 'padrao' || props.etapas || props.etapa !== undefined) return NIVEL_NORMAL
  return NIVEL_NORMAL + (NIVEL_CHEIA - NIVEL_NORMAL) * fase(t % 27, 7)
}

function preparaCena(t: number, fixo?: { az?: number, el?: number, vista?: 'frente' | 'lado', tempo?: number, d?: number, alvo?: number[] }) {
  if (!camera || !modelo) return
  if (modo.value === 'viga') {
    const fi = fixo ? 27 : 27 + (props.orbita ? 15 * Math.sin(t * 2 * Math.PI / 24) : 0)
    miraViga(fi * RAD, 13 * RAD)
    nomeEtapa.value = ''
    return
  }
  if (modo.value === 'destaque') {
    aplicaTempo(modelo, Infinity)
    modelo.ajustaCorte()
    nivel = NIVEL_NORMAL
    modelo.ajustaAgua(nivel)
    nomeEtapa.value = ''
    // Começa no mesmo lugar e nas mesmas escalas do perfil desenhado na abertura.
    const k = fixo ? 1 : suave(limita((t - 0.42) / (TEMPO_GIRO - 0.42)))
    const sx = X(1) - X(0)
    const sy = Y(0) - Y(1)
    const centroPerfil = new THREE.Vector3((W / 2 - X(0)) / sx, zPav + (Y(zPav) - H / 2) / sy, 0)
    const centroPonte = new THREE.Vector3(47, 10.8, 0)
    const az = -(fixo?.az ?? -30 * k)
    const el = fixo?.el ?? 24 * k
    miraQuadro(
      THREE.MathUtils.lerp(W / sx, 142, k),
      THREE.MathUtils.lerp(H / sy, 57, k),
      centroPerfil.lerp(centroPonte, k), az * RAD, el * RAD, 1 - k,
    )
    trafego?.atualiza(fixo ? -1 : t - ENTRA_TRAFEGO)
    return
  }
  if (modo.value === 'explodida' && expl && t < 0 && !fixo) {
    entradaDoCorte(t + ENTRADA)
    return
  }
  if (modo.value === 'explodida' && expl) {
    aplicaTempo(modelo, Infinity)
    modelo.ajustaCorte({ xc: X_EXPLODIDA[0], xFar: X_EXPLODIDA[1], zMin: 0, natural: 0, chao: 0, secao: 0 })
    aplicaExplodida(modelo, expl, t)
    nomeEtapa.value = ''
    // o tráfego e o TB-450 aparecem antes de as peças se separarem e voltam depois de remontar
    const antes = t < EXPLODIDA.inicio - 0.4
    const tf = fixo ? -1 : tTrafego
    trafego?.atualiza(tf)
    tb450?.mostra(antes && !fixo, 1)
    const tt = ((t % EXPLODIDA.ciclo) + EXPLODIDA.ciclo) % EXPLODIDA.ciclo
    // explodida, gira um pouco e volta antes de remontar
    const gira = Math.sin(Math.PI * limita((tt - 11) / (EXPLODIDA.remonta - 11)))
    const az = fixo?.az ?? (-36 + 16 * gira)
    const el = fixo?.el ?? 17
    const cam = camera as THREE.PerspectiveCamera
    const meioV = cam.fov * Math.PI / 360
    const meioH = Math.atan(Math.tan(meioV) * cam.aspect)
    const d = fixo?.d ?? 20.5 / Math.sin(Math.min(meioV, meioH)) * 0.9
    miraOrbita(az * RAD, el * RAD, d, fixo?.alvo ?? [34.5, 5.3, 7.6])
    return
  }
  if (modo.value === 'vistas') {
    // de frente 6 s, gira 3,5 s, de lado 8 s, volta 3,5 s
    const tt = t % 21
    giro = fixo?.vista ? (fixo.vista === 'frente' ? 0 : 1)
      : tt < 6 ? 0 : tt < 9.5 ? suave((tt - 6) / 3.5) : tt < 17.5 ? 1 : 1 - suave((tt - 17.5) / 3.5)
    aplicaTempo(modelo, Infinity)
    modelo.ajustaAgua(NIVEL_NORMAL)
    if (desenho) {
      const q = DESENHOS[desenho]
      giro = 1
      modelo.ajustaCorte(desenho === 's3s' ? { xc: X_CORTE, xFar: 35.2, zMin: 0, natural: 0, chao: 0, secao: 1 } : {})
      miraQuadro(q.w, q.h, q.c, q.az * RAD, 0)
      return
    }
    modelo.aplicaGiro(giro)
    miraVistas(giro)
    nomeEtapa.value = giro < 0.5 ? 'vista de frente: seção E0' : 'vista de lado: perfil longitudinal'
    return
  }
  let tm = Infinity
  if (props.etapa !== undefined) tm = fimDaEtapa(props.etapa) - 0.01
  else if (props.etapas && !fixo) tm = t
  if (fixo?.tempo !== undefined) tm = fixo.tempo
  aplicaTempo(modelo, tm)
  modelo.ajustaCorte()
  nivel = fixo ? NIVEL_NORMAL : nivelDaAgua(t)
  modelo.ajustaAgua(nivel)
  const e = props.etapa !== undefined ? Math.min(props.etapa, ETAPAS.length - 1) : props.etapas ? etapaEm(tm) : ETAPAS.length
  cargaEtapa.value = props.cargas?.[e] ?? ''
  if (e !== ultimaEtapa) { ultimaEtapa = e; emit('etapa', e) }
  nomeEtapa.value = props.etapa !== undefined || e === 0
    ? ETAPAS[e]
    : props.etapas && e === ETAPAS.length ? 'Obra pronta: 4 tramos de 23 m' : '' 
  // vai e volta em torno da vista lateral, para a ponte caber sempre na faixa larga do slide
  const az = fixo?.az ?? (props.orbita ? (-22 + 24 * Math.sin(t * 2 * Math.PI / 46)) : -24)
  const el = fixo?.el ?? 15 + (props.orbita ? 3.5 * Math.sin(t * 2 * Math.PI / 31) : 0)
  miraOrbita(az * RAD, el * RAD, fixo?.d, fixo?.alvo)
  // prova de carga com a obra pronta (fim do laço)
  if (prova) {
    const fase = prova.atualiza(e === ETAPAS.length && !fixo ? tm - fimDaEtapa(ETAPAS.length - 1) - 0.4 : -1)
    if (fase !== ultimaFase) { ultimaFase = fase; emit('prova', fase) }
  }
  if (props.marca && !fixo) emiteMarca(tm)
}

/** Aparelho de apoio sobre P1 (início do tramo 2, do lado da câmera), em px da caixa, enquanto as vigas do tramo 2
 *  são lançadas; null fora dessa janela. */
function emiteMarca(tm: number) {
  let txt = 'null'
  let p: { x: number, y: number } | null = null
  const t0 = fimDaEtapa(3) + 0.2 * DURACAO[4]
  if (modelo && camera && caixa.value && tm >= t0 && tm < fimDaEtapa(4) + 1.2) {
    const neos = modelo.pecas.filter(q => q.etapa === 4 && Math.abs(q.atraso - 0.2) < 1e-6 && String(q.obj.userData.nome).startsWith('Aparelho'))
    if (neos.length) {
      const xMin = Math.min(...neos.map(q => q.alvo.x))
      const alvo = neos.filter(q => Math.abs(q.alvo.x - xMin) < 0.5).sort((a, b) => b.alvo.z - a.alvo.z)[0].alvo
      camera.updateMatrixWorld()
      const v = alvo.clone().project(camera)
      p = { x: (v.x + 1) / 2 * caixa.value.clientWidth, y: (1 - v.y) / 2 * caixa.value.clientHeight }
      txt = `${p.x.toFixed(0)},${p.y.toFixed(0)}`
    }
  }
  if (txt !== ultimaMarca) { ultimaMarca = txt; emit('marca', p) }
}

/** Entrada do slide 3 (u de 0 a ENTRADA s): ponte inteira no enquadramento do fim da abertura; corte no meio do vão
 *  do tramo 2, com a seção hachurada; a câmera entra no corte e o resto da ponte sai, até o tramo da vista explodida. */
function entradaDoCorte(u: number) {
  if (!modelo || !camera) return
  aplicaTempo(modelo, Infinity)
  nomeEtapa.value = ''
  trafego?.atualiza(-1)
  tb450?.mostra(false)
  const k1 = suave(limita((u - 0.5) / 1.5))          // o corte avança até o meio do vão
  const k2 = suave(limita((u - 1.9) / 2.2))          // a câmera entra e sobra só o tramo
  const xc = k2 > 0 ? THREE.MathUtils.lerp(X_CORTE, X_EXPLODIDA[0], k2) : THREE.MathUtils.lerp(-40, X_CORTE, k1)
  modelo.ajustaCorte({
    xc, xFar: THREE.MathUtils.lerp(300, X_EXPLODIDA[1], k2), zMin: THREE.MathUtils.lerp(-200, 0, k2),
    natural: 1 - k2, chao: 0, secao: k1 * (1 - k2),
  })
  modelo.ajustaAgua(NIVEL_NORMAL)
  // câmera: do 3/4 da abertura (az −30°, el 24°, ponte inteira) ao enquadramento da vista explodida
  const cam = camera as THREE.PerspectiveCamera
  miraOrbita(-30 * RAD, 24 * RAD)
  const p0 = cam.position.clone()
  const a0 = modelo.centro.clone()
  const meioV = cam.fov * Math.PI / 360
  const meioH = Math.atan(Math.tan(meioV) * cam.aspect)
  miraOrbita(-36 * RAD, 17 * RAD, 20.5 / Math.sin(Math.min(meioV, meioH)) * 0.9, [34.5, 5.3, 7.6])
  const p1 = cam.position.clone()
  const a1 = new THREE.Vector3(34.5, 5.3, 7.6)
  cam.position.lerpVectors(p0, p1, k2)
  cam.lookAt(a0.lerp(a1, k2))
}

function alfaDoGrupo(g: Grupo): number {
  if (modo.value === 'viga') return 1
  if (modo.value === 'destaque' || modo.value === 'explodida') return 0
  if (semRotulos) return 0
  if (g === 's3l' || g === 's3s') return g === desenho ? 1 : 0
  if (desenho) return desenho === 's3l' && (g === 'normal' || g === 'cheia') ? 1 : 0
  const naCheia = nivel > (NIVEL_NORMAL + NIVEL_CHEIA) / 2
  const destaque = g === 'normal' ? (naCheia ? 0.72 : 1) : g === 'cheia' ? (naCheia ? 1 : 0.72) : 1
  if (modo.value === 'vistas') {
    const frente = limita(1 - giro * 5)
    const lado = limita((giro - 0.7) / 0.3)
    return g === 'frente' ? frente : lado * destaque
  }
  return g === 'frente' || g === 'cotaLado' ? 0 : destaque
}

/** Rótulos e cotas em pixels de uma tela w × h, com a câmera atual. */
function projeta(w: number, h: number) {
  const rot: RotuloTela[] = []
  const cot: CotaTela[] = []
  if (!camera || !modelo) return { rot, cot, w, h }
  const naCheia = nivel > (NIVEL_NORMAL + NIVEL_CHEIA) / 2
  const px = (p: THREE.Vector3) => {
    const v = p.clone().project(camera!)
    return [(v.x + 1) / 2 * w, (1 - v.y) / 2 * h]
  }
  for (const c of modelo.cotas) {
    const alfa = alfaDoGrupo(c.grupo)
    if (alfa <= 0.02) continue
    const [x1, y1] = px(c.a)
    const [x2, y2] = px(c.b)
    cot.push({ x1, y1, x2, y2, estilo: c.estilo, alfa, agua: c.grupo === 'normal' || c.grupo === 'cheia' })
  }
  for (const r of modelo.rotulos) {
    const alfa = alfaDoGrupo(r.grupo)
    if (alfa <= 0.02) continue
    const [x, y] = px(r.pos)
    const agua = r.grupo === 'normal' || r.grupo === 'cheia'
    rot.push({ x, y: y + (r.dy ?? 0) * w / larguraLogica(w), texto: r.texto, alfa, ancora: r.ancora ?? 'centro', agua,
      forte: agua && (r.grupo === 'cheia') === naCheia })
  }
  return { rot, cot, w, h }
}

// largura lógica de referência: no slide é a do próprio contêiner; nas capturas é passada em `logica`
let logicaCaptura = 0
let semRotulos = false
function larguraLogica(w: number) {
  return logicaCaptura || w
}

// ---------- chamadas ----------
let medidor: CanvasRenderingContext2D | null = null
function medir(texto: string) {
  medidor ??= document.createElement('canvas').getContext('2d')
  if (!medidor) return texto.length * 9
  medidor.font = `600 18px ${FONTE}`
  return medidor.measureText(texto).width
}

function chamadasEm(t: number): Chamada[] {
  if (chamadasFixas) return chamadasFixas
  if (modo.value === 'destaque' && trafego) {
    const cenaTrafego = trafego
    if (cenaTrafego) return []
    return [
      { id: 'sentido-a', texto: 'Tráfego em um sentido', malhas: [], lado: -1,
        ancora: () => cenaTrafego.ancora(1), t0: ENTRA_TRAFEGO + 0.3, t1: Infinity },
      { id: 'sentido-b', texto: 'Tráfego no sentido oposto', malhas: [], lado: 1,
        ancora: () => cenaTrafego.ancora(-1), t0: ENTRA_TRAFEGO + 1, t1: Infinity },
    ]
  }
  if (modo.value === 'explodida' && expl) {
    if (t < 0 && !chamadasFixas) return []
    const lista = chamadasExplodida(expl, t)
    if (tb450 && !chamadasFixas) {
      const tb = tb450
      lista.push({ id: 'tb450', texto: 'TB-450', malhas: [], lado: 1,
        ancora: () => tb.ancora(), t0: -1, t1: EXPLODIDA.inicio - 0.2 })
    }
    return lista
  }
  if (props.etapas && props.etapa === undefined && modelo) {
    if (!props.rotulo) return []
    const etapa = etapaEm(t)
    const peca = modelo.pecas.find(p => p.etapa === etapa && p.modo !== 'fixo' && p.obj.visible)
    if (etapa === 0 || !peca) return []
    return [{
      id: String(etapa), texto: ETAPAS[etapa].replace(/^\d+\.\s+/, ''), malhas: [], lado: 1,
      ancora: () => {
        const caixa = new THREE.Box3().setFromObject(peca.obj)
        return caixa.getCenter(new THREE.Vector3())
      },
      t0: fimDaEtapa(etapa - 1) + 0.35, t1: fimDaEtapa(etapa),
    }]
  }
  return []
}

/** Chamadas em px lógicos de uma tela w × h (com a câmera e as peças na posição atual). */
function projetaChamadas(lista: Chamada[], t: number, w: number, h: number, wl: number): ChamadaTela[] {
  if (!camera || !lista.length) return []
  const k = w / wl
  const hl = h / k
  const px = (p: THREE.Vector3) => {
    const v = p.clone().project(camera!)
    return [(v.x + 1) / 2 * wl, (1 - v.y) / 2 * hl]
  }
  const itens = []
  for (const c of lista) {
    const e = chamadasFixas ? { linha: 1, rotulo: 1, alfa: 1, visivel: true } : estado(c, t)
    if (!e.visivel) continue
    const [ax, ay] = px(c.ancora())
    itens.push({ c, ax, ay, linha: e.linha, rotulo: e.rotulo, alfa: e.alfa })
  }
  if (modo.value === 'explodida' && expl) {
    const b = caixaExplodida(expl)
    const xs: number[] = []
    for (const x of [b.min.x, b.max.x]) for (const y of [b.min.y, b.max.y]) for (const z of [b.min.z, b.max.z]) xs.push(px(new THREE.Vector3(x, y, z))[0])
    return dispoe(itens, wl, hl, medir, 'colunas', { x0: Math.min(...xs), x1: Math.max(...xs) })
  }
  return dispoe(itens, wl, hl, medir, 'perto')
}

// realce: cópia da peça por cima, em raio X (sem teste de profundidade), com a cor de destaque
const COR_REALCE = 0xe0782a
const realces = new Map<THREE.Object3D, { m: THREE.Mesh, l: THREE.LineSegments, mm: THREE.MeshBasicMaterial, lm: THREE.LineBasicMaterial, g: THREE.BufferGeometry }>()
function realceDe(o: THREE.Object3D) {
  let r = realces.get(o)
  if (!r && modelo) {
    const src = o as THREE.Mesh
    const mm = new THREE.MeshBasicMaterial({ color: COR_REALCE, transparent: true, opacity: 0, depthTest: false, depthWrite: false })
    const lm = new THREE.LineBasicMaterial({ color: 0x9a4310, transparent: true, opacity: 0, depthTest: false })
    const g = new THREE.EdgesGeometry(src.geometry, 30)
    const m = new THREE.Mesh(src.geometry, mm)
    const l = new THREE.LineSegments(g, lm)
    m.renderOrder = 30
    l.renderOrder = 31
    m.add(l)
    modelo.cena.add(m)
    r = { m, l, mm, lm, g }
    realces.set(o, r)
  }
  return r
}
function aplicaRealces(lista: Chamada[], t: number) {
  for (const r of realces.values()) r.m.visible = false
  if (chamadasFixas) return
  for (const c of lista) {
    const f = realce(c, t)
    if (f <= 0.01) continue
    for (const o of c.malhas) {
      if (!o.visible) continue
      const r = realceDe(o)
      if (!r) continue
      r.m.visible = true
      r.m.position.copy(o.position)
      r.m.quaternion.copy(o.quaternion)
      r.m.scale.copy(o.scale)
      r.mm.opacity = 0.5 * f
      r.lm.opacity = 0.9 * f
    }
  }
}
function descartaRealces() {
  for (const r of realces.values()) {
    r.m.removeFromParent()
    r.mm.dispose()
    r.lm.dispose()
    r.g.dispose()
  }
  realces.clear()
}

// esmaecimento do resto da cena no modo destaque (as cores voltam com o modelo descartado)
function esmaece(f: number) {
  for (const m of modelo?.materiais ?? []) {
    const c = (m as THREE.MeshLambertMaterial).color
    if (c) c.lerp(new THREE.Color(0xffffff), f)
  }
}

function tempoExplodida() {
  if (relogio < ENTRADA) { tTrafego = 0; return relogio - ENTRADA }
  if (tClique < 0) { tTrafego = relogio - ENTRADA; return PARADO }
  const k = relogio - Math.max(tClique, ENTRADA)
  const te = PARADO + k
  // depois de remontar, o tráfego volta a correr (sem o TB-450)
  tTrafego = te >= FIM_REMONTA ? te - FIM_REMONTA - 0.3 : -1
  return Math.min(te, FIM_REMONTA)
}

function desenha() {
  if (!renderer || !camera || !modelo || !caixa.value) return
  const tempo = modo.value === 'explodida' ? tempoExplodida() 
    : props.laco && props.etapas ? relogio % (fimDaEtapa(ETAPAS.length - 1) + (props.prova ? DURACAO_PROVA + 1.2 : PAUSA_LACO)) : relogio
  preparaCena(tempo)
  const lista = chamadasEm(tempo)
  aplicaRealces(lista, tempo)
  renderer.render(modelo.cena, camera)
  const w = caixa.value.clientWidth
  const h = caixa.value.clientHeight
  sobre.value = projeta(w, h)
  chamadasTela.value = projetaChamadas(lista, tempo, w, h, w)
}

function laco(agora: number) {
  quadro = 0
  if (!ativo.value || estatico.value) return
  relogio += Math.min(0.1, (agora - anterior) / 1000)
  anterior = agora
  desenha()
  quadro = requestAnimationFrame(laco)
}

function liga() {
  if (quadro || !renderer) return
  anterior = performance.now()
  quadro = requestAnimationFrame(laco)
}

function tamanho(w: number, h: number) {
  aspecto = w / h
  if (camera instanceof THREE.PerspectiveCamera) {
    camera.aspect = aspecto
    camera.updateProjectionMatrix()
  }
}

function ajusta() {
  if (!renderer || !camera || !caixa.value) return
  const w = caixa.value.clientWidth
  const h = caixa.value.clientHeight
  if (!w || !h) return
  // o Slidev amplia o slide por transform: compensa a escala para não sair borrado, com teto de pixels
  const escala = caixa.value.getBoundingClientRect().width / w || 1
  const dpr = Math.min(window.devicePixelRatio || 1, 1.5) * escala
  const teto = Math.sqrt(2.4e6 / (w * h))
  renderer.setPixelRatio(LEVE ? Math.min(DPR_LEVE, dpr) : Math.max(1, Math.min(dpr, teto)))
  renderer.setSize(w, h, false)
  tamanho(w, h)
  desenha()
}

let pendente = false
function mouse(ev: PointerEvent) {
  if (pendente || !camera || !modelo || !tela.value) return
  pendente = true
  requestAnimationFrame(() => {
    pendente = false
    if (!camera || !modelo || !tela.value || !caixa.value) return
    const r = tela.value.getBoundingClientRect()
    const p = new THREE.Vector2((ev.clientX - r.left) / r.width * 2 - 1, -((ev.clientY - r.top) / r.height) * 2 + 1)
    raio.setFromCamera(p, camera)
    const visivel = (o: THREE.Object3D) => {
      for (let a: THREE.Object3D | null = o; a; a = a.parent) if (!a.visible) return false
      return true
    }
    const achados = raio.intersectObjects(modelo.alvos.filter(visivel), false)
    const achado = achados.find(i => !String(i.object.userData.nome).startsWith('Terreno')) ?? achados[0]
    const k = caixa.value.clientWidth / r.width
    dica.value = achado
      ? { texto: achado.object.userData.nome, x: (ev.clientX - r.left) * k, y: (ev.clientY - r.top) * k }
      : { texto: '', x: 0, y: 0 }
  })
}

// ---------- imagem estática: 3D + rótulos e cotas, num canvas 2D ----------
const COR_TINTA = '#1f2a37'
const COR_AGUA = '#235f96'
const FONTE = '"Source Sans 3", "Segoe UI", Arial, sans-serif'

function tracos(estilo: string, k: number): number[] {
  if (estilo === 'eixo') return [15 * k, 5 * k, 2.5 * k, 5 * k]
  if (estilo === 'tracejada') return [9 * k, 6 * k]
  return []
}

async function captura(w: number, h: number, op: {
  etapa?: number
  tempo?: number                 // instante da montagem (s), para pegar vigas a meio caminho
  az?: number
  el?: number
  d?: number                     // distância da câmera (m), para enquadrar mais fechado
  alvo?: number[]
  vista?: 'frente' | 'lado'
  desenho?: 's3l' | 's3s'        // desenhos do slide 3 (instância no modo vistas)
  rotulos?: boolean              // false: sem rótulos nem cotas
  titulo?: string                // texto no canto superior esquerdo
  logica?: number                // largura lógica em que a imagem vai ser mostrada (px do slide de 980)
  chamadas?: boolean | 'uma'     // destaque e explodida: desenha as chamadas ('uma': explodida com uma chamada só para L1 a L6)
} = {}) {
  if (!renderer || !camera || !modelo) return ''
  await document.fonts.load(`600 18px ${FONTE}`).catch(() => {})
  await document.fonts.load(`700 18px ${FONTE}`).catch(() => {})
  const parado = quadro
  if (quadro) cancelAnimationFrame(quadro)
  quadro = 0
  const tam = renderer.getSize(new THREE.Vector2())
  const pr = renderer.getPixelRatio()
  renderer.setPixelRatio(1)
  renderer.setSize(w, h, false)
  tamanho(w, h)
  logicaCaptura = op.logica ?? 920
  const k = w / logicaCaptura
  desenho = op.desenho ?? ''
  semRotulos = op.rotulos === false
  const tempo = op.tempo ?? (op.etapa !== undefined ? fimDaEtapa(op.etapa) - 0.01 : undefined)
  const tc = modo.value === 'explodida' ? 13 : modo.value === 'destaque' ? 99 : 0
  const fixo = modo.value === 'destaque' ? { az: op.az ?? -26, el: op.el ?? 16 }
    : modo.value === 'explodida' ? { az: op.az ?? -36, el: op.el ?? 17 }
      : { az: op.az ?? -24, el: op.el ?? 15, vista: op.vista ?? 'lado', tempo, d: op.d, alvo: op.alvo }
  preparaCena(tc, fixo)
  if (modo.value !== 'destaque' && modo.value !== 'explodida') nivel = NIVEL_NORMAL
  chamadasFixas = op.chamadas === false ? [] : modo.value === 'destaque' ? chamadasDestaqueEstatico(passos)
    : modo.value === 'explodida' && expl ? chamadasExplodida(expl, tc, op.chamadas === 'uma').map(c => ({ ...c, t0: -10, t1: 1e9 }))
      : []
  aplicaRealces([], tc)
  renderer.render(modelo.cena, camera)
  const c = document.createElement('canvas')
  c.width = w
  c.height = h
  const x = c.getContext('2d')!
  x.drawImage(renderer.domElement, 0, 0)
  const p = projeta(w, h)
  x.lineCap = 'butt'
  for (const l of p.cot) {
    x.globalAlpha = l.alfa
    x.strokeStyle = l.agua ? COR_AGUA : COR_TINTA
    x.lineWidth = (l.estilo === 'cota' ? 1.2 : 1.5) * k
    x.setLineDash(tracos(l.estilo, k))
    x.beginPath()
    x.moveTo(l.x1, l.y1)
    x.lineTo(l.x2, l.y2)
    x.stroke()
  }
  x.setLineDash([])
  x.textBaseline = 'middle'
  x.lineJoin = 'round'
  for (const r of p.rot) {
    x.globalAlpha = 1
    x.font = `${r.forte ? 700 : 600} ${18 * k}px ${FONTE}`
    x.textAlign = r.ancora === 'esq' ? 'left' : r.ancora === 'dir' ? 'right' : 'center'
    const dx = r.ancora === 'esq' ? 6 * k : r.ancora === 'dir' ? -6 * k : 0
    x.strokeStyle = '#fff'
    x.lineWidth = 5 * k
    x.strokeText(r.texto, r.x + dx, r.y)
    x.fillStyle = r.agua ? COR_AGUA : COR_TINTA
    x.fillText(r.texto, r.x + dx, r.y)
  }
  // chamadas: linha em cotovelo, ponto na peça e rótulo escuro com texto claro
  for (const ch of projetaChamadas(chamadasFixas, tc, w, h, logicaCaptura)) {
    const ponta = ch.lado > 0 ? ch.x : ch.x + ch.w
    x.strokeStyle = COR_TINTA
    x.lineWidth = 1.4 * k
    x.beginPath()
    x.moveTo(ch.ax * k, ch.ay * k)
    x.lineTo(ch.ex * k, ch.y * k)
    x.lineTo(ponta * k, ch.y * k)
    x.stroke()
    x.fillStyle = COR_TINTA
    x.strokeStyle = '#fff'
    x.lineWidth = 1.6 * k
    x.beginPath()
    x.arc(ch.ax * k, ch.ay * k, 4 * k, 0, 2 * Math.PI)
    x.fill()
    x.stroke()
    x.fillStyle = COR_TINTA
    x.fillRect(ch.x * k, (ch.y - ch.h / 2) * k, ch.w * k, ch.h * k)
    x.font = `600 ${18 * k}px ${FONTE}`
    x.textAlign = 'left'
    x.textBaseline = 'middle'
    x.fillStyle = '#fff'
    x.fillText(ch.texto, (ch.x + 9) * k, (ch.y + 1) * k)
  }
  chamadasFixas = undefined
  if (op.titulo) {
    x.font = `600 ${18 * k}px ${FONTE}`
    x.textAlign = 'left'
    x.textBaseline = 'top'
    x.strokeStyle = '#fff'
    x.lineWidth = 5 * k
    x.strokeText(op.titulo, 4 * k, 5 * k)
    x.fillStyle = COR_TINTA
    x.fillText(op.titulo, 4 * k, 5 * k)
  }
  logicaCaptura = 0
  desenho = ''
  semRotulos = false
  renderer.setPixelRatio(pr)
  renderer.setSize(tam.x, tam.y, false)
  ajusta()
  if (parado) liga()
  return c.toDataURL('image/png')
}

function inicia() {
  // só o slide ativo tem contexto WebGL: o Slidev mantém os vizinhos montados
  if (renderer || estatico.value || !ativo.value || !tela.value) return
  try {
    renderer = new THREE.WebGLRenderer({ canvas: tela.value, antialias: true, powerPreference: 'low-power' })
  }
  catch {
    renderer = undefined
    semWebgl.value = true
    return
  }
  relogio = 0
  tClique = modo.value === 'explodida' && (Number($clicks.value) || 0) >= 1 ? 0 : -1
  renderer.outputColorSpace = THREE.SRGBColorSpace
  if (modo.value === 'vistas' || modo.value === 'destaque') camera = new THREE.OrthographicCamera(-60, 60, 20, -20, 1, 900)
  else camera = new THREE.PerspectiveCamera(modo.value === 'viga' ? 32 : modo.value === 'explodida' ? 26 : 24, 3, 1, 600)
  modelo = modo.value === 'viga' ? criaViga() : criaModelo(props.fabricacao)
  if (modo.value === 'destaque') {
    aplicaTempo(modelo, Infinity)
    passos = passosDestaque(modelo)
    trafego = criaTrafego(modelo.cena)
    esmaece(0.15)
  }
  if (modo.value === 'explodida') {
    aplicaTempo(modelo, Infinity)
    expl = preparaExplodida(modelo)
    trafego = criaTrafego(modelo.cena, { inicio: X_EXPLODIDA[0] + 0.3, fim: X_EXPLODIDA[1] - 0.3, sentidos: [1], fumaca: true })
    tb450 = criaTB450(modelo.cena, X_EXPLODIDA[0] + 4.5, X_EXPLODIDA[0] + 0.3, X_EXPLODIDA[1] - 0.3)
  }
  if (props.prova && props.etapas) prova = criaProva(modelo.cena)
  renderer.clippingPlanes = modelo.planos
  observador = new ResizeObserver(ajusta)
  observador.observe(caixa.value!)
  ajusta()
  pronto.value = true
  liga()
  // para gerar as imagens estáticas: await window.__ponte3d.captura(2400, 800, { etapa, vista, logica })
  ;(window as any).__ponte3d = { captura, relogio: () => relogio, nivel: () => nivel, giro: () => giro, modo: () => modo.value }
}

function encerra() {
  if (quadro) cancelAnimationFrame(quadro)
  quadro = 0
  observador?.disconnect()
  observador = undefined
  descartaRealces()
  passos = []
  expl = undefined
  trafego?.descarta()
  trafego = undefined
  tb450?.descarta()
  tb450 = undefined
  prova?.descarta()
  prova = undefined
  ultimaFase = ''
  ultimaMarca = ''
  chamadasTela.value = []
  modelo?.descarta()
  modelo = undefined
  if (renderer) {
    renderer.dispose()
    renderer.forceContextLoss()
    renderer = undefined
    // o contexto perdido não volta no mesmo canvas: na próxima entrada no slide o Vue cria um canvas novo
    geracao.value++
  }
  camera = undefined
  pronto.value = false
  sobre.value = { rot: [], cot: [], w: 1, h: 1 }
}

const semWebgl = ref(false)
const geracao = ref(0)
const pronto = ref(false)

watch(() => Number($clicks.value) || 0, (n) => {
  if (modo.value !== 'explodida') return
  if (n >= 1 && tClique < 0) tClique = relogio
  if (n < 1) tClique = -1
})
onMounted(inicia)
onBeforeUnmount(encerra)
watch(ativo, (v) => { if (v) requestAnimationFrame(inicia); else encerra() })
watch(estatico, (v) => { if (v) encerra(); else requestAnimationFrame(inicia) })
watch(() => [props.etapa, props.etapas, props.orbita], () => desenha())
watch(modo, () => { encerra(); requestAnimationFrame(inicia) })
</script>

<template>
  <div ref="caixa" class="ponte3d" :class="`modo-${modo}`">
    <div v-if="estatico || semWebgl || !pronto" class="estatica">
      <img v-for="(src, i) in imagens" :key="src" :src="src" :class="`img-${i}`"
        :alt="modo === 'viga' ? 'Longarina I pré-moldada' : modo === 'vistas' ? (i === 0 ? 'Vista de frente: seção E0' : 'Vista de lado: perfil longitudinal') : 'Vista 3D da ponte sobre o Perfil 4'">
    </div>
    <template v-if="!estatico && !semWebgl">
      <canvas :key="geracao" v-show="pronto" ref="tela" @pointermove="mouse" @pointerleave="dica.texto = ''" />
      <svg v-if="pronto" class="cotas" :viewBox="`0 0 ${sobre.w} ${sobre.h}`" preserveAspectRatio="none">
        <line v-for="(l, i) in sobre.cot" :key="i" :x1="l.x1" :y1="l.y1" :x2="l.x2" :y2="l.y2"
          :class="[l.estilo, { agua: l.agua }]" :style="{ opacity: l.alfa }" />
      </svg>
      <div v-for="(r, i) in (pronto && rotulo ? sobre.rot : [])" :key="i" class="rot" :class="[r.ancora, { forte: r.forte, agua: r.agua }]"
        :style="{ left: `${r.x}px`, top: `${r.y}px`, opacity: r.alfa }">{{ r.texto }}</div>
      <svg v-if="pronto && chamadasTela.length" class="chamadas" :viewBox="`0 0 ${sobre.w} ${sobre.h}`" preserveAspectRatio="none">
        <defs>
          <marker :id="idSeta" markerWidth="7" markerHeight="7" refX="7" refY="3.5" orient="auto-start-reverse">
            <path d="M0 0 L7 3.5 L0 7" class="seta" />
          </marker>
        </defs>
        <g v-for="c in chamadasTela" :key="c.id" :style="{ opacity: c.alfa }">
          <path :d="`M ${c.ax} ${c.ay} L ${c.ex} ${c.y} H ${c.lado > 0 ? c.x : c.x + c.w}`"
            :stroke-dasharray="comprimento(c)" :stroke-dashoffset="comprimento(c) * (1 - c.linha)"
            :marker-start="c.linha > 0.08 ? 'url(#' + idSeta + ')' : undefined" />
        </g>
      </svg>
      <div v-for="c in (pronto ? chamadasTela : [])" :key="`r-${c.id}`" class="chamada"
        :style="{ left: `${c.x}px`, top: `${c.y - c.h / 2}px`, opacity: c.rotulo * c.alfa,
                  transform: `translateX(${(1 - c.rotulo) * c.lado * 8}px)` }">{{ c.texto }}</div>
      <div v-if="pronto && rotulo && nomeEtapa" class="etapa">{{ nomeEtapa }}</div>
      <div v-if="pronto && cargaEtapa" :key="cargaEtapa" class="carga">{{ cargaEtapa }}</div>
      <div v-if="dica.texto" class="dica" :style="{ left: `${dica.x}px`, top: `${dica.y}px` }">{{ dica.texto }}</div>
    </template>
  </div>
</template>

<style scoped>
.ponte3d { position: relative; width: 100%; height: 100%; min-height: 0; overflow: hidden; }
.ponte3d canvas { display: block; width: 100%; height: 100%; }
.estatica { display: flex; gap: 10px; width: 100%; height: 100%; }
.estatica img { display: block; flex: 1 1 0; min-width: 0; height: 100%; object-fit: contain; }
.modo-vistas .estatica .img-0 { flex: 0.82 1 0; }
.modo-vistas .estatica .img-1 { flex: 1.18 1 0; }
.cotas { position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none; }
.cotas line { stroke: #1f2a37; stroke-width: 1.2; }
.cotas line.eixo { stroke-width: 1.5; stroke-dasharray: 15 5 2.5 5; }
.cotas line.tracejada { stroke-width: 1.5; stroke-dasharray: 9 6; }
.cotas line.cheio { stroke-width: 1.5; }
.cotas line.agua { stroke: #235f96; }
.rot {
  position: absolute; transform: translate(-50%, -50%); pointer-events: none; white-space: nowrap;
  font-size: 18px; line-height: 1; font-weight: 600; color: #1f2a37;
  text-shadow: 0 0 3px #fff, 0 0 3px #fff, 0 0 3px #fff, 0 0 2px #fff;
}
.rot.esq { transform: translate(6px, -50%); }
.rot.dir { transform: translate(calc(-100% - 6px), -50%); }
.rot.agua { color: #235f96; }
.rot.forte { font-weight: 700; }
.etapa {
  position: absolute; left: 0; bottom: 0; padding: 3px 9px 3px 0;
  font-size: 18px; line-height: 1.15; font-weight: 600; color: #1f2a37; background: rgba(255, 255, 255, 0.85);
}
.carga {
  position: absolute; left: 0; top: 0; padding: 3px 9px; font-size: 18px; line-height: 1.2; font-weight: 700;
  color: #fff; background: #1f2a37; border-radius: 2px; animation: entraCarga 0.45s ease both;
}
@keyframes entraCarga { from { opacity: 0; transform: translateY(-6px); } to { opacity: 1; transform: none; } }
.chamadas { position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none; overflow: visible; }
.chamadas path { fill: none; stroke: #1f2a37; stroke-width: 1.4; }
.chamadas .seta { fill: #1f2a37; stroke: none; }
.chamada {
  position: absolute; pointer-events: none; white-space: nowrap; height: 28px; line-height: 28px; padding: 0 9px;
  font-size: 18px; font-weight: 600; color: #fff; background: #1f2a37; border-radius: 2px;
}
.dica {
  position: absolute; transform: translate(12px, -130%); pointer-events: none; white-space: nowrap;
  font-size: 18px; line-height: 1.2; padding: 3px 9px; color: #fff; background: #1f2a37; border-radius: 2px;
}
</style>
