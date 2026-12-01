<script setup lang="ts">
import { useSlideContext } from '@slidev/client'

const { $frontmatter: frontmatter } = useSlideContext()
// Capa escura: a cena ocupa o slide inteiro e o texto vai por cima, no terço de baixo.
// Frontmatter: olho e titulo (como no layout padrao); quem e tempo servem ao roteiro.
</script>

<template>
  <div class="slidev-layout capa">
    <CapaArte :opcoes="{ hora: 20.4 }" />
    <div class="capa-texto">
      <div v-if="frontmatter.olho" class="olho">{{ frontmatter.olho }}</div>
      <h1 v-if="frontmatter.titulo">{{ frontmatter.titulo }}</h1>
      <slot />
    </div>
  </div>
</template>

<style scoped>
.capa { position: relative; width: 100%; height: 100%; overflow: hidden; background: #0b1018; color: #eef2f6;
  font-family: 'Source Sans 3', 'Segoe UI', Arial, sans-serif; }
.capa-texto { position: absolute; left: 34px; right: 34px; bottom: 26px;
  background: linear-gradient(to top, rgba(8, 12, 18, 0.82), rgba(8, 12, 18, 0.55) 70%, rgba(8, 12, 18, 0));
  padding: 26px 18px 12px; margin: 0 -18px; }
.olho { font-size: 18px; font-weight: 600; letter-spacing: 0.06em; text-transform: uppercase; color: #b8c4d2; }
h1 { font-size: 34px; line-height: 1.12; font-weight: 700; margin: 4px 0 10px; color: #ffffff; }
</style>
