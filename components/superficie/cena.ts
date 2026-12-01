// Cena da superfície de custo do estudo paramétrico (three.js local, sem rede).
// Dados: ./dados.json, gerado por figuras-slide/superficie_dados.py a partir de estudo-parametrico/resultados.csv
// (estudo principal, seção da entrega, 6 longarinas; custo da ponte por m² com montagem e infraestrutura por hipótese).
//
// Eixos da cena: x = vão (índice das divisões de 92 m, da esquerda para a direita), z = altura da longarina (índice,
// de frente para o fundo), y = custo por m². A superfície passa pelos nós que têm custo (casos que passam nas
// verificações). Nós viáveis em azul-acinzentado pelo custo; nós que passam mas furam o gabarito de 3,00 m em cinza
// quente. Casos que não passam ficam sem superfície, com a casa da base hachurada.
import * as THREE from 'three'
import dados from './dados.json'

export interface Celula {
  i: number, j: number, vao: number, n_vaos: number, h: number, custo: number | null,
  passa: boolean, gabarito_ok: boolean, viavel: boolean, adotado: boolean
}
export const D = dados as unknown as {
  vaos: number[], alturas: number[], celulas: Celula[], adotado: Celula, menor_viavel: Celula,
  faixa_com_custo: [number, number], faixa_viavel: [number, number]
}

export const C0 = 1600
export const C1 = 2600
const HY = 3.2
const DX = 1.2
const DZ = 0.5
export const NI = D.vaos.length
export const NJ = D.alturas.length
// i = 0 (menor vão) no maior x: com a câmera olhando de -z para +z, o maior x fica à esquerda da tela
export const px = (i: number) => (NI - 1 - i) * DX
export const pz = (j: number) => j * DZ
export const py = (c: number) => (c - C0) / (C1 - C0) * HY
export const X0 = -DX / 2
export const X1 = (NI - 1) * DX + DX / 2
export const Z0 = -DZ / 2
export const Z1 = pz(NJ - 1) + DZ / 2
export const CENTRO = new THREE.Vector3((X0 + X1) / 2, HY * 0.42, (Z0 + Z1) / 2)
export const RAIO = Math.hypot(X1 - X0, HY, Z1 - Z0) / 2

const br = (v: number, casas = 0) => v.toLocaleString('pt-BR', { minimumFractionDigits: casas, maximumFractionDigits: casas })
export const fmt = br

const COR_BAIXO = new THREE.Color('#4a6680')
const COR_ALTO = new THREE.Color('#dbe3ea')
const COR_GABARITO = new THREE.Color('#cbc3b2')

export interface Rotulo { pos: THREE.Vector3, texto: string, classe: string }

export interface Cena {
  cena: THREE.Scene
  adotado: THREE.Vector3
  rotulos: Rotulo[]
  descarta: () => void
}

function texturaBase(): THREE.CanvasTexture {
  const T = 96
  const cv = document.createElement('canvas')
  cv.width = NI * T
  cv.height = NJ * T
  const g = cv.getContext('2d')!
  for (const c of D.celulas) {
    const x = (NI - 1 - c.i) * T     // coluna da esquerda do canvas = menor x
    const y = c.j * T          // linha de cima do canvas = j = 0 (frente)
    g.fillStyle = c.passa ? '#f6f6f3' : '#ffffff'
    g.fillRect(x, y, T, T)
    if (!c.passa) {
      g.save()
      g.beginPath()
      g.rect(x, y, T, T)
      g.clip()
      g.strokeStyle = '#8e949b'
      g.lineWidth = 3
      for (let k = -T; k < T; k += 16) {
        g.beginPath()
        g.moveTo(x + k, y + T)
        g.lineTo(x + k + T, y)
        g.stroke()
      }
      g.restore()
    }
    g.strokeStyle = '#b9bdc3'
    g.lineWidth = 2
    g.strokeRect(x + 1, y + 1, T - 2, T - 2)
  }
  const tx = new THREE.CanvasTexture(cv)
  tx.colorSpace = THREE.SRGBColorSpace
  tx.anisotropy = 4
  return tx
}

export function criaCena(): Cena {
  const cena = new THREE.Scene()
  cena.background = new THREE.Color('#ffffff')
  cena.add(new THREE.HemisphereLight('#ffffff', '#c9ccd1', 1.6))
  const sol = new THREE.DirectionalLight('#ffffff', 1.4)
  sol.position.set(-4, 9, -6)
  cena.add(sol)

  const descartaveis: { dispose: () => void }[] = []
  const guarda = <T extends { dispose: () => void }>(o: T) => { descartaveis.push(o); return o }

  // base: casas do mapa, hachuradas onde o caso não passa
  const tex = guarda(texturaBase())
  const gBase = guarda(new THREE.PlaneGeometry(X1 - X0, Z1 - Z0))
  gBase.rotateX(-Math.PI / 2)
  gBase.translate((X0 + X1) / 2, 0, (Z0 + Z1) / 2)
  cena.add(new THREE.Mesh(gBase, guarda(new THREE.MeshBasicMaterial({ map: tex }))))

  // superfície pelos nós com custo
  const no = new Map<string, Celula>()
  for (const c of D.celulas) if (c.custo !== null) no.set(`${c.i},${c.j}`, c)
  const indice = new Map<string, number>()
  const pos: number[] = []
  const cor: number[] = []
  const [v0, v1] = D.faixa_viavel
  for (const [k, c] of no) {
    indice.set(k, pos.length / 3)
    pos.push(px(c.i), py(c.custo!), pz(c.j))
    const cc = c.viavel ? COR_BAIXO.clone().lerp(COR_ALTO, (c.custo! - v0) / (v1 - v0)) : COR_GABARITO
    cor.push(cc.r, cc.g, cc.b)
  }
  const tri: number[] = []
  const linhas: number[] = []
  const p = (k: string) => { const c = no.get(k)!; return [px(c.i), py(c.custo!), pz(c.j)] }
  for (let i = 0; i < NI; i++) {
    for (let j = 0; j < NJ; j++) {
      const a = `${i},${j}`
      if (!no.has(a)) continue
      const b = `${i + 1},${j}`
      const d = `${i},${j + 1}`
      const e = `${i + 1},${j + 1}`
      if (no.has(b)) linhas.push(...p(a), ...p(b))
      if (no.has(d)) linhas.push(...p(a), ...p(d))
      if (no.has(b) && no.has(d) && no.has(e)) {
        tri.push(indice.get(a)!, indice.get(d)!, indice.get(b)!, indice.get(b)!, indice.get(d)!, indice.get(e)!)
      }
    }
  }
  const gSup = guarda(new THREE.BufferGeometry())
  gSup.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3))
  gSup.setAttribute('color', new THREE.Float32BufferAttribute(cor, 3))
  gSup.setIndex(tri)
  gSup.computeVertexNormals()
  const mSup = guarda(new THREE.MeshLambertMaterial({ vertexColors: true, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: 1, polygonOffsetUnits: 1 }))
  cena.add(new THREE.Mesh(gSup, mSup))

  const gLin = guarda(new THREE.BufferGeometry())
  gLin.setAttribute('position', new THREE.Float32BufferAttribute(linhas, 3))
  cena.add(new THREE.LineSegments(gLin, guarda(new THREE.LineBasicMaterial({ color: '#3f4855' }))))

  // nós: pontos viáveis escuros, pontos fora do gabarito claros
  for (const viavel of [true, false]) {
    const pts: number[] = []
    for (const c of no.values()) if (c.viavel === viavel && !c.adotado) pts.push(px(c.i), py(c.custo!), pz(c.j))
    const g = guarda(new THREE.BufferGeometry())
    g.setAttribute('position', new THREE.Float32BufferAttribute(pts, 3))
    cena.add(new THREE.Points(g, guarda(new THREE.PointsMaterial({
      color: viavel ? '#1f2a37' : '#8b8475', size: 7, sizeAttenuation: false,
    }))))
  }

  // eixos: contorno da base e eixo vertical de custo no canto do fundo à esquerda da tela (x = X1, z = Z1)
  const eixo: number[] = [
    X0, 0, Z0, X1, 0, Z0, X1, 0, Z0, X1, 0, Z1, X1, 0, Z1, X0, 0, Z1, X0, 0, Z1, X0, 0, Z0,
    X1, 0, Z1, X1, HY, Z1,
  ]
  const TICKS_CUSTO = [1700, 2100, 2500]
  for (const c of TICKS_CUSTO) eixo.push(X1, py(c), Z1, X1 - 0.25, py(c), Z1, X1, py(c), Z1, X1, py(c), Z1 - 0.18)
  const gEixo = guarda(new THREE.BufferGeometry())
  gEixo.setAttribute('position', new THREE.Float32BufferAttribute(eixo, 3))
  cena.add(new THREE.LineSegments(gEixo, guarda(new THREE.LineBasicMaterial({ color: '#1f2a37' }))))

  // adotado: esfera escura e linha tracejada até a base
  const A = D.adotado
  const adotado = new THREE.Vector3(px(A.i), py(A.custo!), pz(A.j))
  const esfera = new THREE.Mesh(guarda(new THREE.SphereGeometry(0.11, 24, 16)), guarda(new THREE.MeshBasicMaterial({ color: '#1f2a37' })))
  esfera.position.copy(adotado)
  cena.add(esfera)
  const gQueda = guarda(new THREE.BufferGeometry().setFromPoints([adotado.clone(), new THREE.Vector3(adotado.x, 0, adotado.z)]))
  const queda = new THREE.Line(gQueda, guarda(new THREE.LineDashedMaterial({ color: '#1f2a37', dashSize: 0.12, gapSize: 0.08 })))
  queda.computeLineDistances()
  cena.add(queda)

  // esbeltez recomendada L/h de 10 a 15 (Aula 1, slide 81): duas linhas tracejadas no chão, como curvas de nível
  const H0 = D.alturas[0], DH = D.alturas[1] - D.alturas[0], HMAX = D.alturas[NJ - 1]
  const zh = (h: number) => (h - H0) / DH * DZ
  const fimLambda: { lam: number, pos: THREE.Vector3 }[] = []
  for (const lam of [10, 15]) {
    const pts: THREE.Vector3[] = []
    D.vaos.forEach((v, i) => { const h = v / lam; if (h >= H0 - 1e-6 && h <= HMAX + 1e-6) pts.push(new THREE.Vector3(px(i), 0.015, zh(h))) })
    if (pts.length < 2) continue
    const g = guarda(new THREE.BufferGeometry().setFromPoints(pts))
    const l = new THREE.Line(g, guarda(new THREE.LineDashedMaterial({ color: '#c0392b', dashSize: 0.2, gapSize: 0.1 })))
    l.computeLineDistances()
    cena.add(l)
    fimLambda.push({ lam, pos: pts[0] })
    // em cada ponto da linha, uma vertical tracejada até a superfície (custo interpolado na altura), para ler o custo ali
    const custoEm = (i: number, h: number) => {
      const t = (h - H0) / DH, j0 = Math.floor(t), j1 = Math.min(NJ - 1, j0 + 1), f = t - j0
      const c0 = D.celulas.find(c => c.i === i && c.j === j0)?.custo, c1 = D.celulas.find(c => c.i === i && c.j === j1)?.custo
      return c0 != null && c1 != null ? c0 + (c1 - c0) * f : null
    }
    D.vaos.forEach((v, i) => {
      const h = v / lam
      if (h < H0 - 1e-6 || h > HMAX + 1e-6) return
      const c = custoEm(i, h)
      if (c == null) return
      const topo = new THREE.Vector3(px(i), py(c), zh(h))
      const gv = guarda(new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(px(i), 0.015, zh(h)), topo]))
      const lv = new THREE.Line(gv, guarda(new THREE.LineDashedMaterial({ color: '#c0392b', dashSize: 0.08, gapSize: 0.06 })))
      lv.computeLineDistances()
      cena.add(lv)
      const bola = new THREE.Mesh(guarda(new THREE.SphereGeometry(0.06, 16, 12)), guarda(new THREE.MeshBasicMaterial({ color: '#c0392b' })))
      bola.position.copy(topo)
      cena.add(bola)
    })
  }
  // rótulos (desenhados em HTML por cima, a 18 px lógicos)
  const rotulos: Rotulo[] = []
  D.vaos.forEach((v, i) => rotulos.push({ pos: new THREE.Vector3(px(i), 0, Z0 - 0.5), texto: br(v, 1), classe: 'tick' }))
  rotulos.push({ pos: new THREE.Vector3((X0 + X1) / 2 - 0.6, 0, Z0 - 2.1), texto: 'vão (m): divisões dos 92 m', classe: 'titulo' })
  for (const j of [0, 3, 6, 10]) {
    rotulos.push({ pos: new THREE.Vector3(X0 - 0.45, 0, pz(j)), texto: br(D.alturas[j], 2), classe: 'tick esq' })
  }
  rotulos.push({ pos: new THREE.Vector3(X0 - 0.45, 0, Z1 + 1.5), texto: 'altura da viga (m)', classe: 'titulo esq' })
  for (const f of fimLambda) rotulos.push({ pos: f.pos.clone().add(new THREE.Vector3(0.35, 0, -0.15)), texto: `L/h = ${f.lam}`, classe: 'tick lam' })
  for (const c of TICKS_CUSTO) rotulos.push({ pos: new THREE.Vector3(X1 + 0.15, py(c), Z1), texto: br(c), classe: 'tick dir' })
  rotulos.push({ pos: new THREE.Vector3(X1, HY + 0.35, Z1), texto: 'custo direto (R$/m²)', classe: 'titulo' })

  return {
    cena,
    adotado,
    rotulos,
    descarta: () => { for (const o of descartaveis) o.dispose() },
  }
}
