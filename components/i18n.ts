// Línguas do deck. O português é o padrão (raiz do site); as outras versões são construídas de slides.<língua>.md
// (en, es, fr, ru), com htmlAttrs.lang e base /<língua>/. Os textos que os componentes desenham (SVG, 3D, cartões)
// são traduzidos em tempo de execução pelo dicionário components/i18n/<língua>.json (chave: o texto exato em português).
import en from './i18n/en.json'
import es from './i18n/es.json'
import fr from './i18n/fr.json'
import ru from './i18n/ru.json'

export const LINGUAS = ['pt', 'en', 'es', 'fr', 'ru'] as const
export type Lingua = typeof LINGUAS[number]
/** Versões já publicadas (o seletor só mostra estas). */
export const PUBLICADAS: readonly string[] = String(import.meta.env.VITE_LINGUAS || 'pt').split(',').map(s => s.trim()).filter(Boolean)
const DIC: Record<string, Record<string, string>> = { en, es, fr, ru }

export function lingua(): Lingua {
  if (typeof document === 'undefined') return 'pt'
  const l = (document.documentElement.lang || 'pt').slice(0, 2).toLowerCase()
  return (LINGUAS as readonly string[]).includes(l) ? l as Lingua : 'pt'
}

/** Tradução de um texto exato em português (sem tradução, devolve o próprio texto). */
export function tr(pt: string): string {
  const l = lingua()
  if (l === 'pt') return pt
  return DIC[l]?.[pt] ?? DIC[l]?.[pt.trim()] ?? pt
}

/** Troca os nós de texto de uma árvore pelo dicionário da língua (para os componentes que desenham texto). */
export function traduzArvore(raiz: Node) {
  const l = lingua()
  if (l === 'pt') return
  const d = DIC[l]
  const w = document.createTreeWalker(raiz, NodeFilter.SHOW_TEXT)
  const trocas: [Text, string][] = []
  while (w.nextNode()) {
    const n = w.currentNode as Text
    const s = n.textContent ?? ''
    const k = s.replace(/\s+/g, ' ').trim()
    if (k.length < 2) continue
    const t = d[k]
    if (t && t !== k) trocas.push([n, s.replace(k, t)])
  }
  for (const [n, s] of trocas) n.textContent = s
}

/** Raiz do site (o base sem o /<língua>/ das versões traduzidas): os PDFs ficam só na raiz. */
export function raizSite(): string {
  const base = import.meta.env.BASE_URL
  const l = lingua()
  return l === 'pt' ? base : base.replace(new RegExp(`${l}/?$`), '')
}
