<script setup>
import { onBeforeUnmount, onMounted } from 'vue'
import { useNav } from '@slidev/client'
import Ensaio from './components/Ensaio.vue'
import PainelNotas from './components/PainelNotas.vue'
import Linguas from './components/Linguas.vue'
import { LEVE, alternaLeve } from './components/leve'

const { isPresenter, isPrintMode } = useNav()
// tecla L: liga ou desliga o modo leve (3D com menos pixels, para computador sem placa de vídeo)
function tecla(e) {
  if ((e.key === 'l' || e.key === 'L') && !e.ctrlKey && !e.metaKey && !e.altKey && !(e.target instanceof HTMLInputElement)) alternaLeve()
}
onMounted(() => window.addEventListener('keydown', tecla))
onBeforeUnmount(() => window.removeEventListener('keydown', tecla))
</script>

<template>
  <Ensaio v-if="isPresenter && !isPrintMode" />
  <PainelNotas />
  <Linguas />
  <div v-if="LEVE && !isPrintMode" class="aviso-leve">modo leve</div>
</template>

<style scoped>
.aviso-leve { position: fixed; right: 12px; top: 66px; z-index: 60; font: 13px 'Source Sans 3', sans-serif; color: #8a929c; }
</style>
