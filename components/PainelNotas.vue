<script setup lang="ts">
// Painel "Notas" para quem abre o site sem a apresentação ao vivo: para o slide atual, o assunto explicado em texto
// corrido (components/explicacoes/<língua>.json, pela chave do título) e, embaixo, a fala do apresentador (a nota do
// slide). Acompanha a navegação, fecha com Esc ou clique fora, rola se for longo e lembra se estava aberto.
import { computed, onBeforeUnmount, onMounted, ref, watch } from 'vue'
import { useNav } from '@slidev/client'
import pt from './explicacoes/pt.json'
import en from './explicacoes/en.json'
import es from './explicacoes/es.json'
import fr from './explicacoes/fr.json'
import ru from './explicacoes/ru.json'
import { lingua, tr } from './i18n'

const TEXTOS: Record<string, Record<string, string>> = { pt, en, es, fr, ru }

const props = withDefaults(defineProps<{ textos?: Record<string, string>, rotulos?: { botao: string, assunto: string, fala: string, fechar: string } }>(), {
  textos: undefined,
  rotulos: () => ({ botao: tr('Notas'), assunto: tr('O que este slide mostra'), fala: tr('Fala do apresentador'), fechar: tr('Fechar') }),
})
const { currentSlideRoute, currentSlideNo, isPrintMode, isPresenter } = useNav()
// em português o painel começa fechado; nas versões traduzidas, aberto (o visitante pode fechar, e fica lembrado)
const aberto = ref(lingua() !== 'pt')
try { const s = localStorage.getItem('pontes-notas'); if (s !== null) aberto.value = s === '1' } catch { /* sem armazenamento */ }
// links para abrir a dupla de janelas na sala: apresentador e slides, da mesma versão, no slide atual
const baseUrl = () => `${location.origin}${location.pathname}${location.search}`
const linkApresentador = computed(() => `${baseUrl()}#/presenter/${currentSlideNo.value}`)
const linkSlides = computed(() => `${baseUrl()}#/${currentSlideNo.value}`)
watch(aberto, (v) => { try { localStorage.setItem('pontes-notas', v ? '1' : '0') } catch { /* sem armazenamento */ } })

const info = computed(() => (currentSlideRoute.value?.meta as any)?.slide)
const titulo = computed(() => {
  const fm = info.value?.frontmatter ?? {}
  return String(fm.titulo || fm.title || info.value?.title || '')
})
const explicacao = computed(() => {
  const t = (props.textos ?? TEXTOS[lingua()] ?? pt)[titulo.value] || ''
  return t.split(/\n\n+/).filter(Boolean)
})
const fala = computed(() => String(info.value?.noteHTML || ''))
const visivel = computed(() => !isPrintMode.value && !isPresenter.value)
// Painel aberto não cobre o slide: a classe no <html> encolhe a área do slide (o Slidev reescala sozinho) e o painel
// ocupa o resto: à direita em tela deitada, embaixo em tela em pé (celular).
watch(() => aberto.value && visivel.value, (v) => { document.documentElement.classList.toggle('notas-abertas', v) }, { immediate: true })
onBeforeUnmount(() => document.documentElement.classList.remove('notas-abertas'))

function tecla(e: KeyboardEvent) { if (e.key === 'Escape' && aberto.value) { aberto.value = false; e.stopPropagation() } }
onMounted(() => window.addEventListener('keydown', tecla, true))
onBeforeUnmount(() => window.removeEventListener('keydown', tecla, true))
</script>

<template>
  <Teleport to="body">
  <template v-if="visivel">
    <div class="barra-notas">
      <a :href="linkApresentador" target="_blank" rel="noopener">{{ tr('Apresentador') }}</a>
      <a :href="linkSlides" target="_blank" rel="noopener">{{ tr('Slides') }}</a>
      <button class="botao-notas" :aria-expanded="aberto" @click.stop="aberto = !aberto">☰ {{ rotulos.botao }}</button>
    </div>
    <aside v-if="aberto" class="painel-notas" @click.stop @keydown.stop @wheel.stop>
      <button class="fechar" :aria-label="rotulos.fechar" @click="aberto = false">×</button>
      <h2>{{ titulo }}</h2>
      <h3>{{ rotulos.assunto }}</h3>
      <p v-for="(par, i) in explicacao" :key="i">{{ par }}</p>
      <hr>
      <h3>{{ rotulos.fala }}</h3>
      <div class="fala" v-html="fala" />
    </aside>
  </template>
  </Teleport>
</template>

<style>
/* área do slide encolhe quando as notas estão abertas */
:root { --larg-notas: clamp(300px, 30vw, 520px); --alt-notas: calc(100vh - 56.25vw); }
html.notas-abertas #page-root { width: calc(100vw - var(--larg-notas)) !important; height: 100vh !important; }
@media (max-aspect-ratio: 1/1) {
  html.notas-abertas #page-root { width: 100vw !important; height: calc(100vh - var(--alt-notas)) !important; }
}
@media (min-aspect-ratio: 1/1) {
  html.notas-abertas .barra-notas { right: calc(var(--larg-notas) + 10px) !important; }
}
</style>

<style scoped>
.barra-notas { position: fixed; right: 10px; top: 8px; z-index: 63; display: flex; align-items: center; gap: 10px; }
.barra-notas a { font: 600 13px 'Source Sans 3', sans-serif; color: #8a929c; text-decoration: none; opacity: 0.8; }
.barra-notas a:hover { color: #1f2a37; text-decoration: underline; opacity: 1; }
.botao-notas { font: 600 15px 'Source Sans 3', sans-serif; padding: 4px 10px;
  background: rgba(255, 255, 255, 0.85); color: #1f2a37; border: 1px solid #c9ced6; border-radius: 4px; cursor: pointer; opacity: 0.75; }
.botao-notas:hover { opacity: 1; }
.painel-notas { position: fixed; top: 0; right: 0; bottom: 0; z-index: 62; width: var(--larg-notas); overflow-y: auto; background: #fff;
  color: #1f2a37; padding: 22px 26px 30px; border-left: 1px solid #d5d9df; font: 17px/1.5 'Source Sans 3', 'Segoe UI', sans-serif; }
.painel-notas h2 { font-size: 22px; margin: 0 30px 10px 0; line-height: 1.2; }
.painel-notas h3 { font-size: 14px; text-transform: uppercase; letter-spacing: 0.06em; color: #6b7280; margin: 14px 0 6px; }
.painel-notas p { margin: 0 0 10px; }
.painel-notas hr { border: 0; border-top: 2px solid #c9ced6; margin: 18px 0 6px; }
.painel-notas .fala :deep(p) { margin: 0 0 8px; }
.painel-notas .fechar { position: absolute; right: 12px; top: 10px; font-size: 26px; line-height: 1; border: 0; background: none; cursor: pointer; color: #6b7280; }

@media (max-aspect-ratio: 1/1) {
  .painel-notas { top: auto; left: 0; width: auto; height: var(--alt-notas); border-left: 0; border-top: 1px solid #d5d9df; padding: 16px 18px 24px; font-size: 16px; }
}
</style>
