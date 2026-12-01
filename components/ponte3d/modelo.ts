// Modelo 3D da ponte (Perfil 4, Seção E0) para o componente Ponte3D.vue.
// Toda a geometria vem de geometria.json, exportado de entrega-1/scripts/geom_e1.py (metros).
// Eixos do three.js: X = estaca (m), Y = cota (m), Z = transversal (m), com o eixo da rodovia em Z = 0.
// O que é esquemático (não está no projeto): comprimento das estacas, perfil da barreira New Jersey
// e a largura do terreno para os lados.
import * as THREE from 'three'
import G from './geometria.json'

export const ETAPAS = [
  'Terreno e níveis d\'água',
  '1. Fundações: estacas e blocos',
  '2. Pilares, travessas e cortinas',
  '3. Aterro de acesso de E1',
  '4. Lançamento das longarinas, tramo a tramo',
  '5. Transversinas nas armaduras de espera',
  '6. Pré-lajes e capa de concreto',
  '7. Aterro de E2',
  '8. Capa asfáltica, barreiras e juntas',
]
// duração de cada etapa (s)
export const DURACAO = [1.0, 2.6, 2.6, 1.6, 7.0, 2.2, 3.2, 1.6, 2.6]

export interface Peca {
  obj: THREE.Object3D
  etapa: number
  atraso: number          // 0 a 1, dentro da etapa
  minY?: number           // fundo da geometria (local), para a peça crescer a partir dele
  cresce?: boolean        // moldada no local: cresce de baixo para cima em vez de cair
  modo: 'sobe' | 'desce' | 'lanca' | 'fixo'
  alvo: THREE.Vector3
  lanca0?: number         // x de partida da longarina (lançamento a partir de E1)
  x0: number              // menor x da peça (para a vista de frente)
}

export type Grupo = 'sempre' | 'frente' | 'lado' | 'cotaLado' | 'normal' | 'cheia' | 's3l' | 's3s'

/** Texto desenhado por cima do 3D (HTML no slide, canvas 2D nas imagens estáticas), sempre com letra grande. */
export interface Rotulo {
  texto: string
  pos: THREE.Vector3
  grupo: Grupo
  ancora?: 'centro' | 'esq' | 'dir'
  dy?: number             // deslocamento vertical em px lógicos (negativo = para cima)
}

/** Linha fina desenhada por cima do 3D: cota, eixo de simetria (traço-ponto) ou nível d'água. */
export interface Cota {
  a: THREE.Vector3
  b: THREE.Vector3
  grupo: Grupo
  estilo: 'cota' | 'eixo' | 'tracejada' | 'cheio'
}

export interface Modelo {
  cena: THREE.Scene
  pecas: Peca[]
  alvos: THREE.Mesh[]     // malhas para o hover
  centro: THREE.Vector3
  rotulos: Rotulo[]
  cotas: Cota[]
  /** Refaz o volume de água no nível dado (m). */
  ajustaAgua: (nivel: number) => void
  /** Materiais compartilhados da cena (para esmaecer tudo no modo destaque). */
  materiais: THREE.Material[]
  /** Planos de corte globais do renderer (x mínimo, x máximo, z mínimo). */
  planos: THREE.Plane[]
  /** Corte da cena: tudo com x < xc, x > xFar ou z < zMin some; `natural` é a opacidade de terreno, água e aterros. */
  ajustaCorte: (c?: Corte) => void
  /** Modo vistas: u = 0 é a vista de frente (corte no meio do tramo 2), u = 1 a de lado. Contínuo em u. */
  aplicaGiro: (u: number) => void
  descarta: () => void
  /** Treliça lançadeira (só durante a etapa 4). */
  trelica?: THREE.Object3D
}

export interface Corte { xc?: number, xFar?: number, zMin?: number, natural?: number, chao?: number, secao?: number }

export const NIVEL_NORMAL = G.cmn as number   // C.M.N. 4,65 m (geom_e1.py: CMN)
export const NIVEL_CHEIA = G.cmc as number    // C.M.C. 8,87 m (geom_e1.py: CMC)
export const X_CORTE = 34.0                   // corte da vista de frente: meio do tramo 2, antes da transversina

const COR = {
  terreno: 0xd9cfb8, aterro: 0xc7ba9a, agua: 0x9cc8ea, aguaFace: 0x6fa9d6, corte: 0x4a5059,
  infra: 0xb9b9b3, estaca: 0xa5a5a0, longarina: 0xd9d9d3, transversina: 0xc4c4be,
  prelaje: 0xcfcfc9, laje: 0xe6e6e0, pavimento: 0x5a5e64, barreira: 0xededea, neoprene: 0x26282c,
  aresta: 0x2a2f36,
}
/** Slide do método construtivo: pré-moldado em tom quente, moldado no local em tom frio (legenda no slide). */
export const COR_PRE = 0xd9a066
export const COR_LOCAL = 0x8fb0cc
const COR_FAB = { ...COR, longarina: COR_PRE, prelaje: 0xe4b98a, infra: COR_LOCAL, estaca: 0x7f9fbb,
  transversina: 0x9dbad3, laje: 0xb8cde0, barreira: 0xc9d8e6 }

const L_ESTACA = 6.0 // m, esquemático (o projeto não fixa o comprimento)

function terZ(x: number): number {
  const T = G.terreno as number[][]
  if (x <= T[0][0]) return T[0][1] + G.slopeE * (x - T[0][0])
  const u = T[T.length - 1]
  if (x >= u[0]) return u[1] + G.slopeD * (x - u[0])
  for (let i = 0; i < T.length - 1; i++) {
    const [x1, z1] = T[i]
    const [x2, z2] = T[i + 1]
    if (x >= x1 && x <= x2) return z1 + (z2 - z1) * (x - x1) / (x2 - x1)
  }
  return u[1]
}

/** Prisma: polígono em (z transversal, y) extrudado ao longo de X por L. */
function prismaX(pts: number[][], L: number): THREE.BufferGeometry {
  const s = new THREE.Shape(pts.map(([z, y]) => new THREE.Vector2(-z, y)))
  const g = new THREE.ExtrudeGeometry(s, { depth: L, bevelEnabled: false })
  g.rotateY(Math.PI / 2)
  return g
}

/** Prisma: polígono em (x, y) extrudado ao longo de Z, de z0 a z1. */
function prismaZ(pts: number[][], z0: number, z1: number): THREE.BufferGeometry {
  const s = new THREE.Shape(pts.map(([x, y]) => new THREE.Vector2(x, y)))
  const g = new THREE.ExtrudeGeometry(s, { depth: z1 - z0, bevelEnabled: false })
  g.translate(0, 0, z0)
  return g
}

const fmt = (v: number, casas = 2) => v.toFixed(casas).replace('.', ',')

/** Trechos molhados do perfil no nível h: polígonos (x, y) fechados entre a superfície e o terreno. */
function poligonosDeAgua(perfil: number[][], h: number): number[][][] {
  const out: number[][][] = []
  let atual: number[][] | null = null
  for (let i = 0; i < perfil.length - 1; i++) {
    const [x1, y1] = perfil[i]
    const [x2, y2] = perfil[i + 1]
    if (y1 >= h && y2 < h) atual = [[x1 + (x2 - x1) * (y1 - h) / (y1 - y2), h]]
    if (atual && y2 < h) atual.push([x2, y2])
    if (atual && y1 < h && y2 >= h) {
      atual.push([x1 + (x2 - x1) * (h - y1) / (y2 - y1), h])
      if (atual.length >= 3) out.push(atual)
      atual = null
    }
  }
  return out
}

export function criaModelo(fabricacao = false): Modelo {
  const cena = new THREE.Scene()
  cena.background = new THREE.Color(0xffffff)
  cena.add(new THREE.HemisphereLight(0xffffff, 0x8a8f98, 1.9))
  const sol = new THREE.DirectionalLight(0xffffff, 1.5)
  sol.position.set(-40, 80, 60)
  cena.add(sol)

  const pecas: Peca[] = []
  const alvos: THREE.Mesh[] = []
  const rotulos: Rotulo[] = []
  const cotas: Cota[] = []
  const V = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z)
  const lixo: { dispose: () => void }[] = []
  const mats = new Map<string, THREE.Material>()
  const arestas = new WeakMap<THREE.BufferGeometry, THREE.BufferGeometry>()
  const matAresta = new THREE.LineBasicMaterial({ color: COR.aresta, transparent: true, opacity: 0.55 })
  lixo.push(matAresta)

  function mat(nome: keyof typeof COR, extra: THREE.MeshLambertMaterialParameters = {}): THREE.Material {
    const k = nome + JSON.stringify(extra)
    if (!mats.has(k)) {
      const m = new THREE.MeshLambertMaterial({ color: (fabricacao ? COR_FAB : COR)[nome], side: THREE.DoubleSide, ...extra })
      mats.set(k, m)
      lixo.push(m)
    }
    return mats.get(k)!
  }

  function geo<T extends THREE.BufferGeometry>(g: T): T {
    lixo.push(g)
    return g
  }

  function peca(g: THREE.BufferGeometry, m: THREE.Material, nome: string, etapa: number, atraso: number,
    modo: Peca['modo'], pos: [number, number, number] = [0, 0, 0], comAresta = true): THREE.Mesh {
    const malha = new THREE.Mesh(g, m)
    malha.position.set(...pos)
    malha.userData.nome = nome
    if (comAresta) {
      if (!arestas.has(g)) arestas.set(g, geo(new THREE.EdgesGeometry(g, 30)))
      malha.add(new THREE.LineSegments(arestas.get(g)!, matAresta))
    }
    cena.add(malha)
    alvos.push(malha)
    if (!g.boundingBox) g.computeBoundingBox()
    // pré-moldadas (longarinas e pré-lajes) chegam prontas; o resto é moldado no local e cresce
    const cresce = (modo === 'desce' || modo === 'sobe') && !/^(Pré-laje|Aterro|Capa asfáltica)/.test(nome)
    pecas.push({ obj: malha, etapa, atraso, modo, alvo: malha.position.clone(), x0: g.boundingBox!.min.x + pos[0],
      minY: g.boundingBox!.min.y, cresce })
    return malha
  }

  // ---------- terreno, água e rótulos dos eixos (etapa 0) ----------
  const X0 = -17
  const X1 = 111
  const ZT = 18.5
  const perfil: number[][] = [[X0, -2.6], [X0, terZ(X0)]]
  for (const [x, z] of G.terreno as number[][]) perfil.push([x, z])
  perfil.push([X1, terZ(X1)], [X1, -2.6])
  const terreno = peca(geo(prismaZ(perfil, -ZT, ZT)),
    mat('terreno', { transparent: true, opacity: 0.5, depthWrite: false }), 'Terreno natural (Perfil 4)', 0, 0, 'fixo')
  terreno.renderOrder = 1
  // água como volume: superfície + faces de corte nas bordas do bloco de terreno, seguindo o perfil
  const linhaTerreno = perfil.slice(1, -1)
  const matAgua = [
    mat('aguaFace', { transparent: true, opacity: 0.78, depthWrite: false }),   // faces de corte (z = ±ZT)
    mat('agua', { transparent: true, opacity: 0.72, depthWrite: false }),       // superfície
  ]
  const agua = new THREE.Group()
  cena.add(agua)
  let nivelFeito = Number.NaN
  function ajustaAgua(nivel: number) {
    if (Math.abs(nivel - nivelFeito) < 0.01) return
    nivelFeito = nivel
    for (const f of [...agua.children] as THREE.Mesh[]) {
      agua.remove(f)
      f.geometry.dispose()
      const k = alvos.indexOf(f)
      if (k >= 0) alvos.splice(k, 1)
    }
    for (const pol of poligonosDeAgua(linhaTerreno, nivel)) {
      const m = new THREE.Mesh(prismaZ(pol, -ZT, ZT), matAgua)
      m.renderOrder = 2
      m.userData.nome = `Água: normal ${fmt(NIVEL_NORMAL)} m (C.M.N.), cheia ${fmt(NIVEL_CHEIA)} m (C.M.C.)`
      agua.add(m)
      alvos.push(m)
    }
  }
  ajustaAgua(NIVEL_NORMAL)
  // linhas e rótulos dos dois níveis, na face da frente do bloco de terreno
  for (const [h, grupo, estilo, xr] of [[NIVEL_NORMAL, 'normal', 'cheio', 31.5], [NIVEL_CHEIA, 'cheia', 'tracejada', 81]] as [number, Grupo, Cota['estilo'], number][]) {
    for (const pol of poligonosDeAgua(linhaTerreno, h)) {
      cotas.push({ a: V(pol[0][0], h, ZT), b: V(pol[pol.length - 1][0], h, ZT), grupo, estilo })
    }
    rotulos.push({ texto: `${grupo === 'normal' ? 'nível normal' : 'cheia'} ${fmt(h)} m`, pos: V(xr, h, ZT), grupo, dy: 15 })
  }
  for (const [nome, x] of G.eixos as [string, number][]) {
    rotulos.push({ texto: nome, pos: V(x, G.zPav + 2.2, 0), grupo: 'lado', dy: -12 })
  }

  // ---------- geometrias repetidas ----------
  const hw = { t: G.talao / 2, a: G.alma / 2, m: G.mesa / 2 }
  const [n1, n2, n3, n4] = G.iNiveis as number[]
  const perfilI = [[-hw.t, 0], [hw.t, 0], [hw.t, n1], [hw.a, n2], [hw.a, n3], [hw.m, n4], [hw.m, G.hLong],
    [-hw.m, G.hLong], [-hw.m, n4], [-hw.a, n3], [-hw.a, n2], [-hw.t, n1]]
  const lViga = (G.vigas as number[][])[0][1] - (G.vigas as number[][])[0][0]
  const gViga = geo(prismaX(perfilI, lViga))
  const gPilar = (h: number) => geo(new THREE.CylinderGeometry(G.dPilar / 2, G.dPilar / 2, h, 20))
  const gEstaca = geo(new THREE.CylinderGeometry(G.dEst / 2, G.dEst / 2, L_ESTACA, 12))
  const [bx, bz, bh] = G.bloco as number[]
  const gBloco = geo(new THREE.BoxGeometry(bx, bh, bz))
  const gNeo = geo(new THREE.BoxGeometry(0.30, G.neo[2], 0.30))
  const gCalco = (G.calcos as number[]).map(h => geo(new THREE.BoxGeometry(0.40, h, 0.40)))
  const larg = G.larg as number
  const xl = G.xlLocal as number[]
  const dy = (u: number) => 0.02 * (u - xl[0])   // caimento de 2% a partir da longarina externa

  const eixos = G.eixos as [string, number][]
  const pilares = eixos.filter(([n]) => n.startsWith('P'))
  const vigas = G.vigas as number[][]

  for (const s of [1, -1]) {
    const zDe = (u: number) => s * (G.juntaLong / 2 + larg - u)   // u medido da borda externa
    const zMeio = zDe(larg / 2)

    // ---------- 1. fundações ----------
    pilares.forEach(([nome, x], ip) => {
      const topo = (G.blocoTopo as Record<string, number>)[nome]
      ;(G.pilarY as number[]).forEach((u) => {
        const z = zDe(u)
        for (const dz of [-G.estDy, G.estDy]) {
          peca(gEstaca, mat('estaca'), `Estaca hélice contínua Ø 80 (${nome})`, 1, 0.1 * ip, 'sobe',
            [x, topo - bh - L_ESTACA / 2, z + dz], false)
        }
        peca(gBloco, mat('infra'), `Bloco de ${nome}: 1,60 × 3,60 × 1,50 m`, 1, 0.35 + 0.1 * ip, 'desce',
          [x, topo - bh / 2, z])
      })
    })
    for (const nome of ['E1', 'E2'] as const) {
      const e = (G.encontros as any)[nome]
      const [b0, b1] = e.bloco as number[]
      for (const xe of e.estacas as number[]) {
        for (let k = 0; k < 6; k++) {
          peca(gEstaca, mat('estaca'), `Estaca Ø 80 do encontro ${nome}`, 1, nome === 'E1' ? 0 : 0.3, 'sobe',
            [xe, e.bloco_topo - G.blocoEnc[1] - L_ESTACA / 2, zDe(1.575 + 2.4 * k)], false)
        }
      }
      peca(geo(new THREE.BoxGeometry(b1 - b0, G.blocoEnc[1], larg)), mat('infra'), `Bloco corrido do encontro ${nome}`,
        1, nome === 'E1' ? 0.3 : 0.6, 'desce', [(b0 + b1) / 2, e.bloco_topo - G.blocoEnc[1] / 2, zMeio])

      // ---------- 2. cortinas ----------
      const c = [...(e.cortina as number[])].sort((a, b) => a - b)
      const hc = G.zApoio - e.bloco_topo
      peca(geo(new THREE.BoxGeometry(c[1] - c[0], hc, larg)), mat('infra'), `Cortina do encontro ${nome} (berço de apoio)`,
        2, nome === 'E1' ? 0.1 : 0.5, 'desce', [(c[0] + c[1]) / 2, e.bloco_topo + hc / 2, zMeio])
      const t = [...(e.testa as number[])].sort((a, b) => a - b)
      const ht = G.zLaje - G.zApoio
      peca(geo(new THREE.BoxGeometry(t[1] - t[0], ht, larg)), mat('infra'), `Muro de testa do encontro ${nome}`,
        2, nome === 'E1' ? 0.3 : 0.7, 'desce', [(t[0] + t[1]) / 2, G.zApoio + ht / 2, zMeio])
    }

    // ---------- 2. pilares e travessas ----------
    pilares.forEach(([nome, x], ip) => {
      const topo = (G.blocoTopo as Record<string, number>)[nome]
      const h = G.zTravInf - topo
      const gp = gPilar(h)
      ;(G.pilarY as number[]).forEach((u) => {
        peca(gp, mat('infra'), `Pilar Ø 100 de ${nome} (fuste de ${h.toFixed(1).replace('.', ',')} m)`, 2, 0.15 * ip, 'desce',
          [x, topo + h / 2, zDe(u)])
      })
      peca(geo(new THREE.BoxGeometry(G.bTrav, G.hTrav, larg)), mat('infra'), `Travessa de ${nome}: 100 × 160 cm`,
        2, 0.45 + 0.15 * ip, 'desce', [x, G.zTravInf + G.hTrav / 2, zMeio])
    })

    // ---------- 4. aparelhos de apoio e longarinas ----------
    vigas.forEach(([xa, xb], it) => {
      xl.forEach((u, i) => {
        const z = zDe(u)
        const d = dy(u)
        const hc = (G.calcos as number[])[i]
        for (const ponta of [0, 1]) {
          // eixo do aparelho a 25 cm do eixo do apoio
          const xe = ponta === 0 ? eixos[it][1] + G.apoDx : eixos[it + 1][1] - G.apoDx
          peca(gCalco[i], mat('infra'), 'Calço de altura (materializa o caimento de 2%)',
            4, 0.2 * it, 'fixo', [xe, G.zApoio + hc / 2, z], false)
          peca(gNeo, mat('neoprene'), 'Aparelho de apoio de neoprene fretado 30 × 30 cm', 4, 0.2 * it, 'fixo',
            [xe, G.zSof + d - G.neo[2] / 2, z], false)
        }
        const ordem = s > 0 ? i : 6 + i
        peca(gViga, mat('longarina'), `Longarina I pré-moldada L${i + 1}: 23 m, h = 1,95 m (tramo ${it + 1})`,
          4, 0.2 * it + 0.19 * ordem / 12, 'lanca', [xa, G.zSof + d, z])
        pecas[pecas.length - 1].lanca0 = -lViga - 1
      })
    })

    // ---------- 5. transversinas ----------
    const uT0 = xl[0]
    const uT1 = xl[xl.length - 1]
    ;(G.transversinas as number[][]).forEach(([xa, xb], k) => {
      const meio = k % 3 === 1
      peca(geo(new THREE.BoxGeometry(xb - xa, G.hTransv, uT1 - uT0)), mat('transversina'),
        meio ? 'Transversina de meio de vão: 40 × 170 cm' : 'Transversina de apoio: 40 × 170 cm',
        5, 0.6 * k / 12, 'desce', [(xa + xb) / 2, G.zTransvInf + G.hTransv / 2 + dy((uT0 + uT1) / 2), zDe((uT0 + uT1) / 2)])
    })

    // ---------- 6. pré-lajes e capa ----------
    const secLaje = (y0: number, e: number) => [[zDe(0), y0 + dy(0)], [zDe(larg), y0 + dy(larg)],
      [zDe(larg), y0 + dy(larg) + e], [zDe(0), y0 + dy(0) + e]]
    vigas.forEach(([xa, xb], it) => {
      peca(geo(prismaX(secLaje(G.zLajeInf, 0.06), xb - xa)), mat('prelaje'), 'Pré-laje de 6 cm (fôrma da capa de concreto)',
        6, 0.1 * it, 'desce', [xa, 0, 0])
    })
    const trechos = [[vigas[0][0], vigas[1][1]], [vigas[2][0], vigas[3][1]]]
    trechos.forEach(([xa, xb], k) => {
      peca(geo(prismaX(secLaje(G.zLajeInf + 0.06, G.hLaje - 0.06), xb - xa)), mat('laje'),
        `Laje de 25 cm, contínua sobre ${k === 0 ? 'P1' : 'P3'} (trecho de 46 m)`, 6, 0.5 + 0.2 * k, 'desce', [xa, 0, 0])

      // ---------- 8. pavimento e barreiras ----------
      const yp = G.zLaje
      peca(geo(prismaX([[zDe(G.barreira), yp + dy(G.barreira)], [zDe(larg - G.barreira), yp + dy(larg - G.barreira)],
        [zDe(larg - G.barreira), yp + dy(larg - G.barreira) + G.ePav], [zDe(G.barreira), yp + dy(G.barreira) + G.ePav]], xb - xa)),
      mat('pavimento'), 'Capa asfáltica: 3 faixas de 3,75 m e acostamentos', 8, 0.1 + 0.1 * k, 'desce', [xa, 0, 0], false)
      // barreira New Jersey: base de 0,40 m (projeto); o perfil é esquemático
      const nj = [[0, 0], [0.40, 0], [0.40, 0.08], [0.25, 0.33], [0.18, 0.81], [0.03, 0.81], [0, 0.33]]
      for (const lado of [0, 1]) {
        const pts = nj.map(([a, b]) => {
          const u = lado === 0 ? a : larg - a
          return [zDe(u), yp + dy(u) + b]
        })
        peca(geo(prismaX(pts, xb - xa)), mat('barreira'), 'Barreira New Jersey (0,40 m)', 8, 0.5 + 0.1 * k, 'desce', [xa, 0, 0])
      }
    })

    // ---------- sinalização horizontal e pista sobre os aterros de acesso ----------
    // bordo contínuo junto dos acostamentos (externo de 2,50 m e interno de 0,60 m); faixas de 3,75 m separadas por tracejado
    const uBordoExt = G.barreira + 2.5
    const uBordoInt = uBordoExt + 3 * 3.75
    const uFaixas = [uBordoExt + 3.75, uBordoExt + 7.5]
    const xE1 = Math.min(...((G.encontros as any).E1.testa as number[]))
    const xE2 = Math.max(...((G.encontros as any).E2.testa as number[]))
    const yTopo = (u: number) => G.zLaje + dy(u) + G.ePav + 0.006
    const faixa = (u: number, x0: number, x1: number, larg0 = 0.12) => {
      const g = new THREE.BoxGeometry(x1 - x0, 0.012, larg0)
      g.translate((x0 + x1) / 2, 0, 0)
      return g
    }
    const matFaixa = mat('barreira', { color: 0xf4f4f0 })
    const trechosPista: [number, number][] = [[G.xRodoviaE as number, xE1], [xE1, xE2], [xE2, G.xRodoviaD as number]]
    trechosPista.forEach(([xa, xb], k) => {
      const yRampa = (u: number) => (k === 1 ? yTopo(u) : yTopo(u))
      for (const u of [uBordoExt, uBordoInt]) {
        peca(geo(faixa(u, xa, xb)), matFaixa, 'Linha de bordo contínua', 8, 0.8, 'desce', [0, yRampa(u), zDe(u)], false)
      }
      for (const u of uFaixas) {
        for (let x = xa + 1; x + 4 <= xb; x += 12) {
          peca(geo(faixa(u, x, x + 4)), matFaixa, 'Linha tracejada entre faixas', 8, 0.8, 'desce', [0, yRampa(u), zDe(u)], false)
        }
      }
      if (k !== 1) {
        // pista e barreiras continuam sobre o aterro de acesso, no nível da pista da ponte
        peca(geo(prismaX([[zDe(G.barreira), G.zLaje + dy(G.barreira)], [zDe(larg - G.barreira), G.zLaje + dy(larg - G.barreira)],
          [zDe(larg - G.barreira), G.zLaje + dy(larg - G.barreira) + G.ePav], [zDe(G.barreira), G.zLaje + dy(G.barreira) + G.ePav]], xb - xa)),
        mat('pavimento'), 'Capa asfáltica sobre o aterro de acesso', k === 0 ? 3 : 7, 0.8, 'desce', [xa, 0, 0], false)
        const nj = [[0, 0], [0.40, 0], [0.40, 0.08], [0.25, 0.33], [0.18, 0.81], [0.03, 0.81], [0, 0.33]]
        for (const lado of [0, 1]) {
          const pts = nj.map(([a, b]) => {
            const u = lado === 0 ? a : larg - a
            return [zDe(u), G.zLaje + dy(u) + b]
          })
          peca(geo(prismaX(pts, xb - xa)), mat('barreira'), 'Barreira New Jersey sobre o aterro', 8, 0.6, 'desce', [xa, 0, 0])
        }
      }
    })
  }

  // ---------- 3 e 7. aterros de aproximação ----------
  const zA = G.juntaLong / 2 + larg
  const e1 = (G.encontros as any).E1
  const e2 = (G.encontros as any).E2
  const x1t = Math.min(...(e1.testa as number[]))
  const x2t = Math.max(...(e2.testa as number[]))
  const yAt = G.zLaje
  const matAterro = mat('aterro', { transparent: true, opacity: 0.85 })
  const a1 = peca(geo(prismaZ([[G.xRodoviaE, G.zPav], [x1t, yAt], [x1t, terZ(x1t)]], -zA, zA)), matAterro,
    'Aterro de acesso de E1 (plataforma de lançamento)', 3, 0.1, 'sobe')
  a1.renderOrder = 3
  const T = G.terreno as number[][]
  const pe2: number[][] = [[x2t, yAt], [G.xRodoviaD, G.zPav]]
  for (let i = T.length - 1; i >= 0 && T[i][0] > x2t; i--) pe2.push([T[i][0], T[i][1]])
  pe2.push([x2t, terZ(x2t)])
  const a2 = peca(geo(prismaZ(pe2, -zA, zA)), matAterro, 'Aterro de E2 (ao final da obra)', 7, 0.1, 'sobe')
  a2.renderOrder = 3

  // ---------- vista de frente: seção no meio do tramo 2 (x = X_CORTE) ----------
  const corte = new THREE.Group()
  corte.visible = false
  cena.add(corte)
  const matCorte = mat('corte', { transparent: true })
  const fatia = (g: THREE.BufferGeometry, pos: [number, number, number], nome: string) => {
    const m = new THREE.Mesh(geo(g), matCorte)
    m.position.set(...pos)
    m.userData.nome = nome
    m.add(new THREE.LineSegments(geo(new THREE.EdgesGeometry(g, 30)), matAresta))
    corte.add(m)
    alvos.push(m)
  }
  const E = 0.06
  for (const s of [1, -1]) {
    const zDe = (u: number) => s * (G.juntaLong / 2 + larg - u)
    xl.forEach((u, i) => fatia(prismaX(perfilI, E), [X_CORTE, G.zSof + dy(u), zDe(u)], `Longarina L${i + 1} em corte (seção I, h = 1,95 m)`))
    fatia(prismaX([[zDe(0), G.zLajeInf + dy(0)], [zDe(larg), G.zLajeInf + dy(larg)],
      [zDe(larg), G.zLaje + dy(larg)], [zDe(0), G.zLaje + dy(0)]], E), [X_CORTE, 0, 0], 'Laje de 25 cm em corte')
    // barreiras e pavimento em corte (as peças inteiras, cortadas pelo plano, ficariam ocas)
    const njC = [[0, 0], [0.40, 0], [0.40, 0.08], [0.25, 0.33], [0.18, 0.81], [0.03, 0.81], [0, 0.33]]
    for (const lado of [0, 1]) {
      fatia(prismaX(njC.map(([q, r]) => {
        const u = lado === 0 ? q : larg - q
        return [zDe(u), G.zLaje + dy(u) + r]
      }), E), [X_CORTE, 0, 0], 'Barreira New Jersey em corte')
    }
    fatia(prismaX([[zDe(G.barreira), G.zLaje + dy(G.barreira)], [zDe(larg - G.barreira), G.zLaje + dy(larg - G.barreira)],
      [zDe(larg - G.barreira), G.zLaje + dy(larg - G.barreira) + G.ePav], [zDe(G.barreira), G.zLaje + dy(G.barreira) + G.ePav]], E),
    [X_CORTE, 0, 0], 'Capa asfáltica em corte')
    // cotas da vista de frente
    const yc = G.zPav + 2.3
    cotas.push({ a: V(X_CORTE, yc, zDe(0)), b: V(X_CORTE, yc, zDe(larg)), grupo: 'frente', estilo: 'cota' })
    for (const u of [0, larg]) cotas.push({ a: V(X_CORTE, yc - 0.5, zDe(u)), b: V(X_CORTE, yc + 0.5, zDe(u)), grupo: 'frente', estilo: 'cota' })
    rotulos.push({ texto: `${fmt(larg)} m por tabuleiro`, pos: V(X_CORTE, yc, zDe(larg / 2)), grupo: 'frente', dy: -13 })
  }
  // 2,83 m entre duas longarinas vizinhas
  const yl = G.zTravInf - 1.0   // abaixo da travessa, sobre os pilares
  const zA1 = -(G.juntaLong / 2 + larg - xl[2])
  const zA2 = -(G.juntaLong / 2 + larg - xl[3])
  cotas.push({ a: V(X_CORTE, yl, zA1), b: V(X_CORTE, yl, zA2), grupo: 'frente', estilo: 'cota' })
  for (const z of [zA1, zA2]) cotas.push({ a: V(X_CORTE, yl - 0.45, z), b: V(X_CORTE, yl + 0.45, z), grupo: 'frente', estilo: 'cota' })
  rotulos.push({ texto: '6 longarinas', pos: V(X_CORTE, yl, -(G.juntaLong / 2 + larg / 2)), grupo: 'frente', dy: 17 })
  rotulos.push({ texto: `a cada ${fmt(xl[1] - xl[0])} m`, pos: V(X_CORTE, yl, -(G.juntaLong / 2 + larg / 2)), grupo: 'frente', dy: 38 })
  // eixo de simetria da rodovia (traço-ponto)
  cotas.push({ a: V(X_CORTE, 4.2, 0), b: V(X_CORTE, G.zPav + 4.6, 0), grupo: 'frente', estilo: 'eixo' })
  rotulos.push({ texto: 'eixo de simetria', pos: V(X_CORTE, G.zPav + 4.6, 0), grupo: 'frente', dy: -12 })
  // chão sob P2 na vista de frente (o bloco de terreno inteiro taparia a seção)
  const topoP2 = (G.blocoTopo as Record<string, number>).P2
  const chao = new THREE.Mesh(geo(new THREE.BoxGeometry(60 - X_CORTE, topoP2 + 2.6, 2 * ZT)),
    mat('terreno', { transparent: true, opacity: 0.5, depthWrite: false, fog: false }))   // material próprio (chave diferente)
  chao.position.set((60 + X_CORTE) / 2, (topoP2 - 2.6) / 2, 0)
  chao.renderOrder = 1
  chao.visible = false
  cena.add(chao)

  // ---------- vista de lado: 4 × 23,00 m ----------
  const yv = G.zPav + 9.6
  cotas.push({ a: V(eixos[0][1], yv, 0), b: V(eixos[4][1], yv, 0), grupo: 'cotaLado', estilo: 'cota' })
  for (const [, x] of eixos) cotas.push({ a: V(x, yv - 1.1, 0), b: V(x, yv + 1.1, 0), grupo: 'cotaLado', estilo: 'cota' })
  rotulos.push({ texto: `4 × ${fmt(eixos[1][1] - eixos[0][1])} m = ${fmt(eixos[4][1] - eixos[0][1], 0)} m`, pos: V(46, yv, 0), grupo: 'cotaLado', dy: -13 })

  // ---------- desenho do slide 3: vista de lado (grupo s3l) ----------
  {
    const yA = G.zPav + 3.3
    const yB = G.zPav + 7.8
    const yC = G.zPav + 14.6
    for (const [nome, x] of eixos) {
      const junta = nome === 'E1' || nome === 'P2' || nome === 'E2'   // geom_e1.py: JUNTAS e CONTINUAS
      rotulos.push({ texto: `${nome} ${junta ? 'junta' : 'laje contínua'}`, pos: V(x, yA, 0), grupo: 's3l' })
      cotas.push({ a: V(x, yB - 1.0, 0), b: V(x, yB + 1.0, 0), grupo: 's3l', estilo: 'cota' })
    }
    cotas.push({ a: V(eixos[0][1], yB, 0), b: V(eixos[4][1], yB, 0), grupo: 's3l', estilo: 'cota' })
    for (let i = 0; i < 4; i++) {
      rotulos.push({ texto: `${fmt(eixos[i + 1][1] - eixos[i][1])} m`, pos: V((eixos[i][1] + eixos[i + 1][1]) / 2, yB, 0), grupo: 's3l', dy: -13 })
    }
    cotas.push({ a: V(eixos[0][1], yC, 0), b: V(eixos[4][1], yC, 0), grupo: 's3l', estilo: 'cota' })
    for (const x of [eixos[0][1], eixos[4][1]]) cotas.push({ a: V(x, yC - 1.0, 0), b: V(x, yC + 1.0, 0), grupo: 's3l', estilo: 'cota' })
    rotulos.push({ texto: `${fmt(eixos[4][1] - eixos[0][1], 0)} m`, pos: V(46, yC, 0), grupo: 's3l', dy: -13 })
  }

  // ---------- desenho do slide 3: corte transversal de um tabuleiro no meio do vão (grupo s3s) ----------
  {
    const zE = (u: number) => G.juntaLong / 2 + larg - u    // tabuleiro de z positivo; u medido da borda externa
    const X = X_CORTE
    const yT = G.zPav + 1.55
    cotas.push({ a: V(X, yT, zE(0)), b: V(X, yT, zE(larg)), grupo: 's3s', estilo: 'cota' })
    for (const u of [0, larg]) cotas.push({ a: V(X, yT - 0.28, zE(u)), b: V(X, yT + 0.28, zE(u)), grupo: 's3s', estilo: 'cota' })
    rotulos.push({ texto: `${fmt(larg)} m`, pos: V(X, yT, zE(larg / 2)), grupo: 's3s', dy: -13 })
    const yE = G.zSof - 0.42
    cotas.push({ a: V(X, yE, zE(xl[1])), b: V(X, yE, zE(xl[2])), grupo: 's3s', estilo: 'cota' })
    for (const u of [xl[1], xl[2]]) cotas.push({ a: V(X, yE - 0.24, zE(u)), b: V(X, yE + 0.24, zE(u)), grupo: 's3s', estilo: 'cota' })
    rotulos.push({ texto: `${fmt(xl[2] - xl[1])} m`, pos: V(X, yE, zE((xl[1] + xl[2]) / 2)), grupo: 's3s', dy: 15 })
    // altura da longarina, ao lado da viga interna (L6)
    const u6 = xl[5]
    const zH = zE(u6) - G.mesa / 2 - 0.55
    const y6 = G.zSof + dy(u6)
    cotas.push({ a: V(X, y6, zH), b: V(X, y6 + G.hLong, zH), grupo: 's3s', estilo: 'cota' })
    for (const y of [y6, y6 + G.hLong]) cotas.push({ a: V(X, y, zH - 0.24), b: V(X, y, zH + 0.24), grupo: 's3s', estilo: 'cota' })
    rotulos.push({ texto: `${fmt(G.hLong)} m`, pos: V(X, y6 + G.hLong / 2, zH), grupo: 's3s', ancora: 'dir' })
    // laje, na borda externa
    const yLj = G.zLajeInf + G.hLaje / 2 + dy(0)
    cotas.push({ a: V(X, yLj, zE(0) + 0.05), b: V(X, yLj, zE(0) + 0.6), grupo: 's3s', estilo: 'cota' })
    rotulos.push({ texto: `laje ${fmt(G.hLaje * 100, 0)} cm`, pos: V(X, yLj, zE(0) + 0.6), grupo: 's3s', ancora: 'esq' })
    // transversina, vista atrás do corte, entre L4 e L5
    const tv = (G.transversinas as number[][])[0]
    const uT = (xl[3] + xl[4]) / 2
    cotas.push({ a: V(X, G.zSof - 0.72, zE(uT)), b: V(X, G.zTransvInf + 0.55, zE(uT)), grupo: 's3s', estilo: 'cota' })
    rotulos.push({ texto: `transversina ${fmt((tv[1] - tv[0]) * 100, 0)} × ${fmt(G.hTransv * 100, 0)} cm`, pos: V(X, G.zSof - 0.72, zE(uT + 0.3)), grupo: 's3s', dy: 13 })
  }

  // ---------- corte da cena (modo vistas e desenhos) ----------
  const planos = [new THREE.Plane(V(1, 0, 0), 1000), new THREE.Plane(V(-1, 0, 0), 1000), new THREE.Plane(V(0, 0, 1), 1000)]
  const matTerreno = terreno.material as THREE.Material
  const matChao = chao.material as THREE.Material
  function ajustaCorte(c: Corte = {}) {
    planos[0].constant = c.xc === undefined ? 1000 : -c.xc
    planos[1].constant = c.xFar ?? 1000
    planos[2].constant = c.zMin === undefined ? 1000 : -c.zMin
    const f = c.natural ?? 1
    matTerreno.opacity = 0.5 * f
    matAterro.opacity = 0.85 * f
    ;(matAgua[0] as THREE.Material).opacity = 0.78 * f
    ;(matAgua[1] as THREE.Material).opacity = 0.72 * f
    if (f < 0.01) {
      terreno.visible = false
      a1.visible = false
      a2.visible = false
    }
    agua.visible = f >= 0.01
    const ch = c.chao ?? 0
    chao.visible = ch >= 0.01
    matChao.opacity = 0.5 * ch
    const sc = c.secao ?? 0
    corte.visible = sc >= 0.01
    matCorte.opacity = sc
    corte.position.x = (c.xc ?? X_CORTE) - X_CORTE
  }
  const lim = (v: number) => Math.min(1, Math.max(0, v))
  function aplicaGiro(u: number) {
    // o plano de corte recua do meio do tramo 2 até antes de E1 enquanto a câmera gira; o de trás avança até depois de E2.
    // terreno, água e aterros entram por opacidade. Nada muda de uma vez.
    const k = suave(lim(u / 0.62))
    const xc = X_CORTE + (-21 - X_CORTE) * k
    const natural = suave(lim((u - 0.03) / 0.5))
    ajustaCorte(u >= 0.999
      ? {}
      : { xc, xFar: 60 + (120 - 60) * k, natural, chao: 1 - natural, secao: lim((xc - 0.6) / 4) })
  }

  // ---------- treliça lançadeira de 48 m: apoiada no aterro de E1 e nas travessas, avança tramo a tramo ----------
  const trelica = new THREE.Group()
  {
    const matT = new THREE.MeshLambertMaterial({ color: 0xd98c1f })
    const matC = new THREE.MeshLambertMaterial({ color: 0x3d434a })
    const Lt = 48, ht = 2.4, zc = G.juntaLong / 2 + larg / 2
    const yb = G.zPav + 3.2
    const barra = (x0: number, y0: number, x1: number, y1: number, z: number, e = 0.22) => {
      const comp = Math.hypot(x1 - x0, y1 - y0)
      const m = new THREE.Mesh(new THREE.BoxGeometry(comp, e, e), matT)
      m.position.set((x0 + x1) / 2, (y0 + y1) / 2, z)
      m.rotation.z = Math.atan2(y1 - y0, x1 - x0)
      trelica.add(m)
    }
    for (const dz of [-3.2, 3.2]) {
      const z = zc + dz
      barra(0, yb, Lt, yb, z, 0.35)
      barra(0, yb + ht, Lt, yb + ht, z, 0.35)
      for (let x = 0; x < Lt - 1e-6; x += 3) {
        barra(x, yb, x, yb + ht, z)
        barra(x, yb, x + 3, yb + ht, z)
      }
      barra(Lt, yb, Lt, yb + ht, z)
    }
    for (let x = 0; x <= Lt; x += 6) {
      const m = new THREE.Mesh(new THREE.BoxGeometry(0.2, 0.2, 6.4), matT)
      m.position.set(x, yb + ht, zc)
      trelica.add(m)
    }
    // carros 1 e 2 (içam as duas pontas da viga)
    for (const x of [Lt - 12, Lt - 34]) {
      const c = new THREE.Mesh(new THREE.BoxGeometry(1.6, 0.8, 7.0), matC)
      c.position.set(x, yb + ht + 0.5, zc)
      trelica.add(c)
    }
    // pés de apoio (no aterro ou na travessa de trás e na travessa da frente)
    for (const x of [2, Lt - 2]) {
      const p = new THREE.Mesh(new THREE.BoxGeometry(0.6, yb - G.zPav + 3.2, 6.8), matC)
      p.position.set(x, (yb + G.zSof - 0.4) / 2 + 0.4, zc)
      trelica.add(p)
    }
    trelica.visible = false
    trelica.userData.Lt = Lt
    cena.add(trelica)
  }

  return {
    cena,
    pecas,
    alvos,
    trelica,
    centro: new THREE.Vector3(47, 5.6, 0),
    rotulos,
    cotas,
    ajustaAgua,
    planos,
    materiais: [...mats.values()],
    ajustaCorte,
    aplicaGiro,
    descarta() {
      for (const l of lixo) l.dispose()
      for (const f of agua.children as THREE.Mesh[]) f.geometry.dispose()
    },
  }
}

/** Uma longarina isolada (slide de custo): seção real em destaque numa ponta e as duas cotas. */
export function criaViga(): Modelo {
  const cena = new THREE.Scene()
  cena.background = new THREE.Color(0xffffff)
  cena.add(new THREE.HemisphereLight(0xffffff, 0x8a8f98, 1.9))
  const sol = new THREE.DirectionalLight(0xffffff, 1.6)
  sol.position.set(-30, 40, 50)
  cena.add(sol)
  const lixo: { dispose: () => void }[] = []
  const V = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z)
  const hw = { t: G.talao / 2, a: G.alma / 2, m: G.mesa / 2 }
  const [n1, n2, n3, n4] = G.iNiveis as number[]
  const H = G.hLong as number
  const perfilI = [[-hw.t, 0], [hw.t, 0], [hw.t, n1], [hw.a, n2], [hw.a, n3], [hw.m, n4], [hw.m, H],
    [-hw.m, H], [-hw.m, n4], [-hw.a, n3], [-hw.a, n2], [-hw.t, n1]]
  const L = (G.vigas as number[][])[0][1] - (G.vigas as number[][])[0][0]
  const matAresta = new THREE.LineBasicMaterial({ color: COR.aresta, transparent: true, opacity: 0.7 })
  const matViga = new THREE.MeshLambertMaterial({ color: COR.longarina, side: THREE.DoubleSide })
  const matSecao = new THREE.MeshBasicMaterial({ color: 0x3d434c, side: THREE.DoubleSide })
  const matBorda = new THREE.MeshBasicMaterial({ color: 0x16181d, side: THREE.DoubleSide })
  const gViga = prismaX(perfilI, L)
  const viga = new THREE.Mesh(gViga, matViga)
  viga.userData.nome = `Longarina I pré-moldada: ${fmt(L)} m, h = ${fmt(H)} m`
  const gAr = new THREE.EdgesGeometry(gViga, 30)
  viga.add(new THREE.LineSegments(gAr, matAresta))
  cena.add(viga)
  // seção em destaque na ponta x = 0: contorno forte (a face inteira, quase preta) e, por cima, o miolo mais claro
  const gBorda = prismaX(perfilI, 0.02)
  const borda = new THREE.Mesh(gBorda, matBorda)
  borda.position.x = -0.03
  cena.add(borda)
  const B = 0.035
  const dentro = perfilI.map(([z, y]) => [z - Math.sign(z) * B, y === 0 ? B : y === H ? H - B : y])
  const gSecao = prismaX(dentro, 0.02)
  const secao = new THREE.Mesh(gSecao, matSecao)
  secao.position.x = -0.05
  secao.userData.nome = 'Seção I: mesa 1,00 m, alma 0,20 m, talão 0,60 m'
  cena.add(secao)
  lixo.push(matAresta, matViga, matSecao, matBorda, gViga, gAr, gBorda, gSecao)

  const cotas: Cota[] = []
  const rotulos: Rotulo[] = []
  const zc = hw.m + 0.9
  const yc = -0.55
  cotas.push({ a: V(0, yc, zc), b: V(L, yc, zc), grupo: 'sempre', estilo: 'cota' })
  for (const x of [0, L]) cotas.push({ a: V(x, yc - 0.3, zc), b: V(x, yc + 0.3, zc), grupo: 'sempre', estilo: 'cota' })
  rotulos.push({ texto: `${fmt(L)} m`, pos: V(L * 0.42, yc, zc + 2.1), grupo: 'sempre', dy: 6 })
  const zh = -hw.m - 0.7
  cotas.push({ a: V(-0.05, 0, zh), b: V(-0.05, H, zh), grupo: 'sempre', estilo: 'cota' })
  for (const y of [0, H]) cotas.push({ a: V(-0.05, y, zh - 0.25), b: V(-0.05, y, zh + 0.25), grupo: 'sempre', estilo: 'cota' })
  rotulos.push({ texto: `${fmt(H)} m`, pos: V(-0.05, H, zh), grupo: 'sempre', dy: -15 })

  return {
    cena,
    pecas: [],
    alvos: [viga, secao],
    centro: new THREE.Vector3(5.3, H / 2 + 0.1, 0),
    rotulos,
    cotas,
    ajustaAgua() {},
    planos: [],
    materiais: [],
    ajustaCorte() {},
    aplicaGiro() {},
    descarta() {
      for (const l of lixo) l.dispose()
    },
  }
}

/** Instante (s) em que a etapa e termina. */
export function fimDaEtapa(e: number): number {
  let t = 0
  for (let i = 0; i <= Math.min(e, DURACAO.length - 1); i++) t += DURACAO[i]
  return t
}

export function etapaEm(t: number): number {
  let ac = 0
  for (let i = 0; i < DURACAO.length; i++) {
    ac += DURACAO[i]
    if (t < ac) return i
  }
  return DURACAO.length // obra pronta
}

const suave = (p: number) => 1 - (1 - p) ** 3

/** Coloca cada peça onde ela está no instante t da montagem (t = Infinity: obra pronta). */
export function aplicaTempo(m: Modelo, t: number) {
  const ini: number[] = []
  let ac = 0
  for (const d of DURACAO) {
    ini.push(ac)
    ac += d
  }
  // treliça lançadeira: visível na etapa 4; a frente apoia na travessa do fim do tramo que está sendo lançado
  if (m.trelica) {
    const i4 = ini[4]
    const passo = 0.2 * DURACAO[4] * 0.75
    const vis = t >= i4 && t < i4 + DURACAO[4]
    m.trelica.visible = vis
    if (vis) {
      const it = Math.min(3, Math.max(0, Math.floor((t - i4) / passo)))
      m.trelica.position.x = 23 * (it + 1) - (m.trelica.userData.Lt as number) + 0.5
    }
  }
  for (const p of m.pecas) {
    const d = DURACAO[p.etapa]
    const t0 = ini[p.etapa] + p.atraso * d * 0.75
    const dur = p.modo === 'lanca' ? 1.5 : 0.55
    const k = Math.min(1, Math.max(0, (t - t0) / dur))
    if (p.etapa > 0 && t < t0) {
      p.obj.visible = false
      continue
    }
    p.obj.visible = true
    p.obj.position.copy(p.alvo)
    p.obj.scale.y = 1
    if (k >= 1 || p.modo === 'fixo') continue
    const r = 1 - suave(k)
    if (p.cresce) {
      // concreto enchendo a fôrma: a peça sobe a partir do fundo
      const s = Math.max(0.002, 1 - r)
      p.obj.scale.y = s
      p.obj.position.y = p.alvo.y + (1 - s) * (p.minY ?? 0)
      continue
    }
    if (p.modo === 'desce') p.obj.position.y += 3.0 * r
    else if (p.modo === 'sobe') p.obj.position.y -= 2.0 * r
    else if (p.modo === 'lanca') {
      // a viga vem de E1 suspensa (treliça lançadeira) e depois desce sobre os aparelhos
      const avanco = Math.min(1, k / 0.75)
      const desce = Math.max(0, (k - 0.75) / 0.25)
      p.obj.position.x = (p.lanca0 ?? 0) + (p.alvo.x - (p.lanca0 ?? 0)) * suave(avanco)
      p.obj.position.y = p.alvo.y + 2.6 * (1 - suave(desce))
    }
  }
}
