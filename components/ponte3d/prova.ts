// Prova de carga, esquemática (etapa 9 da sequência construtiva da Entrega 1), no espírito da ABNT NBR 9607:2019:
// caminhões basculantes de 3 eixos, carregados de brita e pesados em balança, entram um a um nos dois tabuleiros
// (cada tabuleiro é uma estrutura independente) e param sobre o tramo 2, dois por faixa, em torno do meio do vão.
// São 4 etapas de carga (cada uma com no máximo 25% da carga de prova) e 2 de descarga; os relógios comparadores sob
// as vigas no meio do vão leem a flecha a cada etapa e, no fim, a flecha residual. Depois, a prova dinâmica: um
// caminhão por tabuleiro atravessa a ponte: o tráfego que excita as vibrações naturais medidas (NBR 15307:2005).
// Sem cargas nem prazos de projeto: só ilustração.
import * as THREE from 'three'
import G from './geometria.json'

const FAIXAS = [0, 1].map(f => G.barreira + 2.5 + 3.75 * (f + 0.5))
const X_PARA = 34.5          // meio do tramo 2 (P1 = 23, P2 = 46)
const COMP = 9.0             // basculante 6x4
const AFAST = COMP / 2 + 0.3 // dois caminhões por faixa, um de cada lado do meio do vão
const ETAPA = 1.6            // s por etapa (entrada em 1,1 s, depois a leitura)
const ANDA = 1.1
export const FASES_PROVA = { carga: 4 * ETAPA, descarga: 2 * ETAPA, dinamica: 3.2 }
export const DURACAO_PROVA = FASES_PROVA.carga + FASES_PROVA.descarga + FASES_PROVA.dinamica

function pos(x: number, sentido: number, u: number) {
  return new THREE.Vector3(x, G.zPav + 0.02 * (u - G.xlLocal[0]), sentido * (G.juntaLong / 2 + G.larg - u))
}
const suave = (k: number) => { const t = Math.min(1, Math.max(0, k)); return t * t * (3 - 2 * t) }

export function criaProva(cena: THREE.Scene) {
  const recursos: Array<THREE.BufferGeometry | THREE.Material> = []
  const mat = (color: number) => { const m = new THREE.MeshLambertMaterial({ color }); recursos.push(m); return m }
  const cabine = mat(0xe8e4da)
  const cinza = mat(0x4b5158)
  const cacamba = mat(0xd9a21b)
  const brita = mat(0x8d8a83)
  const pneu = mat(0x171b1f)
  const vermelho = mat(0xc0392b)
  const gCab = new THREE.BoxGeometry(2.3, 2.6, 2.5)
  const gChassi = new THREE.BoxGeometry(COMP, 0.3, 2.2)
  const gCacamba = new THREE.BoxGeometry(5.6, 1.5, 2.5)
  const gBrita = new THREE.BoxGeometry(5.0, 0.45, 2.2)
  const gRoda = new THREE.CylinderGeometry(0.52, 0.52, 0.45, 12).rotateX(Math.PI / 2)
  recursos.push(gCab, gChassi, gCacamba, gBrita, gRoda)

  const basculante = () => {
    const c = new THREE.Group()
    const add = (g: THREE.BufferGeometry, m: THREE.Material, x: number, y: number, z = 0) => {
      const mesh = new THREE.Mesh(g, m); mesh.position.set(x, y, z); c.add(mesh); return mesh
    }
    add(gChassi, cinza, 0, 0.95)
    add(gCab, cabine, COMP / 2 - 1.15, 2.3)
    add(gCacamba, cacamba, -1.3, 1.95)
    add(gBrita, brita, -1.3, 2.9)
    for (const x of [3.3, -2.4, -3.7]) for (const z of [-1.0, 1.0]) add(gRoda, pneu, x, 0.52, z)
    return c
  }
  const grupo = new THREE.Group()
  // ordem de entrada: faixa 1 à frente, faixa 2 à frente, faixa 1 atrás, faixa 2 atrás (nos dois tabuleiros juntos)
  const ORDEM = [[0, 1], [1, 1], [0, -1], [1, -1]] as const
  const veiculos = [1, -1].flatMap(sentido => ORDEM.map(([f, lado], k) => {
    const c = basculante()
    if (sentido < 0) c.rotation.y = Math.PI
    grupo.add(c)
    return { c, sentido, u: FAIXAS[f], k, alvo: X_PARA + sentido * lado * AFAST, frente: lado > 0 }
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
    /** u: segundos desde o início da prova (negativo: escondida). Devolve a fase para a legenda ('carga:2' etc.). */
    atualiza(u: number): string {
      grupo.visible = u >= 0
      if (u < 0) return ''
      const { carga, descarga } = FASES_PROVA
      relogios.visible = u < carga + descarga + 0.4
      for (const { c, sentido, u: faixa, k, alvo, frente } of veiculos) {
        const xIni = sentido > 0 ? -COMP : 92 + COMP
        const xFim = sentido > 0 ? 92 + COMP + 4 : -COMP - 4
        let x: number
        if (u < carga + descarga) {
          const saida = carga + (frente ? 0 : ETAPA)
          if (u < saida) x = xIni + (alvo - xIni) * suave((u - k * ETAPA) / ANDA)
          else x = alvo + (xFim - alvo) * suave((u - saida) / ANDA)
        } else if (k === 0) {
          // prova dinâmica: o primeiro caminhão de cada tabuleiro volta e atravessa a ponte inteira
          x = xIni + (xFim - xIni) * Math.min(1, (u - carga - descarga) / FASES_PROVA.dinamica)
        } else {
          x = xFim
        }
        c.position.copy(pos(x, sentido, faixa))
        c.visible = Math.abs(x - 46) < 46 + COMP / 2 + 1 && (u < carga + descarga || k === 0)
      }
      if (u < carga) return `carga:${Math.min(4, Math.floor(u / ETAPA) + 1)}`
      if (u < carga + descarga) return `descarga:${Math.min(2, Math.floor((u - carga) / ETAPA) + 1)}`
      return 'dinamica'
    },
    ancora: () => pos(X_PARA, 1, FAIXAS[0]).add(new THREE.Vector3(0, 3, 0)),
    descarta() {
      grupo.removeFromParent()
      for (const r of recursos) r.dispose()
    },
  }
}
