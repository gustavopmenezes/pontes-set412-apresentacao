// Prova de carga, esquemática (etapa 9 da sequência construtiva da Entrega 1): dois caminhões basculantes
// carregados param no meio do tramo 2 (prova estática), relógios comparadores sob as vigas medem a flecha,
// e depois os caminhões atravessam a ponte (prova dinâmica). Sem prazos nem cargas de projeto: só ilustração.
import * as THREE from 'three'
import G from './geometria.json'

const FAIXAS = [0, 1].map(f => G.barreira + 2.5 + 3.75 * (f + 0.5))
const X_PARA = 34.5          // meio do tramo 2 (P1 = 23, P2 = 46)
const X_ENTRA = -6
const X_SAI = 100

export const FASES_PROVA = { entra: 2.6, estatica: 3.2, dinamica: 3.4 }
export const DURACAO_PROVA = FASES_PROVA.entra + FASES_PROVA.estatica + FASES_PROVA.dinamica

function pos(x: number, u: number) {
  return new THREE.Vector3(x, G.zPav + 0.02 * (u - G.xlLocal[0]), G.juntaLong / 2 + G.larg - u)
}
const suave = (k: number) => k * k * (3 - 2 * k)

export function criaProva(cena: THREE.Scene) {
  const recursos: Array<THREE.BufferGeometry | THREE.Material> = []
  const mat = (color: number) => { const m = new THREE.MeshLambertMaterial({ color }); recursos.push(m); return m }
  const amarelo = mat(0xe8b13a)
  const cinza = mat(0x5b6168)
  const brita = mat(0x9b8a74)
  const pneu = mat(0x171b1f)
  const vermelho = mat(0xc0392b)
  const gCab = new THREE.BoxGeometry(2.0, 2.4, 2.4)
  const gCacamba = new THREE.BoxGeometry(5.0, 1.5, 2.45)
  const gCarga = new THREE.BoxGeometry(4.6, 0.5, 2.1)
  const gChassi = new THREE.BoxGeometry(7.4, 0.35, 2.2)
  const gRoda = new THREE.CylinderGeometry(0.5, 0.5, 0.4, 12).rotateX(Math.PI / 2)
  recursos.push(gCab, gCacamba, gCarga, gChassi, gRoda)
  const grupo = new THREE.Group()
  const caminhoes = FAIXAS.map((u, i) => {
    const c = new THREE.Group()
    const add = (g: THREE.BufferGeometry, m: THREE.Material, x: number, y: number, z = 0) => {
      const mesh = new THREE.Mesh(g, m); mesh.position.set(x, y, z); c.add(mesh); return mesh
    }
    add(gChassi, cinza, 0, 0.85)
    add(gCab, amarelo, 2.6, 2.2)
    add(gCacamba, amarelo, -1.1, 1.8)
    add(gCarga, brita, -1.1, 2.6)
    for (const x of [2.6, -0.6, -2.4]) for (const z of [-1.0, 1.0]) add(gRoda, pneu, x, 0.5, z)
    grupo.add(c)
    return { c, u, atraso: 0.35 * i }
  })
  // relógios comparadores: haste do chão até a face inferior de cada viga no meio do vão, com mostrador
  const gHaste = new THREE.CylinderGeometry(0.06, 0.06, 1, 6)
  const gMostrador = new THREE.CylinderGeometry(0.35, 0.35, 0.12, 16).rotateX(Math.PI / 2)
  recursos.push(gHaste, gMostrador)
  const relogios = new THREE.Group()
  const altura = 6.5
  for (const u of G.xlLocal as number[]) {
    const z = G.juntaLong / 2 + G.larg - u
    const h = new THREE.Mesh(gHaste, vermelho)
    h.scale.y = altura
    h.position.set(X_PARA, G.zSof - altura / 2 - 0.05, z)
    const m = new THREE.Mesh(gMostrador, vermelho)
    m.position.set(X_PARA, G.zSof - 0.6, z)
    relogios.add(h, m)
  }
  grupo.add(relogios)
  grupo.visible = false
  cena.add(grupo)

  return {
    /** u: segundos desde o início da prova (negativo: escondida). Devolve a fase para a legenda. */
    atualiza(u: number): '' | 'estatica' | 'dinamica' {
      grupo.visible = u >= 0
      if (u < 0) return ''
      const { entra, estatica } = FASES_PROVA
      relogios.visible = u >= entra * 0.7 && u < entra + estatica + 0.8
      for (const { c, u: faixa, atraso } of caminhoes) {
        let x: number
        if (u < entra) x = X_ENTRA + (X_PARA - X_ENTRA) * suave(Math.min(1, Math.max(0, (u - atraso) / (entra - atraso))))
        else if (u < entra + estatica) x = X_PARA
        else x = X_PARA + (X_SAI - X_PARA) * Math.min(1, ((u - entra - estatica) / FASES_PROVA.dinamica) ** 1.4)
        c.position.copy(pos(x - 4.2 * atraso / 0.35, faixa))
      }
      return u < entra + estatica ? 'estatica' : 'dinamica'
    },
    ancora: () => pos(X_PARA, FAIXAS[0]).add(new THREE.Vector3(0, 3, 0)),
    descarta() {
      grupo.removeFromParent()
      for (const r of recursos) r.dispose()
    },
  }
}
