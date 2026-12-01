<script setup lang="ts">
// Capa artística: a ponte de noite, com tráfego (cena feita pelo Codex em components/capa/cena.js, a partir da
// mesma geometria do modelo técnico). No PDF e nas miniaturas entra a imagem estática public/img/capa-arte.png,
// gerada pela própria cena (captura em t = 12 s). O WebGL só existe com o slide ativo.
import { LEVE } from './leve'
import { computed, onBeforeUnmount, onMounted, ref, watch } from 'vue'
import { useIsSlideActive, useNav, useSlideContext } from '@slidev/client'
// @ts-ignore módulo JS sem tipos
import { criaCapa } from './capa/cena.js'

const props = withDefaults(defineProps<{ opcoes?: Record<string, unknown>, imagem?: string, alt?: string }>(), {
  opcoes: () => ({}), imagem: 'img/capa-arte.png', alt: 'A ponte de noite, com carros e caminhões passando',
})
const { isPrintMode } = useNav()
const { $renderContext } = useSlideContext()
const ativo = useIsSlideActive()
const estatico = computed(() => isPrintMode.value || !['slide', 'presenter'].includes($renderContext.value))
const imagem = `${import.meta.env.BASE_URL}${props.imagem}`

const caixa = ref<HTMLDivElement>()
const pronto = ref(false)
let capa: any

function liga() {
  if (capa || estatico.value || !ativo.value || !caixa.value) return
  try {
    capa = criaCapa(caixa.value, { t: 12, ...props.opcoes, ...(LEVE ? { pixelRatio: 0.5, veiculos: 14 } : {}) })
    capa.iniciar()
    ;(window as any).__capaArte = capa
    pronto.value = true
  }
  catch (e) {
    console.warn('capa 3D indisponível; fica a imagem', e)
    capa = undefined
  }
}

function desliga() {
  if (!capa) return
  capa.parar()
  capa.descartar()
  capa = undefined
  pronto.value = false
}

onMounted(() => requestAnimationFrame(liga))
onBeforeUnmount(desliga)
watch(ativo, v => (v ? requestAnimationFrame(liga) : desliga()))
watch(estatico, v => (v ? desliga() : requestAnimationFrame(liga)))
</script>

<template>
  <div class="capa-arte">
    <img v-if="!pronto" :src="imagem" :alt="alt">
    <div ref="caixa" class="capa-arte-gl" :class="{ visivel: pronto }" />
  </div>
</template>

<style scoped>
.capa-arte { position: absolute; inset: 0; overflow: hidden; background: #0b1018; }
.capa-arte img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
.capa-arte-gl { position: absolute; inset: 0; opacity: 0; transition: opacity 0.6s ease; }
.capa-arte-gl.visivel { opacity: 1; }
</style>
