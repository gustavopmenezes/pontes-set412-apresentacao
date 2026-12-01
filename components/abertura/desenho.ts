// Geometria do desenho 2D da abertura (seção E0 + Perfil 4), em px lógicos de um palco de 920 × 400.
// Tudo sai de components/ponte3d/geometria.json (geom_e1.py e cad_entrega1_terreno.py da Entrega 1).
import geo from '../ponte3d/geometria.json'

export const W = 920
export const H = 400

// ---------------------------------------------------------------- perfil (à direita)
// horizontal: 4,5 px por metro, da estaca −14 à 110; vertical: 14 px por metro (escala vertical exagerada, como em perfil)
const X0 = 335
const SX = 4.5
const ST0 = -14
const ST1 = 110
const SY = 14
const Y0 = 300 // cota 0
export const BASE = 305 // fundo da hachura

export const X = (st: number) => X0 + (st - ST0) * SX
export const Y = (z: number) => Y0 - SY * z

const ter = geo.terreno as [number, number][]
const stIni = ter[0][0]
const stFim = ter[ter.length - 1][0]
const zIni = ter[0][1]
const zFim = ter[ter.length - 1][1]

/** Cota do terreno, com o prolongamento das pontas pelas inclinações da Entrega 1 (0,31 e 0,50 m/m). */
export function zTerreno(st: number): number {
  // a rodovia encontra o terreno prolongado no greide (estacas ≈ −12 e +106): o terreno sobe para fora
  if (st <= stIni) return zIni + Math.abs(geo.slopeE) * (stIni - st)
  if (st >= stFim) return zFim + Math.abs(geo.slopeD) * (st - stFim)
  for (let i = 1; i < ter.length; i++) {
    const [a, za] = ter[i - 1]
    const [b, zb] = ter[i]
    if (st <= b) return za + (zb - za) * (st - a) / (b - a)
  }
  return zFim
}

const pt = (st: number) => `${X(st).toFixed(1)},${Y(zTerreno(st)).toFixed(1)}`

/** Linha do terreno levantado (100 m), para o traçado animado. */
export const linhaTerreno = 'M ' + ter.map(([s, z]) => `${X(s).toFixed(1)},${Y(z).toFixed(1)}`).join(' L ')

/** Área do terreno levantado, até o fundo. */
export const areaTerreno = `M ${X(stIni).toFixed(1)},${BASE} L ` + ter.map(([s, z]) => `${X(s).toFixed(1)},${Y(z).toFixed(1)}`).join(' L ')
  + ` L ${X(stFim).toFixed(1)},${BASE} Z`

/** Prolongamento das pontas (fora dos 100 m levantados). */
export const linhaProlE = `M ${pt(ST0)} L ${pt(stIni)}`
export const linhaProlD = `M ${pt(stFim)} L ${pt(ST1)}`
export const areaProlE = `M ${X(ST0)},${BASE} L ${pt(ST0)} L ${pt(stIni)} L ${X(stIni).toFixed(1)},${BASE} Z`
export const areaProlD = `M ${X(stFim).toFixed(1)},${BASE} L ${pt(stFim)} L ${pt(ST1)} L ${X(ST1)},${BASE} Z`

/** Região acima do terreno (com o prolongamento), para recortar a água e as linhas dos níveis. */
const amostras: number[] = []
for (let s = ST0; s <= ST1 + 1e-9; s += 0.5) amostras.push(s)
for (const [s] of ter) amostras.push(s)
amostras.sort((a, b) => a - b)
export const acimaTerreno = `M ${X(ST0)},0 L ` + amostras.map(pt).join(' L ') + ` L ${X(ST1)},0 Z`

export const CMN = geo.cmn as number // 4,65
export const CMC = geo.cmc as number // 8,87
export const SOBE = Y(CMN) - Y(CMC) // deslocamento da água da normal à cheia, em px
export const xIniPerfil = X(ST0)
export const xFimPerfil = X(ST1)

// ---------------------------------------------------------------- estrutura no perfil
export const eixos = geo.eixos as [string, number][]
export const zPav = geo.zPav as number // 14,10
export const zLajeInf = geo.zLajeInf as number
export const zSof = geo.zSof as number
export const zApoio = geo.zApoio as number
export const zTravInf = geo.zTravInf as number
export const blocoTopo = geo.blocoTopo as Record<string, number>
export const hBloco = (geo.bloco as number[])[2]
export const encontros = geo.encontros as Record<string, { bloco_topo: number }>
export const hBarreira = 0.85 // altura esquemática da New Jersey (o projeto fixa só a base de 0,40 m)

/** Aterros de acesso (E1 item 4.6): do tardoz da cortina até onde o greide encontra o terreno prolongado
 *  (estacas ≈ −12 e ≈ +106), no nível da pista; contidos pela cortina e pelas alas, sem talude inventado. */
const xRodE = geo.xRodoviaE as number
const xRodD = geo.xRodoviaD as number
const tardozE1 = (geo.encontros as any).E1.cortina[0] as number // −0,32
const tardozE2 = (geo.encontros as any).E2.cortina[0] as number // 92,32
function aterro(a: number, b: number): string {
  const sts: number[] = []
  for (let s = a; s <= b + 1e-9; s += 0.5) sts.push(s)
  if (sts[sts.length - 1] < b) sts.push(b)
  const yp = (Y0 - SY * (geo.zPav as number)).toFixed(1)
  return `M ${X(a).toFixed(1)},${yp} L ${X(b).toFixed(1)},${yp} L ` + [...sts].reverse().map(pt).join(' L ') + ' Z'
}
export const aterroE = aterro(xRodE, tardozE1)
export const aterroD = aterro(tardozE2, xRodD)
export const pistaE = [X(xRodE), X(tardozE1)]
export const pistaD = [X(tardozE2), X(xRodD)]

// ---------------------------------------------------------------- seção E0 (à esquerda)
// coordenadas locais em metros: x a partir da borda externa do tabuleiro 1, y para baixo a partir do pavimento
export const larg = geo.larg as number // 15,15
export const junta = geo.juntaLong as number // 0,10
export const barreira = geo.barreira as number // 0,40
export const total = 2 * larg + junta // 30,40
export const xLong = geo.xlLocal as number[] // eixos das 6 longarinas no tabuleiro 1
export const hLaje = geo.hLaje as number // 0,25

/** Perfil da longarina I (SEGMENTOS do dimensionamento da Entrega 4), meia largura por profundidade. */
const MEIA: [number, number][] = [
  [0, 0.5], [0.16, 0.5], [0.37, 0.1], [1.40, 0.1], [1.70, 0.3], [1.95, 0.3],
]
export function viga(xc: number): string {
  const desce = MEIA.map(([d, m]) => `${(xc + m).toFixed(3)},${(hLaje + d).toFixed(3)}`)
  const sobe = [...MEIA].reverse().map(([d, m]) => `${(xc - m).toFixed(3)},${(hLaje + d).toFixed(3)}`)
  return [...desce, ...sobe].join(' ')
}

/** New Jersey esquemática; `xe` é a face externa, `s` = +1 se o tráfego está à direita da face. */
export function nj(xe: number, s: number): string {
  const p: [number, number][] = [[0, 0], [0, -hBarreira], [0.15, -hBarreira], [0.2, -0.33], [0.4, -0.08], [0.4, 0]]
  return p.map(([dx, y]) => `${(xe + s * dx).toFixed(3)},${y.toFixed(3)}`).join(' ')
}

// posições do grupo da seção em cada fase
export const SEC_A = { tx: 233, ty: 200, s: 30 } // sozinha no centro
export const SEC_B = { tx: 28.2, ty: Y(zPav), s: 9 } // à esquerda, no greide do perfil
export const eixoX = SEC_B.tx + (larg + junta / 2) * SEC_B.s
