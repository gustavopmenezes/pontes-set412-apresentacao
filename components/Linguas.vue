<script setup lang="ts">
// Seletor de língua discreto (PT · EN · ES · FR · RU) e tradução em tempo de execução dos textos dos componentes
// nas versões que não são em português. Escondido no PDF e no modo apresentador.
import { computed, onBeforeUnmount, onMounted } from 'vue'
import { useNav } from '@slidev/client'
import { PUBLICADAS, lingua, traduzArvore } from './i18n'

const { isPrintMode, isPresenter, currentSlideNo } = useNav()
const atual = lingua()
// raiz do site: o base desta versão sem o /<língua>/ do fim
const base = import.meta.env.BASE_URL
const raiz = atual === 'pt' ? base : base.replace(new RegExp(`${atual}/?$`), '')
const destino = (l: string) => computed(() => `${raiz}${l === 'pt' ? '' : `${l}/`}${location.search}#/${currentSlideNo.value}`)
const links = PUBLICADAS.map(l => ({ l, href: destino(l) }))

let obs: MutationObserver | undefined
let pendente = 0
onMounted(() => {
  if (atual === 'pt') return
  traduzArvore(document.body)
  obs = new MutationObserver(() => {
    if (pendente) return
    pendente = requestAnimationFrame(() => { pendente = 0; traduzArvore(document.body) })
  })
  obs.observe(document.body, { subtree: true, childList: true, characterData: true })
})
onBeforeUnmount(() => { obs?.disconnect(); if (pendente) cancelAnimationFrame(pendente) })
</script>

<template>
  <nav v-if="!isPrintMode && !isPresenter && links.length > 1 && atual !== 'pt'" class="linguas" aria-label="Língua · Language">
    <template v-for="(x, i) in links" :key="x.l">
      <span v-if="i" class="sep">·</span>
      <a :href="x.href.value" :class="{ on: x.l === atual }" :hreflang="x.l">{{ x.l.toUpperCase() }}</a>
    </template>
  </nav>
</template>

<style scoped>
.linguas { position: fixed; right: 14px; top: 46px; z-index: 60; font: 600 13px 'Source Sans 3', sans-serif; color: #8a929c; opacity: 0.8; }
.linguas a { color: #8a929c; text-decoration: none; padding: 0 1px; }
.linguas a.on { color: #1f2a37; }
.linguas a:hover { color: #1f2a37; text-decoration: underline; }
.sep { padding: 0 3px; }
</style>
