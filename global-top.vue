<script setup>
import { useNav } from '@slidev/client'
import Ensaio from './components/Ensaio.vue'

const { isPresenter, isPrintMode } = useNav()
</script>

<template>
  <Ensaio v-if="isPresenter && !isPrintMode" />
</template>
