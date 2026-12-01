<script setup lang="ts">
// Fórmula em KaTeX dentro dos blocos HTML dos slides (onde o $...$ do markdown não é lido).
// Uso: <K f="\ell_{0t}" />. A vírgula decimal é escrita como {,} para não abrir espaço.
import { computed } from 'vue'
import katex from 'katex'

const props = defineProps<{ f: string }>()
const html = computed(() => katex.renderToString(props.f, { throwOnError: true, output: 'html', strict: 'ignore' }))
</script>

<template>
  <span class="k" v-html="html" />
</template>
