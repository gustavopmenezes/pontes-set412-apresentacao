// O minificador de CSS (lightningcss) do Vite 8 tropeça numa regra de bloco de código do próprio
// Slidev 53 e derruba o build. O CSS sai sem minificar; o resto do build não muda.
//
// Prévia animada do link (Telegram e outros que leem og:video): og.mp4 curto da capa em laço, sem tirar o og:image
// (og.jpg), que o WhatsApp usa. O endereço sai do --base do build (pt na raiz, as outras línguas em /<llíngua>/).
const SITE = 'https://gustavopmenezes.github.io'

export default {
  build: {
    cssMinify: false,
  },
  plugins: [
    {
      name: 'og-video',
      transformIndexHtml: {
        order: 'post',
        handler(html: string, ctx: { server?: unknown }) {
          const base = (globalThis as any).__ogBase ?? process.env.OG_BASE ?? '/pontes-set412-apresentacao/'
          const url = `${SITE}${base}og.mp4`
          const tags = [
            `<meta property="og:video" content="${url}">`,
            `<meta property="og:video:secure_url" content="${url}">`,
            `<meta property="og:video:type" content="video/mp4">`,
            `<meta property="og:video:width" content="1200">`,
            `<meta property="og:video:height" content="630">`,
          ].join('\n    ')
          return ctx.server ? html : html.replace('</head>', `    ${tags}\n  </head>`)
        },
      },
    },
  ],
}
