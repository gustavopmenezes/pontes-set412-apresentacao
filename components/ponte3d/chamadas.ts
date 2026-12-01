// Chamadas (rótulo + linha de chamada em cotovelo + ponto na peça) e roteiros dos modos `destaque` e `explodida`.
//
// Uma chamada tem uma janela de tempo [t0, t1]: a linha se desenha da peça para fora (240 ms), o rótulo entra com
// fade e leve deslocamento (160 ms seguintes); a partir de t1 tudo sai em 350 ms. As peças em `malhas` ganham
// realce (cor de destaque por cima, em raio X) na janela [r0, r1].
//
// A disposição evita sobreposição: cada rótulo tenta a posição pedida e, se bater em outro já posto, desce ou sobe
// em passos da altura de um rótulo, sempre dentro do contêiner. As posições são em px lógicos do contêiner.
import * as THREE from 'three'
import G from './geometria.json'
import type { Modelo } from './modelo'

export interface Chamada {
  id: string
  texto: string
  malhas: THREE.Object3D[]
  /** Ponto 3D da chamada (calculado a cada quadro, porque as peças se movem). */
  ancora: () => THREE.Vector3
  lado: 1 | -1
  t0: number
  t1: number
  r0?: number
  r1?: number
}

export interface ChamadaTela {
  id: string
  texto: string
  ax: number
  ay: number
  x: number          // canto esquerdo do rótulo
  y: number          // centro vertical do rótulo
  w: number
  h: number
  lado: 1 | -1
  ex: number         // cotovelo (x); o cotovelo fica na altura do rótulo
  linha: number      // 0 a 1: quanto da linha já está desenhado
  rotulo: number     // 0 a 1: opacidade do rótulo
  alfa: number       // 0 a 1: saída
}

export const ALTURA = 28           // px lógicos: 18 px de letra + respiro
const FOLGA = 5
const DUR_LINHA = 0.24
const DUR_ROTULO = 0.16
const DUR_SAIDA = 0.35

const lim = (v: number) => Math.min(1, Math.max(0, v))
const fmt = (v: number, casas = 2) => v.toFixed(casas).replace('.', ',')

/** Estado de animação de uma chamada no instante t (s). */
export function estado(c: Chamada, t: number) {
  const d = t - c.t0
  return {
    linha: lim(d / DUR_LINHA),
    rotulo: lim((d - DUR_LINHA) / DUR_ROTULO),
    alfa: 1 - lim((t - c.t1) / DUR_SAIDA),
    visivel: d >= 0 && t < c.t1 + DUR_SAIDA,
  }
}

/** Intensidade do realce (0 a 1) das peças da chamada no instante t. */
export function realce(c: Chamada, t: number): number {
  if (c.r0 === undefined || c.r1 === undefined) return 0
  return lim((t - c.r0) / 0.3) * (1 - lim((t - c.r1) / 0.4))
}

/**
 * Dispõe as chamadas visíveis em tela.
 * modo 'perto': o rótulo fica acima e para fora da peça; modo 'colunas': encostado na lateral do modelo (caixa `bbox`).
 */
export function dispoe(
  itens: { c: Chamada, ax: number, ay: number, linha: number, rotulo: number, alfa: number }[],
  W: number, H: number, medir: (texto: string) => number,
  modo: 'perto' | 'colunas', bbox?: { x0: number, x1: number },
): ChamadaTela[] {
  const postos: ChamadaTela[] = []
  const bate = (a: ChamadaTela) => postos.some(b => a.x < b.x + b.w + FOLGA && b.x < a.x + a.w + FOLGA
    && Math.abs(a.y - b.y) < (a.h + b.h) / 2 + FOLGA - 0.5)
  for (const it of itens) {
    const w = medir(it.c.texto) + 18
    const h = ALTURA
    const lado = it.c.lado
    let borda: number
    let ty: number
    if (modo === 'colunas' && bbox) {
      borda = lado > 0 ? bbox.x1 + 18 : bbox.x0 - 18
      ty = it.ay
    }
    else {
      borda = it.ax + lado * 44
      ty = it.ay - 48
    }
    let x = lado > 0 ? borda : borda - w
    x = Math.min(W - w - 3, Math.max(3, x))
    const cy = (y: number) => Math.min(H - h / 2 - 3, Math.max(h / 2 + 3, y))
    let melhor: ChamadaTela | undefined
    for (let k = 0; k < 15; k++) {
      const passo = Math.ceil(k / 2) * (k % 2 ? 1 : -1) * (h + FOLGA)
      const cand: ChamadaTela = {
        id: it.c.id, texto: it.c.texto, ax: it.ax, ay: it.ay, x, y: cy(ty + passo), w, h, lado,
        ex: 0, linha: it.linha, rotulo: it.rotulo, alfa: it.alfa,
      }
      if (!bate(cand)) {
        melhor = cand
        break
      }
      melhor ??= cand
    }
    const m = melhor!
    // a linha sai do lado do rótulo que olha para a peça
    const lr = m.ax < m.x + m.w / 2 ? 1 : -1      // 1: rótulo à direita da peça
    m.lado = lr as 1 | -1
    const ponta = lr > 0 ? m.x : m.x + m.w
    m.ex = ponta - lr * 16
    postos.push(m)
  }
  return postos
}

/** Comprimento do traço da chamada (ponto, cotovelo, rótulo). */
export function comprimento(c: ChamadaTela): number {
  const ponta = c.lado > 0 ? c.x : c.x + c.w
  return Math.hypot(c.ex - c.ax, c.y - c.ay) + Math.abs(ponta - c.ex)
}

// ======================================================================================================
// Seleção de peças do modelo
// ======================================================================================================

const caixaDe = (malhas: THREE.Object3D[]) => {
  const b = new THREE.Box3()
  for (const m of malhas) {
    m.updateWorldMatrix(true, false)
    const g = (m as THREE.Mesh).geometry
    if (!g) continue
    if (!g.boundingBox) g.computeBoundingBox()
    b.union(g.boundingBox!.clone().applyMatrix4(m.matrixWorld))
  }
  return b
}

function pecasQue(modelo: Modelo, teste: (nome: string, c: THREE.Vector3) => boolean): THREE.Mesh[] {
  const out: THREE.Mesh[] = []
  for (const p of modelo.pecas) {
    const m = p.obj as THREE.Mesh
    const nome = String(m.userData.nome ?? '')
    const g = m.geometry
    if (!g.boundingBox) g.computeBoundingBox()
    const c = g.boundingBox!.getCenter(new THREE.Vector3()).add(p.alvo)
    if (teste(nome, c)) out.push(m)
  }
  return out
}

/** Ponto da chamada: centro da peça na face voltada para a câmera (z máximo); peças longas, no meio do tramo 2. */
function ancoraFrente(malhas: THREE.Object3D[], xLongo = 34.5, dx = 0) {
  return () => {
    const b = caixaDe(malhas)
    const c = b.getCenter(new THREE.Vector3())
    if (b.max.x - b.min.x > 25) c.x = xLongo
    c.x += dx
    c.z = b.max.z
    return c
  }
}

// ======================================================================================================
// Modo destaque: obra pronta, uma peça por vez
// ======================================================================================================

interface Passo { id: string, texto: string, malhas: THREE.Mesh[], ancora: () => THREE.Vector3, lado?: 1 | -1 }

export function passosDestaque(modelo: Modelo): Passo[] {
  const eixoP2 = (G.eixos as [string, number][])[2][1]
  const tramo2 = (c: THREE.Vector3) => c.x > 23 && c.x < 46
  const frente = (c: THREE.Vector3) => c.z > 0
  const xl = G.xlLocal as number[]
  const zDe = (u: number) => G.juntaLong / 2 + G.larg - u      // tabuleiro de z positivo, u da borda externa
  const perto = (a: number, b: number, tol = 0.2) => Math.abs(a - b) < tol
  const tv = (G.transversinas as number[][])[0]
  const [bx, bz, bh] = G.bloco as number[]
  const pilarExt = zDe((G.pilarY as number[])[0])
  const so = (m: THREE.Mesh[]) => m.length ? m : []

  const l1 = pecasQue(modelo, (n, c) => n.startsWith('Longarina I pré-moldada L1:') && tramo2(c) && frente(c))
  const lInt = pecasQue(modelo, (n, c) => /^Longarina I pré-moldada L[2-6]:/.test(n) && tramo2(c) && frente(c))
  const tApoio = pecasQue(modelo, (n, c) => n.startsWith('Transversina de apoio') && perto(c.x, eixoP2 - 0.22, 0.1) && frente(c))
  const tMeio = pecasQue(modelo, (n, c) => n.startsWith('Transversina de meio') && tramo2(c) && frente(c))
  const laje = pecasQue(modelo, (n, c) => (n.startsWith('Pré-laje') && tramo2(c) || n.startsWith('Laje de 25 cm') && c.x < 46) && frente(c))
  const barreira = pecasQue(modelo, (n, c) => n.startsWith('Barreira') && c.x < 46 && c.z > zDe(0.5))
  const aparelho = pecasQue(modelo, (n, c) => n.startsWith('Aparelho de apoio') && perto(c.x, eixoP2 - G.apoDx, 0.05) && perto(c.z, zDe(xl[0]), 0.3))
  const travessa = pecasQue(modelo, (n, c) => n.startsWith('Travessa de P2') && frente(c))
  const pilar = pecasQue(modelo, (n, c) => n.startsWith('Pilar Ø 100 de P2') && perto(c.z, pilarExt, 0.3))
  const bloco = pecasQue(modelo, (n, c) => n.startsWith('Bloco de P2') && perto(c.z, pilarExt, 0.3))
  const estacas = pecasQue(modelo, (n, c) => n.startsWith('Estaca hélice contínua Ø 80 (P2)') && perto(c.z, pilarExt, 1.5))
  const encontro = pecasQue(modelo, (n, c) => /encontro E2/.test(n) && !n.startsWith('Estaca') && frente(c))

  return [
    { id: 'l1', texto: 'L1, longarina externa', malhas: so(l1), ancora: ancoraFrente(l1, 30) },
    { id: 'lint', texto: 'L2 a L6, longarinas internas', malhas: so(lInt), ancora: ancoraFrente(lInt.filter(m => /L2:/.test(m.userData.nome)), 38) },
    { id: 'tapoio', texto: `transversina de apoio ${fmt((tv[1] - tv[0]) * 100, 0)} × ${fmt(G.hTransv * 100, 0)} cm`, malhas: so(tApoio), ancora: ancoraFrente(tApoio) },
    { id: 'tmeio', texto: 'transversina de meio de vão', malhas: so(tMeio), ancora: ancoraFrente(tMeio) },
    { id: 'laje', texto: 'laje: pré-laje 6 cm + capa de concreto 19 cm', malhas: so(laje), ancora: ancoraFrente(laje, 28) },
    { id: 'barreira', texto: 'barreira New Jersey', malhas: so(barreira), ancora: ancoraFrente(barreira, 40) },
    { id: 'aparelho', texto: `aparelho de neoprene ${fmt(G.neo[0] * 100, 0)} × ${fmt(G.neo[1] * 100, 0)} cm`, malhas: so(aparelho), ancora: ancoraFrente(aparelho) },
    { id: 'travessa', texto: `travessa ${fmt(G.hTrav * 100, 0)} × ${fmt(G.bTrav * 100, 0)} cm`, malhas: so(travessa), ancora: ancoraFrente(travessa) },
    { id: 'pilar', texto: `pilar Ø ${fmt(G.dPilar * 100, 0)} cm`, malhas: so(pilar), ancora: ancoraFrente(pilar) },
    { id: 'bloco', texto: `bloco ${fmt(bx)} × ${fmt(bz)} × ${fmt(bh)} m`, malhas: so(bloco), ancora: ancoraFrente(bloco) },
    { id: 'estacas', texto: `estacas Ø ${fmt(G.dEst * 100, 0)} cm`, malhas: so(estacas), ancora: ancoraFrente(estacas) },
    { id: 'encontro', texto: 'encontro E2: cortina e bloco', malhas: so(encontro), ancora: ancoraFrente(encontro) },
  ]
}

/** Chamadas da imagem estática do modo destaque. */
export function chamadasDestaqueEstatico(passos: Passo[]): Chamada[] {
  const ids = ['l1', 'laje', 'barreira', 'pilar', 'estacas']
  return passos.filter(p => ids.includes(p.id)).map(p => ({ ...p, lado: 1 as const, t0: -10, t1: 1e9 }))
}

// ======================================================================================================
// Modo explodida: tramo 2 com os apoios P1 e P2, um tabuleiro
// ======================================================================================================

export const EXPLODIDA = { inicio: 4.5, intervalo: 0.95, mov: 0.9, remonta: 21.5, durRemonta: 2.5, ciclo: 28 }

interface Camada { id: string, texto: string, regra: RegExp, dy: number, lado: 1 | -1 }

/** Camadas, de cima para baixo, com o deslocamento vertical (m) na posição explodida. */
const CAMADAS: Camada[] = [
  { id: 'pav', texto: 'capa asfáltica e barreiras', regra: /^(Capa asfáltica|Barreira|Linha)/, dy: 5.6, lado: 1 },
  { id: 'capa', texto: 'capa de concreto 19 cm', regra: /^Laje de 25 cm/, dy: 4.4, lado: -1 },
  { id: 'prelaje', texto: 'pré-lajes 6 cm', regra: /^Pré-laje/, dy: 3.2, lado: 1 },
  { id: 'transv', texto: 'transversinas 40 × 170 cm', regra: /^Transversina/, dy: 2.2, lado: -1 },
  { id: 'long', texto: '6 longarinas I', regra: /^Longarina I/, dy: 0, lado: 1 },
  { id: 'apar', texto: 'aparelhos de neoprene', regra: /^(Aparelho|Calço)/, dy: -1.0, lado: -1 },
  { id: 'trav', texto: 'travessas 100 × 160 cm', regra: /^Travessa/, dy: -2.2, lado: 1 },
  { id: 'pilar', texto: 'pilares Ø 100 cm', regra: /^Pilar/, dy: -4.0, lado: -1 },
  { id: 'bloco', texto: 'blocos', regra: /^Bloco de P/, dy: -6.0, lado: 1 },
  { id: 'estaca', texto: 'estacas Ø 80 cm', regra: /^Estaca hélice/, dy: -8.0, lado: -1 },
]

export const X_EXPLODIDA: [number, number] = [22.15, 46.85]
/** Da camada dos aparelhos para baixo, tudo sai de uma vez. */
export const I_BAIXO = 5

export interface Explodida {
  camadas: { c: Camada, malhas: THREE.Mesh[], base: number[] }[]
  selecionadas: Set<THREE.Object3D>
  longarinas: THREE.Mesh[]
}

export function preparaExplodida(modelo: Modelo): Explodida {
  const dentro = (c: THREE.Vector3) => c.x > 22.99 && c.x < 46.01 && c.z > 0
  const camadas = CAMADAS.map(c => ({ c, malhas: pecasQue(modelo, (n, ctr) => c.regra.test(n) && dentro(ctr)), base: [] as number[] }))
  const selecionadas = new Set<THREE.Object3D>()
  for (const cm of camadas) for (const m of cm.malhas) selecionadas.add(m)
  const longarinas = camadas.find(c => c.c.id === 'long')!.malhas
    .sort((a, b) => Number(/L(\d)/.exec(a.userData.nome)?.[1]) - Number(/L(\d)/.exec(b.userData.nome)?.[1]))
  return { camadas, selecionadas, longarinas }
}

const suave = (p: number) => p * p * (3 - 2 * p)

/** Fração (0 a 1) da explosão da camada i no instante t do ciclo. */
export function explosao(i: number, t: number): number {
  const { inicio, intervalo, mov, remonta, durRemonta, ciclo } = EXPLODIDA
  const tt = ((t % ciclo) + ciclo) % ciclo
  const sai = suave(lim((tt - (inicio + Math.min(i, I_BAIXO) * intervalo)) / mov))
  const volta = suave(lim((tt - remonta) / durRemonta))
  return sai * (1 - volta)
}

/** Aplica o deslocamento das camadas (as posições base já vêm de aplicaTempo) e esconde o resto do modelo. */
export function aplicaExplodida(modelo: Modelo, e: Explodida, t: number) {
  for (const p of modelo.pecas) if (!e.selecionadas.has(p.obj)) p.obj.visible = false
  e.camadas.forEach((cm, i) => {
    const f = explosao(i, t)
    for (const m of cm.malhas) m.position.y += cm.c.dy * f
  })
}

/** Chamadas do modo explodida no instante t: uma por camada, e L1 a L6 nas longarinas. */
export function chamadasExplodida(e: Explodida, t: number, longarinasUmaSo = false): Chamada[] {
  const { inicio, intervalo, remonta, ciclo } = EXPLODIDA
  const base = t - (((t % ciclo) + ciclo) % ciclo)
  const out: Chamada[] = []
  const clampX = (v: THREE.Vector3) => {
    v.x = Math.min(X_EXPLODIDA[1] - 0.9, Math.max(X_EXPLODIDA[0] + 0.9, v.x))
    return v
  }
  e.camadas.forEach((cm, i) => {
    const t0 = base + inicio + Math.min(i, I_BAIXO) * intervalo + Math.max(0, i - I_BAIXO) * 0.25
    const t1 = base + remonta - 0.2
    const r0 = t0
    const r1 = t0 + 0.9
    if (cm.c.id === 'long' && !longarinasUmaSo) {
      // L1 a L6: uma chamada curta para cada viga, em sequência, todas do mesmo lado (linhas quase paralelas)
      e.longarinas.forEach((m, j) => {
        const nome = /L(\d)/.exec(m.userData.nome)?.[1] ?? String(j + 1)
        const ini = t0 + j * 0.3
        out.push({
          id: `L${nome}`, texto: j === 0 ? `L${nome}, externa` : `L${nome}`, malhas: [m], lado: 1,
          t0: ini, t1: Math.min(t1, ini + 2.6), r0: ini, r1: ini + 0.7,
          ancora: () => {
            const b = caixaDe([m])
            const c = b.getCenter(new THREE.Vector3())
            c.x = b.max.x - 1.2
            c.y = b.max.y
            c.z = b.max.z
            return clampX(c)
          },
        })
      })
    }
    out.push({
      id: cm.c.id, texto: cm.c.id === 'long' ? '6 longarinas I, L1 a L6' : cm.c.texto, malhas: cm.malhas,
      lado: cm.c.id === 'long' ? -1 : cm.c.lado,
      t0: cm.c.id === 'long' && !longarinasUmaSo ? t0 + 1.9 : t0, t1, r0: cm.c.id === 'long' && !longarinasUmaSo ? undefined : r0, r1,
      ancora: () => {
        const b = caixaDe(cm.malhas)
        const c = b.getCenter(new THREE.Vector3())
        const x0 = Math.max(b.min.x, X_EXPLODIDA[0])
        const x1 = Math.min(b.max.x, X_EXPLODIDA[1])
        c.x = cm.c.lado > 0 ? x1 - 1.5 : x0 + 1.5
        c.z = b.max.z
        return clampX(c)
      },
    })
  })
  return out
}

/** Caixa (mundo) de todas as camadas na posição atual, para enquadrar e para as colunas de rótulos. */
export function caixaExplodida(e: Explodida): THREE.Box3 {
  const b = caixaDe(e.camadas.flatMap(c => c.malhas))
  b.min.x = Math.max(b.min.x, X_EXPLODIDA[0])
  b.max.x = Math.min(b.max.x, X_EXPLODIDA[1])
  return b
}
