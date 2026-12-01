// Modo leve para computadores sem placa de vídeo (renderização por software): menos pixels no 3D e menos veículos.
// Liga com ?leve=1 no endereço (antes do #) ou com a tecla L (alterna e recarrega); fica lembrado no navegador.
function lido(): boolean {
  try {
    const q = new URLSearchParams(location.search).get('leve')
    if (q === '1') localStorage.setItem('pontes-leve', '1')
    if (q === '0') localStorage.removeItem('pontes-leve')
    return localStorage.getItem('pontes-leve') === '1'
  }
  catch { return /[?&]leve=1/.test(location.search) }
}
export const LEVE = typeof window !== 'undefined' && lido()
/** Teto de pixels por pixel lógico no modo leve. */
export const DPR_LEVE = 0.6
export function alternaLeve() {
  try { if (LEVE) localStorage.removeItem('pontes-leve'); else localStorage.setItem('pontes-leve', '1') } catch { /* sem armazenamento */ }
  const u = new URL(location.href)
  u.searchParams.set('leve', LEVE ? '0' : '1')
  location.href = u.toString()
}
