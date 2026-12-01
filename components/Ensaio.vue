<script setup>
import { computed, onBeforeUnmount, ref, watch } from 'vue'
import { useNav } from '@slidev/client'
import perguntas from '../dados/perguntas-ensaio.json'

const dados = import.meta.glob('../dados/audio-ensaio.json', { eager: true, import: 'default' })
const trilhas = dados['../dados/audio-ensaio.json'] ?? []
const nomes = [...new Set(trilhas.map(trilha => trilha.quem))]
const { currentSlideNo, go } = useNav()
const aberto = ref(false)
const audio = ref()
const fila = ref([])
const posicao = ref(0)
const decorrido = ref(0)
const reproduzindo = ref(false)
const fim = ref(false)
const erro = ref('')
const questao = ref(-1)
const resposta = ref(false)
const faixa = computed(() => fila.value[posicao.value])
const anterior = computed(() => fila.value.slice(0, posicao.value).reduce((soma, item) => soma + item.segundos, 0))
const total = computed(() => fila.value.reduce((soma, item) => soma + item.segundos, 0))
const pergunta = computed(() => perguntas[questao.value])
const memorizaCliques = ref(0)
let sessao = 0

function mmss(segundos) {
  const s = Math.floor(segundos)
  return Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0')
}

async function tocarFaixa() {
  const item = faixa.value
  if (!item) return
  const atual = sessao
  memorizaCliques.value = 0
  decorrido.value = anterior.value
  audio.value.src = import.meta.env.BASE_URL + item.audio
  await go(item.slide, 0)
  if (atual !== sessao) return
  try {
    await audio.value.play()
  } catch {
    if (atual === sessao) erro.value = 'O áudio não iniciou. Use Continuar para tentar novamente.'
  }
}

function iniciar(quem) {
  parar()
  fila.value = quem ? trilhas.filter(item => item.quem === quem) : trilhas
  posicao.value = 0
  questao.value = -1
  fim.value = false
  erro.value = ''
  tocarFaixa()
}

function parar() {
  sessao += 1
  audio.value?.pause()
  reproduzindo.value = false
}

async function continuar() {
  if (!faixa.value) return
  erro.value = ''
  try {
    await go(faixa.value.slide, memorizaCliques.value)
    await audio.value.play()
  } catch {
    erro.value = 'Não consegui reproduzir a trilha deste slide.'
  }
}

function sincronizar() {
  const item = faixa.value
  if (!item || !reproduzindo.value) return
  const tempo = audio.value.currentTime
  decorrido.value = anterior.value + Math.min(tempo, item.segundos)
  const cliques = item.cliques.filter(instante => instante <= tempo).length
  if (cliques !== memorizaCliques.value) {
    memorizaCliques.value = cliques
    go(item.slide, cliques)
  }
}

function avancar() {
  if (posicao.value + 1 < fila.value.length) {
    posicao.value += 1
    tocarFaixa()
    return
  }
  decorrido.value = total.value
  fim.value = true
  reproduzindo.value = false
  if (fila.value.length === trilhas.length) mostrarPergunta(0)
}

function mostrarPergunta(indice) {
  parar()
  questao.value = (indice + perguntas.length) % perguntas.length
  resposta.value = false
  go(pergunta.value.slide, 9999)
}

watch(currentSlideNo, (numero) => {
  if (reproduzindo.value && faixa.value && numero !== faixa.value.slide) parar()
})
onBeforeUnmount(parar)
</script>

<template>
  <Teleport to="body">
    <aside class="ensaio" @keydown.stop>
      <button class="ensaio-aba" type="button" :aria-expanded="aberto" @click="aberto = !aberto">
        Ensaio com áudio <span v-if="faixa">· {{ mmss(decorrido) }}</span>
      </button>
      <section v-show="aberto" class="ensaio-painel" aria-label="Ensaio com áudio">
        <div v-if="trilhas.length" class="ensaio-acoes">
          <button type="button" @click="iniciar()">Apresentação completa</button>
          <button v-for="nome in nomes" :key="nome" type="button" @click="iniciar(nome)">{{ nome }}</button>
        </div>
        <p v-else>Áudio em preparação.</p>
        <div v-if="faixa" class="ensaio-tempo">
          <span>{{ fim ? 'Tempo final' : faixa.quem + ' · slide ' + faixa.slide }}</span>
          <strong>{{ mmss(decorrido) }} / {{ mmss(total) }}</strong>
          <button v-if="!fim" type="button" @click="reproduzindo ? parar() : continuar()">{{ reproduzindo ? 'Pausar' : 'Continuar' }}</button>
        </div>
        <p v-if="fim && fila.length === trilhas.length">Limite de 7:00 · folga de {{ mmss(420 - total) }}</p>
        <p v-if="erro" role="alert">{{ erro }}</p>
        <audio ref="audio" preload="none" @play="reproduzindo = true" @pause="reproduzindo = false"
          @timeupdate="sincronizar" @ended="avancar" />
        <button v-if="!pergunta" type="button" @click="mostrarPergunta(0)">Simular perguntas</button>
        <template v-else>
          <p class="ensaio-pergunta">Pergunta {{ questao + 1 }}/{{ perguntas.length }} · {{ pergunta.quem }}</p>
          <p>{{ pergunta.pergunta }}</p>
          <div class="ensaio-acoes">
            <button type="button" @click="resposta = !resposta">{{ resposta ? 'Ocultar resposta' : 'Ver resposta' }}</button>
            <button v-if="pergunta.apoio" type="button" @click="go(pergunta.apoio, 9999)">Slide de apoio {{ pergunta.apoio }}</button>
            <button type="button" @click="mostrarPergunta(questao + 1)">Próxima pergunta</button>
          </div>
          <template v-if="resposta">
            <p>{{ pergunta.resposta }}</p>
            <small>{{ pergunta.referencia }}</small>
          </template>
        </template>
      </section>
    </aside>
  </Teleport>
</template>

<style scoped>
.ensaio {
  position: fixed;
  top: 3.5rem;
  right: 0.75rem;
  z-index: 100;
  display: grid;
  justify-items: end;
  color: #172637;
  font: 14px/1.45 system-ui, sans-serif;
}
.ensaio button {
  border: 1px solid #a8b9c2;
  border-radius: 6px;
  padding: 0.3rem 0.6rem;
  background: #fafcfd;
  color: #152f46;
  cursor: pointer;
}
.ensaio button:hover,
.ensaio button:focus-visible { background: #d5ecf6; }
.ensaio .ensaio-aba {
  border-color: #184869;
  background: #184869;
  color: #fff;
  font-weight: 650;
}
.ensaio-painel {
  display: grid;
  gap: 0.65rem;
  justify-items: start;
  width: min(420px, calc(100vw - 1.5rem));
  max-height: calc(100dvh - 7rem);
  overflow: auto;
  margin-top: 0.35rem;
  border: 1px solid #a8b9c2;
  border-radius: 8px;
  padding: 0.85rem;
  background: #f6fbfd;
  box-shadow: 0 6px 20px #10293a30;
}
.ensaio-acoes,
.ensaio-tempo { display: flex; flex-wrap: wrap; align-items: center; gap: 0.35rem; }
.ensaio p { margin: 0; }
.ensaio-pergunta { font-weight: 650; }
</style>
