<script setup lang="ts">
// Encerramento: a ponte em uso, com os dias passando em ciclo acelerado (30 s por dia, começa no nascer do sol) e o tráfego nos dois sentidos, vista da margem
// na altura do olho (components/capa/cena.js com ciclo e camera: 'margem'). No PDF, o quadro de fim de tarde
// public/img/obrigado.png. Texto mínimo: o agradecimento e os nomes (no slot).
</script>

<template>
  <div class="slidev-layout obrigado">
    <CapaArte :opcoes="{ ciclo: true, camera: 'margem', periodoCiclo: 30, t: 17.5, veiculos: 48 }" imagem="img/obrigado.png"
      alt="A ponte no fim de tarde, vista da margem, com carros passando nos dois sentidos" />
    <div class="obrigado-texto"><slot /></div>
  </div>
</template>

<style scoped>
.obrigado { position: relative; width: 100%; height: 100%; overflow: hidden; background: #0b1018; color: #fff;
  font-family: 'Source Sans 3', 'Segoe UI', Arial, sans-serif; }
.obrigado-texto { position: absolute; left: 34px; right: 34px; bottom: 26px; padding: 26px 18px 14px; margin: 0 -18px;
  background: linear-gradient(to top, rgba(8, 12, 18, 0.78), rgba(8, 12, 18, 0.45) 70%, rgba(8, 12, 18, 0)); }
</style>
