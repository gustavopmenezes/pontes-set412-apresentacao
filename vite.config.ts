// O minificador de CSS (lightningcss) do Vite 8 tropeça numa regra de bloco de código do próprio
// Slidev 53 e derruba o build. O CSS sai sem minificar; o resto do build não muda.
export default {
  build: {
    cssMinify: false,
  },
}
