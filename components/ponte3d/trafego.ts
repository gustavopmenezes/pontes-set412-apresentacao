import * as THREE from 'three'
import G from './geometria.json'

const FAIXAS = [0, 1, 2].map(faixa => G.barreira + 2.5 + 3.75 * (faixa + 0.5))
const R_RODA = 0.31

function ponto(x: number, sentido: number, u: number) {
  return new THREE.Vector3(
    x,
    G.zPav + 0.02 * (u - G.xlLocal[0]),
    sentido * (G.juntaLong / 2 + G.larg - u),
  )
}

export interface OpcoesTrafego {
  inicio?: number            // x (m) em que os veículos entram
  fim?: number               // x (m) em que saem
  sentidos?: number[]        // 1 e/ou −1
  fumaca?: boolean           // fumaça discreta do escapamento
}

/** Tráfego ilustrativo sobre as faixas do modelo: rodas girando no asfalto e, se pedido, um pouco de fumaça. */
export function criaTrafego(cena: THREE.Scene, op: OpcoesTrafego = {}) {
  const INICIO = op.inicio ?? 1
  const FIM = op.fim ?? 91
  const COMPRIMENTO = FIM - INICIO
  const grupo = new THREE.Group()
  const recursos: Array<THREE.BufferGeometry | THREE.Material> = []
  const material = (color: number) => {
    const m = new THREE.MeshLambertMaterial({ color })
    recursos.push(m)
    return m
  }
  const vidro = material(0x273946)
  const pneu = material(0x171b1f)
  const aro = material(0x9aa3ab)
  const branco = material(0xffe5b3)
  const vermelho = material(0xba352d)
  const tintas = [0xf4d48a, 0x416d8f, 0xa75240, 0xd7dce0, 0x9cabb5, 0x536a58].map(material)
  const carroceria = new THREE.BoxGeometry(4.45, 0.49, 1.84)
  const cabine = new THREE.BoxGeometry(2.37, 0.58, 1.64)
  const rodas = new THREE.CylinderGeometry(R_RODA, R_RODA, 0.22, 12).rotateX(Math.PI / 2)
  const raio = new THREE.BoxGeometry(0.5, 0.07, 0.24)    // marca no aro: mostra a roda girando
  const lampada = new THREE.BoxGeometry(0.07, 0.16, 0.38)
  recursos.push(carroceria, cabine, rodas, raio, lampada)
  const sentidos = op.sentidos ?? [1, -1]

  // fumaça: partículas cinza que saem do escapamento, sobem e se apagam (uma nuvem por veículo)
  const N_FUMACA = 7
  const texFumaca = (() => {
    const cv = document.createElement('canvas')
    cv.width = cv.height = 32
    const g = cv.getContext('2d')!
    const gr = g.createRadialGradient(16, 16, 0, 16, 16, 16)
    gr.addColorStop(0, 'rgba(120,124,128,0.55)')
    gr.addColorStop(1, 'rgba(120,124,128,0)')
    g.fillStyle = gr
    g.fillRect(0, 0, 32, 32)
    return new THREE.CanvasTexture(cv)
  })()
  const matFumaca = new THREE.PointsMaterial({ size: 0.9, map: texFumaca, transparent: true, depthWrite: false, opacity: 0.7 })
  recursos.push(matFumaca)

  const carros = sentidos.flatMap((sentido, pista) =>
    FAIXAS.map((u, faixa) => {
      const carro = new THREE.Group()
      const giram: THREE.Object3D[] = []
      const add = (g: THREE.BufferGeometry, m: THREE.Material, x: number, y: number, z: number) => {
        const mesh = new THREE.Mesh(g, m)
        mesh.position.set(x, y, z)
        carro.add(mesh)
        return mesh
      }
      const cor = tintas[(pista * FAIXAS.length + faixa) % tintas.length]
      add(carroceria, cor, 0, 0.57, 0)
      add(cabine, vidro, -0.22, 1.05, 0)
      for (const x of [-1.37, 1.37]) {
        for (const z of [-0.82, 0.82]) {
          const roda = new THREE.Group()
          roda.position.set(x, R_RODA, z)
          roda.add(new THREE.Mesh(rodas, pneu))
          const m = new THREE.Mesh(raio, aro)
          m.position.z = z > 0 ? 0.12 : -0.12
          roda.add(m)
          carro.add(roda)
          giram.push(roda)
        }
      }
      for (const z of [-0.61, 0.61]) {
        add(lampada, branco, 2.23, 0.62, z)
        add(lampada, vermelho, -2.23, 0.62, z)
      }
      let fumaca: THREE.Points | undefined
      if (op.fumaca) {
        const geo = new THREE.BufferGeometry()
        geo.setAttribute('position', new THREE.Float32BufferAttribute(new Float32Array(N_FUMACA * 3), 3))
        recursos.push(geo)
        fumaca = new THREE.Points(geo, matFumaca)
        fumaca.frustumCulled = false
        carro.add(fumaca)
      }
      carro.rotation.y = sentido === 1 ? 0 : Math.PI
      grupo.add(carro)
      return { carro, giram, fumaca, u, sentido, fase: (faixa * 25 + pista * 13 + 8) % COMPRIMENTO, velocidade: 12 + faixa * 2.5 }
    }),
  )
  grupo.visible = false
  cena.add(grupo)

  return {
    atualiza(tempo: number) {
      grupo.visible = tempo >= 0
      if (!grupo.visible) return
      for (const { carro, giram, fumaca, u, sentido, fase, velocidade } of carros) {
        const d = (tempo * velocidade + fase) % COMPRIMENTO
        const x = sentido === 1 ? INICIO + d : FIM - d
        // A travessia termina nas pontas do trecho; o veículo completo fica sobre o tabuleiro.
        carro.visible = d > 2.3 && d < COMPRIMENTO - 2.3
        carro.position.copy(ponto(x, sentido, u))
        const ang = -(tempo * velocidade + fase) / R_RODA
        for (const r of giram) r.rotation.z = ang
        if (fumaca) {
          const pos = fumaca.geometry.getAttribute('position') as THREE.BufferAttribute
          for (let i = 0; i < N_FUMACA; i++) {
            const f = ((tempo * 1.1 + i / N_FUMACA) % 1)          // idade da partícula, 0 a 1
            pos.setXYZ(i, -2.35 - 1.6 * f, 0.32 + 0.9 * f * f, 0.55 + 0.25 * Math.sin(7 * f + i))
          }
          pos.needsUpdate = true
        }
      }
    },
    ancora(sentido: number) {
      return ponto(sentido === 1 ? INICIO + COMPRIMENTO * 0.37 : INICIO + COMPRIMENTO * 0.63, sentido, FAIXAS[1])
    },
    descarta() {
      grupo.removeFromParent()
      for (const recurso of recursos) recurso.dispose()
      texFumaca.dispose()
    },
  }
}

/** Trem-tipo TB-450 (NBR 7188; E2 item 2.2): 3 eixos de 150 kN a 1,5 m, 6 rodas de 75 kN a 2,0 m, em 3,0 × 6,0 m,
 *  encostado na barreira do lado da L1 com a primeira roda a 0,50 m da face; multidão de 5 kN/m² em volta. */
export function criaTB450(cena: THREE.Scene, xCentro: number, xIni: number, xFim: number) {
  const recursos: Array<THREE.BufferGeometry | THREE.Material> = []
  const grupo = new THREE.Group()
  const uRoda1 = G.barreira + 0.5
  const uCentro = uRoda1 + 1.0
  const base = ponto(xCentro, 1, uCentro)
  const matVeic = new THREE.MeshLambertMaterial({ color: 0xc0392b, transparent: true, opacity: 0.9 })
  const matRoda = new THREE.MeshLambertMaterial({ color: 0x171b1f })
  const matMult = new THREE.MeshBasicMaterial({ color: 0xc0392b, transparent: true, opacity: 0.22, depthWrite: false })
  recursos.push(matVeic, matRoda, matMult)
  // caixa do veículo, 6,0 m na direção do tráfego e 3,0 m de largura
  const caixa = new THREE.BoxGeometry(6.0, 1.1, 3.0)
  const roda = new THREE.CylinderGeometry(0.45, 0.45, 0.35, 14).rotateX(Math.PI / 2)
  recursos.push(caixa, roda)
  const veic = new THREE.Mesh(caixa, matVeic)
  veic.position.set(0, 1.45, 0)
  grupo.add(veic)
  for (const dx of [-1.5, 0, 1.5]) {
    for (const dz of [-1.0, 1.0]) {
      const r = new THREE.Mesh(roda, matRoda)
      r.position.set(dx, 0.45, dz)
      grupo.add(r)
    }
  }
  // multidão: a pista inteira do tabuleiro no trecho, fora da área do veículo (5 kN/m²)
  const largPista = G.larg - 2 * G.barreira
  const mult = new THREE.Mesh(new THREE.PlaneGeometry(xFim - xIni, largPista).rotateX(-Math.PI / 2), matMult)
  recursos.push(mult.geometry)
  mult.position.set((xIni + xFim) / 2 - xCentro, 0.04, uCentro - G.larg / 2)
  grupo.add(mult)
  grupo.position.copy(base)
  grupo.visible = false
  cena.add(grupo)
  return {
    grupo,
    ancora: () => base.clone().add(new THREE.Vector3(0, 2.0, 0)),
    mostra(v: boolean, alfa = 1) {
      grupo.visible = v
      matVeic.opacity = 0.9 * alfa
      matMult.opacity = 0.22 * alfa
    },
    descarta() {
      grupo.removeFromParent()
      for (const r of recursos) r.dispose()
    },
  }
}
