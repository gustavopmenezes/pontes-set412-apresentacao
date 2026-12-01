<script setup lang="ts">
// Longarina pré-moldada animada (three.js local, sem rede). Geometria e armadura do meio do vão em
// components/viga/secao.json (figuras-slide/viga_secao_dados.py, a partir do motor da Entrega 4).
//
// Uso:  <VigaArmada />          slide do custo: gaiola de armadura vista de frente, o concreto enche a seção de baixo
//                               para cima, a face mostra a seção hachurada com a armadura, e a câmera recua girando até a
//                               viga inteira caber, com as cotas no fim.
//       <VigaArmada forma />    slide da forma, em etapas por clique (nenhuma etapa avança sozinha): 0 armadura colocada
//                               por grupos; 1 fôrma metálica fechando; 2 concretagem; 3 desforma; 4 viga inteira, com as
//                               cotas. Duas vistas sincronizadas: à esquerda a face de frente, à direita a perspectiva.
// O enquadramento é recalculado a cada quadro pela caixa do que está em cena: a viga nunca sai do quadro.
// No PDF e nas miniaturas entra a imagem estática (viga-armada.png ou viga-forma.png, o último quadro).
import { DPR_LEVE, LEVE } from './leve'
import { computed, onBeforeUnmount, onMounted, ref, shallowRef, watch } from 'vue'
import { useIsSlideActive, useNav, useSlideContext } from '@slidev/client'
import * as THREE from 'three'
import S from './viga/secao.json'

const props = withDefaults(defineProps<{ forma?: boolean, rotulo?: string }>(), { forma: false, rotulo: '' })
const { isPrintMode } = useNav()
const { $renderContext, $clicks } = useSlideContext()
const ativo = useIsSlideActive()
const estatico = computed(() => isPrintMode.value || !['slide', 'presenter'].includes($renderContext.value))
const imagem = `${import.meta.env.BASE_URL}img/${props.forma ? 'viga-forma' : 'viga-armada'}.png`

const caixa = ref<HTMLDivElement>()
const tela = ref<HTMLCanvasElement>()
const pronto = ref(false)
const fase = ref('')
const divisa = ref(0)
const cotas = shallowRef<{ l: number[][], t: { x: number, y: number, s: string }[], a: number }>({ l: [], t: [], a: 0 })

const M = 0.01                                   // cm -> m
const L = S.comprimento_m
const H = S.altura * M
const BM = 1.0                                   // largura da mesa (m)
const RAD = Math.PI / 180
const suave = (p: number) => { const u = Math.min(1, Math.max(0, p)); return u * u * (3 - 2 * u) }
const lerp = THREE.MathUtils.lerp

// etapas da forma (uma por clique) e a duração da animação de cada uma (s)
const ETAPAS_FORMA = [
  { nome: 'armadura: barras e estribos', dur: 2.6 },
  { nome: 'fôrma metálica fechando', dur: 1.6 },
  { nome: 'concretagem', dur: 2.6 },
  { nome: 'desforma', dur: 1.6 },
  { nome: 'viga inteira: 23 m', dur: 4.5 },
]
const INICIO_F = ETAPAS_FORMA.reduce<number[]>((a, e, i) => [...a, i ? a[i - 1] + ETAPAS_FORMA[i - 1].dur : 0], [])
// linha do tempo (s)
const T = props.forma
  ? { gaiola: 2.6, forma0: 2.6, forma1: 4.2, enche0: 4.2, enche1: 6.8, desforma0: 6.8, desforma1: 8.4, fim: 8.45 }
  : { gaiola: 2.2, forma0: 0, forma1: 0, enche0: 2.2, enche1: 4.8, desforma0: 0, desforma1: 0, fim: 0 }
const GIRO0 = props.forma ? 0 : 5.6
const GIRO1 = props.forma ? 0 : 10.6

let renderer: THREE.WebGLRenderer | undefined
let camera: THREE.PerspectiveCamera | undefined
let cena: THREE.Scene | undefined
let quadro = 0
let relogio = 0
let anterior = 0
let obs: ResizeObserver | undefined
const descartar: Array<{ dispose: () => void }> = []
const guarda = <X extends { dispose: () => void }>(x: X) => { descartar.push(x); return x }
let plano: THREE.Plane
let formaE: THREE.Group | undefined
let formaD: THREE.Group | undefined
let fundoForma: THREE.Mesh | undefined
let concreto: THREE.Mesh | undefined
let face: THREE.Mesh | undefined
let tClique = -1                 // forma: instante do clique que manda girar (−1: ainda de frente)
const DUR_GIRO = 4.5
let camE: THREE.PerspectiveCamera | undefined      // forma: vista da face, de frente
let etapaF = 0                                      // forma: etapa atual (= cliques)
let tEtapa = 0                                      // forma: relógio no início da etapa atual
const grupos: THREE.Object3D[][] = []               // forma: grupos de armadura, na ordem em que são colocados
const emit = defineEmits<{ etapa: [n: number, nome: string, dur: number] }>()

function texturaConcreto() {
  const cv = document.createElement('canvas')
  cv.width = cv.height = 256
  const g = cv.getContext('2d')!
  g.fillStyle = '#a7a9a8'
  g.fillRect(0, 0, 256, 256)
  // granulado e manchas suaves, sem exagero
  for (let i = 0; i < 2600; i++) {
    const v = 150 + Math.floor(Math.random() * 40)
    g.fillStyle = `rgba(${v},${v},${v - 4},0.35)`
    g.fillRect(Math.random() * 256, Math.random() * 256, 1.4, 1.4)
  }
  for (let i = 0; i < 14; i++) {
    const r = 20 + Math.random() * 50
    const x = Math.random() * 256
    const y = Math.random() * 256
    const gr = g.createRadialGradient(x, y, 0, x, y, r)
    gr.addColorStop(0, 'rgba(120,122,120,0.10)')
    gr.addColorStop(1, 'rgba(120,122,120,0)')
    g.fillStyle = gr
    g.fillRect(x - r, y - r, 2 * r, 2 * r)
  }
  const t = guarda(new THREE.CanvasTexture(cv))
  t.wrapS = t.wrapT = THREE.RepeatWrapping
  t.colorSpace = THREE.SRGBColorSpace
  return t
}

/** Face da seção: concreto hachurado com a armadura desenhada (mesma escala da geometria). */
function texturaFace() {
  const px = 6                                    // px por cm
  const w = 116 * px
  const h = (S.altura + 6) * px
  const cv = document.createElement('canvas')
  cv.width = w
  cv.height = h
  const g = cv.getContext('2d')!
  const X = (x: number) => (x + 58) * px
  const Y = (y: number) => h - (y + 3) * px
  g.fillStyle = '#d9dad8'
  g.fillRect(0, 0, w, h)
  g.save()
  g.beginPath()
  S.poligono.forEach(([x, y], i) => (i ? g.lineTo(X(x), Y(y)) : g.moveTo(X(x), Y(y))))
  g.closePath()
  g.clip()
  g.strokeStyle = 'rgba(90,92,92,0.55)'
  g.lineWidth = 2
  for (let k = -h; k < w; k += 26) { g.beginPath(); g.moveTo(k, h); g.lineTo(k + h, 0); g.stroke() }
  g.restore()
  const linha = (pts: number[][], cor: string, lw: number) => {
    g.strokeStyle = cor
    g.lineWidth = lw
    g.lineJoin = 'miter'
    g.beginPath()
    pts.forEach(([x, y], i) => (i ? g.lineTo(X(x), Y(y)) : g.moveTo(X(x), Y(y))))
    g.stroke()
  }
  const VERM = '#c81414'
  const AZUL = '#1846b8'
  linha(S.n8, AZUL, 9)
  for (const n7 of S.n7) linha(n7, VERM, 9)
  linha([[-S.n11.x, S.n11.y0], [S.n11.x, S.n11.y0], [S.n11.x, S.n11.y1], [-S.n11.x, S.n11.y1], [-S.n11.x, S.n11.y0]], VERM, 6)
  const bola = (x: number, y: number, d: number, cheio = true) => {
    g.beginPath()
    g.arc(X(x), Y(y), Math.max(d / 2 * px, 5), 0, 2 * Math.PI)
    if (cheio) { g.fillStyle = VERM; g.fill() }
    else { g.fillStyle = '#fff'; g.fill(); g.strokeStyle = VERM; g.lineWidth = 4; g.stroke() }
  }
  for (const b of S.fi25.pos) bola(b.x, b.y, S.fi25.d)
  for (const [x, y] of S.pele.pos) bola(x, y, S.pele.d + 0.8, false)
  for (const [x, y] of S.porta_misula.pos) bola(x, y, S.porta_misula.d + 0.8)
  for (const [x, y] of S.topo.pos) bola(x, y, S.topo.d + 0.6)
  g.strokeStyle = '#1f2a37'
  g.lineWidth = 5
  g.beginPath()
  S.poligono.forEach(([x, y], i) => (i ? g.lineTo(X(x), Y(y)) : g.moveTo(X(x), Y(y))))
  g.closePath()
  g.stroke()
  const t = guarda(new THREE.CanvasTexture(cv))
  t.colorSpace = THREE.SRGBColorSpace
  t.anisotropy = 4
  return { t, w: 116 * M, h: (S.altura + 6) * M }
}

function cria() {
  const c = new THREE.Scene()
  c.background = new THREE.Color('#ffffff')
  c.add(new THREE.HemisphereLight('#ffffff', '#b9bcc0', 1.7))
  const sol = new THREE.DirectionalLight('#ffffff', 1.5)
  sol.position.set(4, 6, 5)
  c.add(sol)
  plano = new THREE.Plane(new THREE.Vector3(0, -1, 0), 0)

  // concreto (extrudado ao longo de −z) e a face da frente
  const forma = new THREE.Shape(S.poligono.map(([x, y]) => new THREE.Vector2(x * M, y * M)))
  const geo = guarda(new THREE.ExtrudeGeometry(forma, { depth: L, bevelEnabled: false }))
  geo.translate(0, 0, -L)
  const tex = texturaConcreto()
  tex.repeat.set(0.8, 0.8)
  const matC = guarda(new THREE.MeshStandardMaterial({ color: '#d8d8d4', map: tex, roughness: 0.95, metalness: 0, clippingPlanes: [plano] }))
  concreto = new THREE.Mesh(geo, matC)
  c.add(concreto)
  const ft = texturaFace()
  const matF = guarda(new THREE.MeshBasicMaterial({ map: ft.t, toneMapped: false }))
  const fGeo = guarda(new THREE.ShapeGeometry(forma))
  // UV da face pela posição (mesma escala da textura)
  const uv = fGeo.getAttribute('position')
  const uvs: number[] = []
  for (let i = 0; i < uv.count; i++) uvs.push((uv.getX(i) + 0.58) / ft.w, (uv.getY(i) + 0.03) / ft.h)
  fGeo.setAttribute('uv', new THREE.Float32BufferAttribute(uvs, 2))
  face = new THREE.Mesh(fGeo, matF)
  face.position.z = 0.002
  c.add(face)

  // gaiola: barras longitudinais (cilindros) e estribos (linhas) ao longo da viga
  const matAco = guarda(new THREE.MeshLambertMaterial({ color: '#5a6067' }))
  const longas: [number, number, number][] = [
    ...S.fi25.pos.map(b => [b.x, b.y, S.fi25.d] as [number, number, number]),
    ...S.pele.pos.map(([x, y]) => [x, y, S.pele.d] as [number, number, number]),
    ...S.porta_misula.pos.map(([x, y]) => [x, y, S.porta_misula.d] as [number, number, number]),
    ...S.topo.pos.map(([x, y]) => [x, y, S.topo.d] as [number, number, number]),
  ]
  const cil = guarda(new THREE.CylinderGeometry(1, 1, L, 6).rotateX(Math.PI / 2))
  const barras = (lista: [number, number, number][]) => {
    const inst = new THREE.InstancedMesh(cil, matAco, lista.length)
    const m4 = new THREE.Matrix4()
    lista.forEach(([x, y, d], i) => {
      const r = Math.max(d, 1.2) * M / 2
      m4.makeScale(r, r, 1).setPosition(x * M, y * M, -L / 2)
      inst.setMatrixAt(i, m4)
    })
    c.add(inst)
    return inst
  }
  const b25 = barras(longas.slice(0, S.fi25.pos.length))
  const n0 = S.fi25.pos.length
  const bPele = barras(longas.slice(n0, n0 + S.pele.pos.length))
  const bMis = barras(longas.slice(n0 + S.pele.pos.length, n0 + S.pele.pos.length + S.porta_misula.pos.length))
  const bTopo = barras(longas.slice(n0 + S.pele.pos.length + S.porta_misula.pos.length))
  const nPos = 185
  const matEst = guarda(new THREE.LineBasicMaterial({ color: '#4f555c', transparent: true, opacity: 0.85 }))
  const estribos = (polis: number[][][]) => {
    const seg: number[] = []
    for (let k = 0; k < nPos; k++) {
      const z = -0.05 - k * (L - 0.1) / (nPos - 1)
      for (const p of polis) {
        for (let i = 1; i < p.length; i++) seg.push(p[i - 1][0] * M, p[i - 1][1] * M, z, p[i][0] * M, p[i][1] * M, z)
      }
    }
    const gSeg = guarda(new THREE.BufferGeometry())
    gSeg.setAttribute('position', new THREE.Float32BufferAttribute(seg, 3))
    // estribos em aço cinza-escuro: de longe, as pontas que saem da mesa ficam discretas
    const ls = new THREE.LineSegments(gSeg, matEst)
    c.add(ls)
    return ls
  }
  const eN7 = estribos(S.n7)
  const eN8 = estribos([S.n8])
  const eN11 = estribos([[[-S.n11.x, S.n11.y0], [S.n11.x, S.n11.y0], [S.n11.x, S.n11.y1], [-S.n11.x, S.n11.y1], [-S.n11.x, S.n11.y0]]])
  // ordem de colocação: barras Ø 25 do talão; estribos N8 e N7 com as barras da mísula; pele; mesa (barras de cima e N11)
  grupos.splice(0, grupos.length, [b25], [eN8, eN7, bMis], [bPele], [bTopo, eN11])

  // fôrma metálica: duas cascas laterais (chapas + enrijecedores) e o fundo
  if (props.forma) {
    const matChapa = guarda(new THREE.MeshStandardMaterial({ color: '#7f8b96', metalness: 0.55, roughness: 0.45, side: THREE.DoubleSide }))
    const matEnr = guarda(new THREE.MeshStandardMaterial({ color: '#56606a', metalness: 0.5, roughness: 0.5 }))
    const lado = (s: number) => {
      const gr = new THREE.Group()
      // chapa: o meio contorno da seção, afastado 1 cm, com 1,5 cm de espessura, extrudado ao longo da viga
      const meia = S.poligono.filter(([x]) => s * x > 0).map(([x, y]) => [x * M, y * M] as [number, number])
      meia.sort((a, b) => a[1] - b[1])
      const fora = meia.map(([x, y]) => [x + s * 0.025, y] as [number, number])
      const dentro = meia.map(([x, y]) => [x + s * 0.01, y] as [number, number])
      const contorno = [...dentro, ...fora.reverse()].map(([x, y]) => new THREE.Vector2(x, y))
      const gCh = guarda(new THREE.ExtrudeGeometry(new THREE.Shape(contorno), { depth: L, bevelEnabled: false }))
      gCh.translate(0, 0, -L)
      gr.add(new THREE.Mesh(gCh, matChapa))
      const enr = guarda(new THREE.BoxGeometry(0.06, H + 0.1, 0.05))
      for (let z = -0.4; z > -L; z -= 1.15) {
        const e = new THREE.Mesh(enr, matEnr)
        e.position.set(s * (BM / 2 + 0.05), H / 2, z)
        gr.add(e)
      }
      c.add(gr)
      return gr
    }
    formaE = lado(-1)
    formaD = lado(1)
    fundoForma = new THREE.Mesh(guarda(new THREE.BoxGeometry(0.62, 0.02, L)), matChapa)
    fundoForma.position.set(0, -0.012, -L / 2)
    c.add(fundoForma)
  }
  return c
}

const cantos = (x0: number, x1: number, y0: number, y1: number, z0: number, z1: number) =>
  [x0, x1].flatMap(x => [y0, y1].flatMap(y => [z0, z1].map(z => new THREE.Vector3(x, y, z))))

/** Distância mínima para que todos os cantos fiquem dentro do quadro (com margem), na direção dada. */
function enquadra(alvo: THREE.Vector3, dir: THREE.Vector3, pts: THREE.Vector3[], margem = 0.86, camAlvo?: THREE.PerspectiveCamera) {
  const cam = camAlvo ?? camera!
  let lo = 0.5
  let hi = 200
  for (let k = 0; k < 28; k++) {
    const d = (lo + hi) / 2
    cam.position.copy(alvo).addScaledVector(dir, d)
    cam.lookAt(alvo)
    cam.updateMatrixWorld()
    let ok = true
    for (const p of pts) {
      const v = p.clone().project(cam)
      if (v.z > 1 || Math.abs(v.x) > margem || Math.abs(v.y) > margem) { ok = false; break }
    }
    if (ok) hi = d
    else lo = d
  }
  cam.position.copy(alvo).addScaledVector(dir, hi)
  cam.lookAt(alvo)
  cam.updateMatrixWorld()
}

function quadroEm(t: number) {
  if (!camera || !cena || !renderer || !caixa.value) return
  if (props.forma) return quadroForma(t)
  const girando = false
  const tt = t
  // concreto enchendo de baixo para cima
  const enche = suave((tt - T.enche0) / (T.enche1 - T.enche0))
  plano.constant = enche <= 0 ? -1 : enche * (H + 0.02) + (enche >= 1 ? 10 : 0)
  if (concreto) concreto.visible = enche > 0
  if (face) face.visible = true
  if (props.forma && formaE && formaD && fundoForma) {
    const fecha = suave((tt - T.forma0) / (T.forma1 - T.forma0))
    const abre = suave((tt - T.desforma0) / (T.desforma1 - T.desforma0))
    const afasta = (1 - fecha) * 0.4 + abre * 0.4
    formaE.position.x = -afasta
    formaD.position.x = afasta
    formaE.position.y = formaD.position.y = abre * 0.25
    const vis = fecha > 0.01 && abre < 0.99
    formaE.visible = formaD.visible = fundoForma.visible = vis
    fase.value = girando ? '' : tt < T.forma0 ? 'armadura (gaiola)' : tt < T.enche0 ? 'fôrma metálica fechando' : tt < T.desforma0 ? 'concretagem' : tt < T.desforma1 ? 'desforma' : 'seção pronta'
  }
  else {
    fase.value = ''
  }
  // câmera: de frente, perto da seção, até a perspectiva com a viga inteira
  const g = props.forma ? (girando ? suave((t - tClique) / DUR_GIRO) : 0) : suave((t - GIRO0) / (GIRO1 - GIRO0))
  const az = lerp(0, props.forma ? 58 : 52, g) * RAD
  const el = lerp(props.forma ? 1 : 2, props.forma ? 16 : 20, g) * RAD
  // de frente, campo estreito (quase sem perspectiva: a gaiola não "abre" para o fundo); depois, perspectiva normal
  const fov = lerp(props.forma ? 6 : 30, 30, props.forma ? g : 1)
  if (Math.abs(camera.fov - fov) > 1e-3) { camera.fov = fov; camera.updateProjectionMatrix() }
  const dir = new THREE.Vector3(Math.sin(az) * Math.cos(el), Math.sin(el), Math.cos(az) * Math.cos(el))
  const zFoco = lerp(-0.6, -L, g)
  const alvo = new THREE.Vector3(0, H / 2, zFoco / 2)
  const larg = BM / 2 + 0.05
  enquadra(alvo, dir, cantos(-larg, larg, -0.05, H + 0.25, zFoco, 0.02), props.forma ? lerp(0.9, 0.84, g) : 0.86)
  renderer.render(cena, camera)
  // cotas no fim da volta da câmera
  if (!props.forma || girando) {
    const a = props.forma ? suave((t - tClique - DUR_GIRO - 0.1) / 0.8) : suave((t - GIRO1 - 0.2) / 0.8)
    const w = caixa.value.clientWidth
    const h = caixa.value.clientHeight
    const tl = (p: THREE.Vector3) => { const v = p.clone().project(camera!); return [(v.x + 1) / 2 * w, (1 - v.y) / 2 * h] }
    const off = 0.35
    const a0 = tl(new THREE.Vector3(BM / 2 + off, 0, 0))
    const a1 = tl(new THREE.Vector3(BM / 2 + off, 0, -L))
    const b0 = tl(new THREE.Vector3(BM / 2 + off, 0, 0.25))
    const b1 = tl(new THREE.Vector3(BM / 2 + off, H, 0.25))
    cotas.value = {
      a,
      l: [[...a0, ...a1], [...b0, ...b1]],
      t: [
        { x: (a0[0] + a1[0]) / 2 + 10, y: (a0[1] + a1[1]) / 2 + 14, s: '23 m' },
        { x: b0[0] + 8, y: (b0[1] + b1[1]) / 2 - 12, s: `${(S.altura / 100).toFixed(2).replace('.', ',')} m` },
      ],
    }
  }
}

/** Forma: etapa atual (cliques), tempo dentro dela, duas vistas (face de frente | perspectiva) e as cotas no fim. */
function quadroForma(t: number) {
  if (!camera || !camE || !cena || !renderer || !caixa.value) return
  const e = etapaF
  const dt = Math.min(Math.max(0, t - tEtapa), ETAPAS_FORMA[e].dur)
  const tt = Math.min(INICIO_F[e] + dt, T.fim)
  // armadura: cada grupo entra na sua vez, durante a etapa 0
  const nG = grupos.length
  grupos.forEach((gs, i) => {
    const k = e > 0 ? 1 : suave((tt - i * T.gaiola / nG) / (T.gaiola / nG * 0.8))
    for (const o of gs) { o.visible = k > 0.02; o.position.y = (1 - k) * 0.6 }
  })
  const enche = suave((tt - T.enche0) / (T.enche1 - T.enche0))
  plano.constant = enche <= 0 ? -1 : enche * (H + 0.02) + (enche >= 1 ? 10 : 0)
  if (concreto) concreto.visible = enche > 0
  if (face) face.visible = false
  if (formaE && formaD && fundoForma) {
    const fecha = suave((tt - T.forma0) / (T.forma1 - T.forma0))
    const abre = suave((tt - T.desforma0) / (T.desforma1 - T.desforma0))
    const afasta = (1 - fecha) * 0.4 + abre * 0.4
    formaE.position.x = -afasta
    formaD.position.x = afasta
    formaE.position.y = formaD.position.y = abre * 0.25
    formaE.visible = formaD.visible = fundoForma.visible = fecha > 0.01 && abre < 0.99
  }
  fase.value = ETAPAS_FORMA[e].nome
  const w = caixa.value.clientWidth
  const h = caixa.value.clientHeight
  const wE = Math.round(w * 0.42)
  // esquerda: a face, de frente, com campo estreito
  camE.aspect = wE / h
  camE.updateProjectionMatrix()
  enquadra(new THREE.Vector3(0, H / 2, -0.3), new THREE.Vector3(0, 0.017, 1), cantos(-(BM / 2 + 0.45), BM / 2 + 0.45, -0.05, H + 0.25, -0.6, 0.02), 0.9, camE)
  // direita: perspectiva, um trecho da viga; na etapa 4 a câmera recua até a viga inteira
  const g = e === 4 ? suave(dt / DUR_GIRO) : 0
  const az = lerp(52, 58, g) * RAD
  const el = lerp(14, 16, g) * RAD
  camera.aspect = (w - wE) / h
  if (Math.abs(camera.fov - 30) > 1e-3) camera.fov = 30
  camera.updateProjectionMatrix()
  const zFoco = lerp(-3.2, -L, g)
  enquadra(new THREE.Vector3(0, H / 2, zFoco / 2), new THREE.Vector3(Math.sin(az) * Math.cos(el), Math.sin(el), Math.cos(az) * Math.cos(el)),
    cantos(-(BM / 2 + 0.45), BM / 2 + 0.45, -0.05, H + 0.3, zFoco, 0.02), 0.86)
  renderer.setScissorTest(true)
  renderer.setViewport(0, 0, wE, h)
  renderer.setScissor(0, 0, wE, h)
  renderer.render(cena, camE)
  renderer.setViewport(wE, 0, w - wE, h)
  renderer.setScissor(wE, 0, w - wE, h)
  renderer.render(cena, camera)
  renderer.setScissorTest(false)
  divisa.value = wE
  if (e === 4) {
    const a = suave((dt - DUR_GIRO + 0.6) / 0.6)
    const tl = (p: THREE.Vector3) => { const v = p.clone().project(camera!); return [wE + (v.x + 1) / 2 * (w - wE), (1 - v.y) / 2 * h] }
    const off = 0.35
    const a0 = tl(new THREE.Vector3(BM / 2 + off, 0, 0))
    const a1 = tl(new THREE.Vector3(BM / 2 + off, 0, -L))
    const b0 = tl(new THREE.Vector3(BM / 2 + off, 0, 0.25))
    const b1 = tl(new THREE.Vector3(BM / 2 + off, H, 0.25))
    cotas.value = { a, l: [[...a0, ...a1], [...b0, ...b1]], t: [
      { x: (a0[0] + a1[0]) / 2 + 10, y: (a0[1] + a1[1]) / 2 + 14, s: '23 m' },
      { x: b0[0] + 8, y: (b0[1] + b1[1]) / 2 - 12, s: `${(S.altura / 100).toFixed(2).replace('.', ',')} m` },
    ] }
  }
  else if (cotas.value.l.length) cotas.value = { l: [], t: [], a: 0 }
}

function laco(agora: number) {
  quadro = 0
  if (!ativo.value || estatico.value) return
  relogio += Math.min(0.1, (agora - anterior) / 1000)
  anterior = agora
  quadroEm(relogio)
  // termina parada: no custo, depois do giro; na forma, no fim da etapa atual (o clique seguinte religa)
  if (props.forma ? relogio < tEtapa + ETAPAS_FORMA[etapaF].dur + 0.3 : relogio < GIRO1 + 1.2) quadro = requestAnimationFrame(laco)
}

function ajusta() {
  if (!renderer || !camera || !caixa.value) return
  const w = caixa.value.clientWidth
  const h = caixa.value.clientHeight
  if (!w || !h) return
  const escala = caixa.value.getBoundingClientRect().width / w || 1
  renderer.setPixelRatio(LEVE ? DPR_LEVE : Math.min(1.75, (window.devicePixelRatio || 1) * escala))
  renderer.setSize(w, h, false)
  camera.aspect = w / h
  camera.updateProjectionMatrix()
  quadroEm(relogio)
}

function inicia() {
  if (renderer || estatico.value || !ativo.value || !tela.value) return
  try {
    renderer = new THREE.WebGLRenderer({ canvas: tela.value, antialias: true, powerPreference: 'low-power' })
  }
  catch { renderer = undefined; return }
  renderer.outputColorSpace = THREE.SRGBColorSpace
  renderer.localClippingEnabled = true
  camera = new THREE.PerspectiveCamera(30, 1.5, 0.05, 400)
  if (props.forma) camE = new THREE.PerspectiveCamera(6, 1, 0.05, 400)
  cena = cria()
  relogio = 0
  tClique = -1
  etapaF = props.forma ? Math.min(4, Number($clicks.value) || 0) : 0
  tEtapa = 0
  if (props.forma) emit('etapa', etapaF, ETAPAS_FORMA[etapaF].nome, ETAPAS_FORMA[etapaF].dur)
  obs = new ResizeObserver(ajusta)
  obs.observe(caixa.value!)
  ajusta()
  pronto.value = true
  anterior = performance.now()
  quadro = requestAnimationFrame(laco)
  ;(window as any).__vigaArmada = { relogio: () => relogio, fixa: (t: number) => { relogio = t; quadroEm(t); fase.value = '' }, gira: () => { tClique = relogio },
    etapa: (n: number) => { etapaF = n; tEtapa = relogio - 99; quadroEm(relogio); fase.value = '' } }
}

function encerra() {
  if (quadro) cancelAnimationFrame(quadro)
  quadro = 0
  obs?.disconnect()
  obs = undefined
  for (const d of descartar.splice(0)) d.dispose()
  if (renderer) { renderer.dispose(); renderer.forceContextLoss(); renderer = undefined }
  cena = undefined
  camera = undefined
  camE = undefined
  pronto.value = false
}

// forma: cada clique leva à etapa seguinte na hora (a anterior termina de vez); voltar o clique volta uma etapa
watch(() => Number($clicks.value) || 0, (n) => {
  if (!props.forma) return
  etapaF = Math.min(4, Math.max(0, n))
  tEtapa = relogio
  emit('etapa', etapaF, ETAPAS_FORMA[etapaF].nome, ETAPAS_FORMA[etapaF].dur)
  if (!quadro && renderer) { anterior = performance.now(); quadro = requestAnimationFrame(laco) }
})
onMounted(() => requestAnimationFrame(inicia))
onBeforeUnmount(encerra)
watch(ativo, v => (v ? requestAnimationFrame(inicia) : encerra()))
watch(estatico, v => (v ? encerra() : requestAnimationFrame(inicia)))
</script>

<template>
  <div ref="caixa" class="viga-armada">
    <img v-if="estatico || !pronto" :src="imagem" class="estatica"
      :alt="forma ? 'Fôrma metálica da longarina' : 'Longarina com a seção armada e as cotas'">
    <canvas v-show="pronto && !estatico" ref="tela" />
    <svg v-if="pronto" class="cotas" :style="{ opacity: cotas.a }">
      <line v-for="(l, i) in cotas.l" :key="i" :x1="l[0]" :y1="l[1]" :x2="l[2]" :y2="l[3]" />
    </svg>
    <div v-for="(r, i) in (pronto ? cotas.t : [])" :key="i" class="rot" 
      :style="{ left: `${r.x}px`, top: `${r.y}px`, opacity: cotas.a }">{{ r.s }}</div>
    <div v-if="pronto && forma && fase" class="fase">{{ fase }}</div>
    <div v-if="pronto && forma && divisa" class="divisa" :style="{ left: `${divisa}px` }" />
    <div v-if="pronto && forma && divisa" class="vista" :style="{ left: '0px' }">face, de frente</div>
    <div v-if="pronto && forma && divisa" class="vista" :style="{ left: `${divisa + 6}px` }">perspectiva</div>
    <div v-if="pronto && rotulo" class="rotulo">{{ rotulo }}</div>
  </div>
</template>

<style scoped>
.viga-armada { position: relative; width: 100%; height: 100%; min-height: 0; overflow: hidden; background: #fff; }
.viga-armada canvas { display: block; width: 100%; height: 100%; }
.estatica { display: block; width: 100%; height: 100%; object-fit: contain; }
.cotas { position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none; }
.cotas line { stroke: #1f2a37; stroke-width: 1.4; }
.rot { position: absolute; transform: translate(0, -50%); font-size: 18px; font-weight: 700; color: #1f2a37; white-space: nowrap;
  text-shadow: 0 0 3px #fff, 0 0 3px #fff; pointer-events: none; }
.rot.dir { transform: translate(-100%, -50%); }
.fase { position: absolute; left: 0; top: 0; padding: 2px 8px; font-size: 18px; font-weight: 700; color: #fff; background: #1f2a37; border-radius: 2px; }
.divisa { position: absolute; top: 0; bottom: 0; width: 1px; background: #c9ced6; }
.vista { position: absolute; bottom: 0; font-size: 18px; color: #6b7280; }
.rotulo { position: absolute; left: 0; bottom: 0; right: 0; font-size: 18px; line-height: 1.2; color: #1f2a37; background: rgba(255,255,255,0.88); padding: 2px 4px; }
</style>
