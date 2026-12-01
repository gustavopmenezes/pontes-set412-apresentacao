// Prova de carga, esquemática (etapa 9 da sequência construtiva da Entrega 1): treminhões canavieiros carregados
// de cana entram pelos dois tabuleiros (um por sentido, duas faixas em cada) e param sobre o tramo 2, do meio do vão
// até junto dos apoios (prova estática), com relógios comparadores sob as vigas no meio do vão; depois seguem viagem
// (prova dinâmica). Sem cargas nem prazos de projeto: só ilustração.
import * as THREE from 'three'
import G from './geometria.json'

const FAIXAS = [0, 1].map(f => G.barreira + 2.5 + 3.75 * (f + 0.5))
const X_PARA = 34.5          // meio do tramo 2 (P1 = 23, P2 = 46)
const COMP = 21.4            // cavalo + duas carretas
export const FASES_PROVA = { entra: 3.0, estatica: 3.0, dinamica: 3.6 }
export const DURACAO_PROVA = FASES_PROVA.entra + FASES_PROVA.estatica + FASES_PROVA.dinamica

function pos(x: number, sentido: number, u: number) {
  return new THREE.Vector3(x, G.zPav + 0.02 * (u - G.xlLocal[0]), sentido * (G.juntaLong / 2 + G.larg - u))
}
const suave = (k: number) => k * k * (3 - 2 * k)

export function criaProva(cena: THREE.Scene) {
  const recursos: Array<THREE.BufferGeometry | THREE.Material> = []
  const mat = (color: number) => { const m = new THREE.MeshLambertMaterial({ color }); recursos.push(m); return m }
  const cabine = mat(0xb8322b)
  const cinza = mat(0x4b5158)
  const cana = mat(0x9a9a4e)
  const palha = mat(0x7f7a3a)
  const pneu = mat(0x171b1f)
  const vermelho = mat(0xc0392b)
  const gCab = new THREE.BoxGeometry(2.6, 2.9, 2.5)
  const gChassi = new THREE.BoxGeometry(COMP, 0.3, 2.2)
  const gCarga = new THREE.BoxGeometry(8.6, 2.6, 2.5)
  const gEsteio = new THREE.BoxGeometry(0.12, 3.0, 0.12)
  const gRoda = new THREE.CylinderGeometry(0.52, 0.52, 0.45, 12).rotateX(Math.PI / 2)
  const gTopo = new THREE.CylinderGeometry(0.09, 0.09, 8.4, 5).rotateZ(Math.PI / 2)
  recursos.push(gCab, gChassi, gCarga, gEsteio, gRoda, gTopo)

  const treminhao = () => {
    const c = new THREE.Group()
    const add = (g: THREE.BufferGeometry, m: THREE.Material, x: number, y: number, z = 0) => {
      const mesh = new THREE.Mesh(g, m); mesh.position.set(x, y, z); c.add(mesh); return mesh
    }
    const x0 = COMP / 2
    add(gChassi, cinza, 0, 0.95)
    add(gCab, cabine, x0 - 1.3, 2.35)
    for (const xc of [x0 - 3.2 - 4.3, x0 - 3.2 - 8.6 - 0.6 - 4.3]) {
      add(gCarga, cana, xc, 2.45)
      for (let k = -4; k <= 4; k += 2) for (const z of [-1.3, 1.3]) add(gEsteio, cinza, xc + k, 2.6, z)
      for (const [y, z] of [[3.85, -0.7], [3.85, 0], [3.85, 0.7], [3.95, -0.35], [3.95, 0.35]]) add(gTopo, palha, xc, y, z)
    }
    for (const x of [x0 - 1.3, x0 - 4.2, x0 - 5.4, x0 - 10.0, x0 - 11.2, x0 - 14.0, x0 - 18.8, x0 - 20.0]) for (const z of [-1.0, 1.0]) add(gRoda, pneu, x, 0.52, z)
    return c
  }
  const grupo = new THREE.Group()
  const veiculos = [1, -1].flatMap(sentido => FAIXAS.map((u, i) => {
    const c = treminhao()
    if (sentido < 0) c.rotation.y = Math.PI
    grupo.add(c)
    return { c, sentido, u, atraso: 0.3 * i + (sentido < 0 ? 0.15 : 0) }
  }))
  // relógios comparadores: haste do chão até a face inferior de cada viga no meio do vão, nos dois tabuleiros
  const gHaste = new THREE.CylinderGeometry(0.06, 0.06, 1, 6)
  const gMostrador = new THREE.CylinderGeometry(0.35, 0.35, 0.12, 16).rotateX(Math.PI / 2)
  recursos.push(gHaste, gMostrador)
  const relogios = new THREE.Group()
  const altura = 6.5
  for (const s of [1, -1]) {
    for (const u of G.xlLocal as number[]) {
      const z = s * (G.juntaLong / 2 + G.larg - u)
      const h = new THREE.Mesh(gHaste, vermelho)
      h.scale.y = altura
      h.position.set(X_PARA, G.zSof - altura / 2 - 0.05, z)
      const m = new THREE.Mesh(gMostrador, vermelho)
      m.position.set(X_PARA, G.zSof - 0.6, z)
      relogios.add(h, m)
    }
  }
  grupo.add(relogios)
  grupo.visible = false
  cena.add(grupo)

  return {
    /** u: segundos desde o início da prova (negativo: escondida). Devolve a fase para a legenda. */
    atualiza(u: number): '' | 'estatica' | 'dinamica' {
      grupo.visible = u >= 0
      if (u < 0) return ''
      const { entra, estatica, dinamica } = FASES_PROVA
      relogios.visible = u >= entra * 0.7 && u < entra + estatica + 0.8
      for (const { c, sentido, u: faixa, atraso } of veiculos) {
        // a frente do treminhão fica a meio comprimento do centro, no sentido do tráfego
        const xIni = sentido > 0 ? -COMP : 92 + COMP
        const xFim = sentido > 0 ? 92 + COMP + 6 : -COMP - 6
        let x: number
        if (u < entra) x = xIni + (X_PARA - xIni) * suave(Math.min(1, Math.max(0, (u - atraso) / (entra - atraso))))
        else if (u < entra + estatica) x = X_PARA
        else x = X_PARA + (xFim - X_PARA) * Math.min(1, ((u - entra - estatica) / dinamica) ** 1.3)
        c.position.copy(pos(x, sentido, faixa))
        c.visible = Math.abs(x - 46) < 46 + COMP / 2 + 2
      }
      return u < entra + estatica ? 'estatica' : 'dinamica'
    },
    ancora: () => pos(X_PARA, 1, FAIXAS[0]).add(new THREE.Vector3(0, 3, 0)),
    descarta() {
      grupo.removeFromParent()
      for (const r of recursos) r.dispose()
    },
  }
}
