<script setup lang="ts">
import { computed, onBeforeUnmount, ref, watch } from 'vue'
import { useIsSlideActive, useNav, useSlideContext } from '@slidev/client'

const ativo = useIsSlideActive()
const { isPrintMode, slides, clicksTotal } = useNav()
// Numeração só do corpo: apêndice (frontmatter apoio) fica sem número e fora do total.
const total = computed(() => slides.value.filter(r => !r.meta?.slide?.frontmatter?.apoio).length)
const { $renderContext, $frontmatter: frontmatter, $page: pagina, $clicks } = useSlideContext()
const aoVivo = computed(() => !isPrintMode.value && ['slide', 'presenter'].includes($renderContext.value))
const anima = computed(() => ativo.value && aoVivo.value)
// Slide padrão: linha de olho (item do enunciado), título e o corpo do slide.
// Frontmatter: olho, title (no slide 1, titulo, porque title ali é o nome do deck). Os campos quem e tempo servem só ao roteiro (scripts/gera_roteiro.py).
// 'titulos' (opcional): um título por clique, para o título acompanhar o que está na tela; no PDF vale o último.
const tituloTela = computed(() => {
  const ts = frontmatter.titulos as string[] | undefined
  if (!ts?.length) return frontmatter.titulo || frontmatter.title
  const k = isPrintMode.value ? ts.length - 1 : Math.min(ts.length - 1, Number($clicks.value) || 0)
  return ts[k]
})

// Indicador "pode passar" (só ao vivo): bolinhas dos cliques previstos, barrinha da animação (frontmatter 'anim', em s)
// e o tempo previsto da fala (frontmatter 'tempo'). O número fica cinza até tudo cumprir; então fica preto com "→".
// O relógio começa ao entrar no slide e zera ao sair.
const inicio = ref(0)
const agora = ref(0)
let relogio: ReturnType<typeof setInterval> | undefined
function para() { if (relogio) clearInterval(relogio); relogio = undefined }
watch(anima, (v) => {
  para()
  if (!v) return
  inicio.value = performance.now()
  agora.value = inicio.value
  relogio = setInterval(() => { agora.value = performance.now() }, 200)
}, { immediate: true })
onBeforeUnmount(para)
const passado = computed(() => (agora.value - inicio.value) / 1000)
const nCliques = computed(() => (anima.value ? Number(clicksTotal.value) || 0 : 0))
const feitos = computed(() => Math.min(nCliques.value, Number($clicks.value) || 0))
const tAnim = computed(() => Number(frontmatter.anim) || 0)
const tFala = computed(() => (frontmatter.apoio ? 0 : Number(frontmatter.tempo) || 0))
const fracAnim = computed(() => (tAnim.value ? Math.min(1, passado.value / tAnim.value) : 1))
const pronto = computed(() => feitos.value >= nCliques.value && fracAnim.value >= 1 && passado.value >= tFala.value)
const mmss = (s: number) => `${Math.floor(s / 60)}:${String(Math.floor(s % 60)).padStart(2, '0')}`
</script>

<template>
  <div class="slidev-layout padrao" :class="{ anima }">
    <header class="cabeca">
      <div v-if="frontmatter.olho" class="olho">{{ frontmatter.olho }}</div>
      <h1 v-if="tituloTela">{{ tituloTela }}</h1>
    </header>
    <div class="corpo"><slot /></div>
    <div class="rodape" :class="{ vivo: anima, pronto: anima && pronto }">
      <template v-if="anima">
        <span v-if="tAnim" class="trilho-anim" :title="`animação: ${mmss(Math.min(passado, tAnim))} / ${mmss(tAnim)}`"><i :style="{ width: `${fracAnim * 100}%` }" /></span>
        <span v-if="tFala" class="tempo-fala">{{ mmss(Math.min(passado, 599)) }} / {{ mmss(tFala) }}</span>
        <span v-for="k in nCliques" :key="k" class="bola" :class="{ cheia: k <= feitos }" />
      </template>
      <span v-if="!frontmatter.apoio" class="num">{{ pagina }}/{{ total }}</span><span v-if="anima && pronto" class="seta">→</span>
    </div>
  </div>
</template>

<style scoped>
.rodape { display: flex; align-items: center; gap: 6px; }
.rodape .bola { width: 8px; height: 8px; border-radius: 50%; border: 1.5px solid #9a9fa8; }
.rodape .bola.cheia { background: #9a9fa8; }
.rodape .trilho-anim { position: relative; width: 44px; height: 3px; background: #e3e6ea; }
.rodape .trilho-anim i { position: absolute; left: 0; top: 0; bottom: 0; background: #9a9fa8; }
.rodape .tempo-fala { font-variant-numeric: tabular-nums; }
.rodape.pronto { color: #1f2a37; }
.rodape.pronto .bola { border-color: #1f2a37; }
.rodape.pronto .bola.cheia { background: #1f2a37; }
.rodape.pronto .trilho-anim i { background: #1f2a37; }
.rodape .seta { font-weight: 700; }
</style>
