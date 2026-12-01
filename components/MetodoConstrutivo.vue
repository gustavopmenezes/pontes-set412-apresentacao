<script setup lang="ts">
// Método construtivo: a obra se monta em laço no 3D (pré-moldado em tom quente, moldado no local em tom frio) e,
// ao lado, as 9 etapas da sequência construtiva da Entrega 1 (item 4.7, p. 16 do pacote), com a etapa em curso
// destacada e um mini-cronograma (prazos ESTIMADOS pelo grupo; o projeto não tem cronograma).
// O aparelho de apoio aparece ampliado enquanto as vigas do tramo 2 são lançadas, ligado ao lugar dele sobre P1.
// No fim do laço, a prova de carga (NBR 9607: basculantes em 4 etapas de carga e 2 de descarga, relógios, depois a travessia).
// No PDF: quatro quadros da montagem em 2 × 2 e os 9 cartões.
import { computed, ref } from 'vue'
import { useNav, useSlideContext } from '@slidev/client'
import Ponte3D from './Ponte3D.vue'
import { COR_LOCAL, COR_PRE } from './ponte3d/modelo'

const { isPrintMode } = useNav()
const { $renderContext } = useSlideContext()
const estatico = computed(() => isPrintMode.value || !['slide', 'presenter'].includes($renderContext.value))
const base = import.meta.env.BASE_URL

// etapas do pacote (mesma ordem), encurtadas; prazo estimado em semanas: início e fim no cronograma
const ETAPAS = [
  { t: 'Estacas e blocos, na estiagem', i: 0, f: 8 },
  { t: 'Pilares, travessas e cortinas', i: 3, f: 11 },
  { t: 'Aterro de E1 e pré-moldadas', i: 0, f: 10 },
  { t: 'Lançamento com a treliça', i: 10, f: 14 },
  { t: 'Transversinas', i: 11, f: 15 },
  { t: 'Pré-lajes e capa de concreto', i: 13, f: 18 },
  { t: 'Transição, aterro de E2, alas', i: 16, f: 19 },
  { t: 'Pavimento, barreiras, juntas', i: 18, f: 21 },
  { t: 'Prova de carga', i: 21, f: 22 },
]
const TOTAL = 22
// etapa do 3D (0 terreno; 1 a 8 as etapas; 9 obra pronta e prova de carga) -> cartão ativo (0 a 8)
const etapa3d = ref(0)
const ativo = computed(() => (etapa3d.value <= 0 ? -1 : Math.min(8, etapa3d.value - 1 + (etapa3d.value >= 9 ? 1 : 0))))
const marca = ref<{ x: number, y: number } | null>(null)
const fase = ref('')
const tipoFase = computed(() => fase.value.split(':')[0])
const etapaFase = computed(() => fase.value.split(':')[1] ?? '')
const hex = (c: number) => `#${c.toString(16).padStart(6, '0')}`
</script>

<template>
  <div class="metodo">
    <div class="esq">
      <div class="m3d">
        <template v-if="!estatico">
          <Ponte3D etapas laco fabricacao prova marca :perto="0.74" :orbita="false" :rotulo="false"
            @etapa="(n: number) => (etapa3d = n)" @marca="(p) => (marca = p)" @prova="(f: string) => (fase = f)" />
          <svg v-if="marca" class="liga">
            <circle :cx="marca.x" :cy="marca.y" r="17" />
            <line :x1="marca.x + 12" :y1="marca.y - 12" x2="62%" y2="120" />
          </svg>
          <Transition name="neo">
            <div v-if="marca" class="neo">
              <img :src="`${base}img/s-neoprene.png`" alt="Aparelho de neoprene fretado sobre o calço, sobre a travessa">
              <p>Apoia a viga biapoiada e a deixa girar e dilatar; o calço, de 15 a 43 cm, dá o caimento de 2% da pista.</p>
            </div>
          </Transition>
          <Transition name="neo">
            <div v-if="fase" :key="tipoFase" class="prova">
              <b v-if="etapaFase" class="etapa">{{ tipoFase === 'carga' ? `${etapaFase}/4` : `${etapaFase}/2` }}</b>
              <span v-if="tipoFase === 'carga'">Prova estática (NBR 9607:2023): basculantes com brita, pesados antes, somam 0,70 da carga móvel e entram em 4 etapas de até 25%; cada etapa espera os relógios estabilizarem.</span>
              <span v-else-if="tipoFase === 'descarga'">Carga máxima mantida por 10 min; descarga em 2 etapas e, 5 min depois, a flecha residual, que deve ficar em até 5% da medida.</span>
              <span v-else>Prova dinâmica (NBR 15307): sem carga especial, acelerômetros no terço de cada vão e no topo dos pilares medem a vibração do tráfego e do vento; dela saem as frequências e a rigidez.</span>
            </div>
          </Transition>
        </template>
        <div v-else class="quadros">
          <img v-for="n in [1, 4, 6, 8]" :key="n" :src="`${base}img/metodo-${n}.png`" :alt="`Etapa ${n} da montagem`">
        </div>
        <div class="legenda">
          <div><i :style="{ background: hex(COR_PRE) }" />pré-moldado</div>
          <div><i :style="{ background: hex(COR_LOCAL) }" />moldado no local</div>
        </div>
      </div>
      <p class="hip"><b>Prazos estimados</b>, com as hipóteses adotadas pelo grupo: 1 fôrma metálica e 1 longarina por dia útil, com cura acelerada, dão as 48 vigas em cerca de 10 semanas; a treliça de 48 m lança 2 a 4 vigas de 437 kN por dia. Total: cerca de 22 semanas, 5 meses. <b class="ast">* Pelos dois lados</b>, com 2 fôrmas e uma 2ª treliça entrando por E2: cerca de 20 semanas. Num cenário de tráfego desviado, cada semana custa cerca de R$ 2 milhões aos usuários (Apêndice).</p>
    </div>
    <div class="dir">
      <ol class="cartoes">
        <li v-for="(e, k) in ETAPAS" :key="k" :class="{ on: k === ativo && !estatico }">
          <div class="linha"><b>{{ k + 1 }}</b><span>{{ e.t }}</span><em>{{ e.f - e.i }} sem.</em></div>
          <div class="trilho"><i :style="{ left: `${e.i / TOTAL * 100}%`, width: `${(e.f - e.i) / TOTAL * 100}%` }" /></div>
        </li>
      </ol>
      <div class="eixo"><span>0</span><span>5</span><span>10</span><span>15</span><span>20 sem.</span></div>
    </div>
  </div>
</template>

<style scoped>
.metodo { display: grid; grid-template-columns: minmax(0, 1fr) 380px; grid-template-rows: minmax(0, 1fr); gap: 16px; width: 100%; height: 100%; min-height: 0; }
.esq { display: flex; flex-direction: column; gap: 6px; min-height: 0; }
.m3d { position: relative; flex: 1 1 0; min-height: 0; }
.legenda { position: absolute; left: 0; bottom: 0; font-size: 18px; line-height: 1.2; color: #1f2a37; background: rgba(255, 255, 255, 0.8); padding: 2px 6px; }
.legenda i { display: inline-block; width: 15px; height: 12px; margin-right: 6px; vertical-align: -1px; border: 1px solid #6b7280; }
.hip { margin: 0; font-size: 18px; line-height: 1.25; color: #3b4452; }
.liga { position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none; overflow: visible; }
.liga circle { fill: none; stroke: #b4452f; stroke-width: 2; stroke-dasharray: 4 3; }
.liga line { stroke: #b4452f; stroke-width: 1.6; }
.neo { position: absolute; right: 0; top: 0; width: 38%; background: rgba(255, 255, 255, 0.94); box-shadow: 0 0 0 1.5px #b4452f; padding: 4px 6px; }
.neo img { display: block; width: 100%; }
.neo p { margin: 2px 0 0; font-size: 18px; line-height: 1.2; color: #1f2a37; }
.prova .etapa { display: inline-block; margin-right: 6px; padding: 0 6px; background: #d9a066; color: #1f2a37; }
.prova { position: absolute; left: 0; top: 0; max-width: 100%; font-size: 17px; line-height: 1.25; color: #fff; background: #1f2a37; padding: 4px 8px; }
.neo-enter-active, .neo-leave-active { transition: opacity 0.4s ease; }
.neo-enter-from, .neo-leave-to { opacity: 0; }
.quadros { display: grid; grid-template-columns: 1fr 1fr; grid-template-rows: 1fr 1fr; gap: 6px; height: 100%; padding-bottom: 50px; box-sizing: border-box; }
.quadros img { width: 100%; height: 100%; object-fit: contain; min-height: 0; }
.dir { display: flex; flex-direction: column; min-height: 0; }
.cartoes { list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column; justify-content: space-between; flex: 1 1 0; }
.cartoes li { padding: 2px 8px 4px; border-left: 3px solid #c9ced6; color: #3b4452; transition: background 0.3s ease, color 0.3s ease; }
.linha { display: flex; gap: 8px; align-items: baseline; font-size: 20px; line-height: 1.15; }
.linha b { flex: 0 0 16px; }
.linha span { flex: 1 1 auto; }
.linha em { font-style: normal; font-size: 18px; color: #6b7280; white-space: nowrap; }
.trilho { position: relative; height: 7px; margin: 3px 0 0 24px; background: #eef0f3; }
.trilho i { position: absolute; top: 0; bottom: 0; background: #8b96a5; }
.cartoes li.on { background: #1f2a37; color: #fff; border-left-color: #d9a066; }
.cartoes li.on em { color: #d6dbe2; }
.cartoes li.on .trilho { background: #3a4656; }
.cartoes li.on .trilho i { background: #d9a066; }
.eixo { display: flex; justify-content: space-between; margin: 4px 0 0 32px; font-size: 18px; color: #6b7280; }
</style>
