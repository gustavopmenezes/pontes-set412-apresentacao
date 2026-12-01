# Apresentação final · SET 412 Pontes de Concreto · Perfil 4 / Seção E0

Apresentação de 01/12/2026 (terça-feira, aula das 13:20): no máximo 7 minutos, mais 3 de perguntas. Números da **revisão 3 da Entrega 4** (`entrega-4/rev3-desenhos`: arranjo simétrico, 18 Ø 25, estribos abertos e forma da viga). O estudo paramétrico e a cascata do aço foram feitos com a revisão 2 e estão rotulados assim. Tudo em Slidev. Nada daqui foi enviado ou publicado.

## Arquivos

| Arquivo | O que é |
|---|---|
| `apresentacao-final.pdf` | 25 páginas em 16:9: 12 slides falados e 13 de apoio. Estático: o 3D aparece parado e os cliques já aparecem abertos. |
| `apresentacao-final-COM-NOTAS.pdf` | **Para ensaiar.** Uma página A4 por slide: o slide em cima e, embaixo, quem fala, o tempo, a fala e a deixa. |
| `BRIEFING.pdf` / `BRIEFING.md` | Uma página para o grupo: quem fala o quê, números para saber de cor, o que mudou nas revisões 2 e 3, as 5 perguntas mais prováveis e o que fazer antes. |
| `DIRETRIZES.md` | O que o professor pede (atividade do Classroom e roteiro do trabalho) e em que slide está cada item. |
| `slides.md` | O deck. As falas estão nas notas do apresentador de cada slide. Slides de apoio têm `apoio: true`. |
| `ROTEIRO.md` | O que falar em cada slide, com tempo, divisão entre os três, deixas e cliques. Gerado das notas. |
| `PERGUNTAS.md` | Respostas para os 3 minutos de perguntas, com item e página do memorial. **Não entregar.** |
| `CONFERENCIA-NUMEROS.md` | Cada número do deck, do `PERGUNTAS.md` e do `BRIEFING.md` com a origem: página do pacote, conta refeita, `PRECOS.md`, estudo paramétrico ou hipótese da aula. Gerado. |
| `components/Ponte3D.vue`, `components/ponte3d/` | Modelo 3D (three.js do pacote local), com a geometria dos scripts da Entrega 1: capa com a obra em etapas e a água subindo e descendo, as duas vistas do slide 2 e a longarina do slide de custo. No PDF entram as imagens de `public/img/`. |
| `components/CapaArte.vue`, `components/capa/` | Capa artística: cena noturna com tráfego, feita pelo Codex (`components/capa/cena.js`, com o LEIA-ME dele) a partir da geometria do projeto. No PDF entra `public/img/capa-arte.png`. |
| `components/Abertura.vue`, `components/abertura/` | Abertura narrada em SVG, conduzida pelos cliques; no PDF mostra o passo dos pilares. |
| `components/Superficie.vue`, `components/superficie/` | Superfície 3D de custo do estudo paramétrico (`figuras-slide/superficie_dados.py` gera os dados). |
| `components/K.vue` | Fórmula em KaTeX dentro dos slides: `<K f="\ell_{0t}" />`. Nenhum símbolo fica como texto solto. |
| `dados/fadiga.json` | Fadiga das barras pelos dois caminhos da Aula 8, tirada do motor da Entrega 4 por `scripts/fadiga_dois_caminhos.py` (só leitura). |
| `figuras-slide/` | Geradores das figuras para slide (letra de 18 px), com `gerar_tudo.py`. Leem os motores das entregas e os arquivos do estudo, sem alterar nada lá. |
| `scripts/` | `gera_roteiro.py`, `confere_numeros.py`, `realoca_paginas.py`, `pdf_para_png.py`, `pdf_com_notas.py`, `gera_briefing.py` e `fadiga_dois_caminhos.py`. |
| `../custos/PRECOS.md` | Preços unitários com código, mês, regime e fonte oficial; abertura em material e mão de obra; BDI. Compartilhado com o memorial. |
| `../estudo-parametrico/` | Estudo de vão, altura, custo da ponte e aço no limite (`ESTUDO.md`, `resumo_numeros.md`, gráficos). Os slides 11, 17 e 18 usam números de lá; os gráficos do estudo não entraram, porque os rótulos ficam pequenos no slide. |

## Como abrir na sala

A animação do 3D, as transições, os dois cliques e os realces com o mouse só existem no deck ao vivo. No notebook do Gustavo (PowerShell):

```powershell
Set-Location C:\Users\gpm\Downloads\Puentes\apresentacao-final
pnpm dev
```

Abra `http://localhost:3046` e aperte `f` para tela cheia. O modo apresentador, com as notas e o cronômetro, fica em `http://localhost:3046/#/presenter/1`. O deck roda localmente. No computador da sala também dá para apresentar com `apresentacao-final.pdf`.

## Como ensaiar

No modo apresentador, abra **Ensaio com áudio** e escolha a apresentação completa ou a parte de Fabio, João Victor ou Gustavo. A narração sintética acompanha as notas, passa os slides e aciona os cliques marcados no roteiro. O ensaio completo termina em **6:39** e abre a simulação de perguntas. Tente responder antes de revelar a resposta e consulte o slide de apoio quando aparecer.

Para abrir a versão compartilhável no Windows de 64 bits, extraia todo o ZIP e clique em `Abrir Pontes.cmd`. Mantenha a janela aberta enquanto usa o Slidev.

Se a fala ou os cliques mudarem, regenere o áudio com `python -B -X utf8 scripts/gera_audio_ensaio.py CAMINHO_DO_MODELO_ONNX`, usando Piper e FFmpeg. Depois execute o build e gere o ZIP com `scripts/empacota_slidev.py`.

## Como gerar de novo

```powershell
Set-Location C:\Users\gpm\Downloads\Puentes\apresentacao-final
pnpm roteiro      # ROTEIRO.md a partir das notas; acusa se passar de 7:00 ou se a folga sair de 10 a 30 s
pnpm conferir     # números contra o pacote, o PRECOS.md, o estudo e as contas; deve terminar com SEM DIVERGENCIAS
pnpm export       # apresentacao-final.pdf, pelo Edge
pnpm notas        # apresentacao-final-COM-NOTAS.pdf
pnpm briefing     # BRIEFING.pdf; falha se passar de uma página ou se os tempos não baterem com o slides.md
python -B -X utf8 scripts\pdf_para_png.py     # PNG de cada slide em _conferencia\, para olhar
```

O `pnpm export` às vezes falha na primeira vez depois de uma edição (TimeoutError). Rode de novo. Se o pacote da Entrega 4 for gerado outra vez, rode `python -B -X utf8 scripts\realoca_paginas.py` e depois `pnpm conferir`, e reconfira à mão as páginas citadas no `PERGUNTAS.md` a partir da 79. Se o estudo paramétrico ou o `PRECOS.md` mudarem, o `pnpm conferir` acusa o valor que deixou de existir lá.

## Regras do deck (pedidas pelo Gustavo)

1. **Todo número falado está escrito no slide.** O `pnpm conferir` confere slide a slide e acusa o número da nota que não aparece no slide (aceita o arredondamento: a fala diz 7.282 e o slide traz 7.281,9).
2. **Nada abaixo de 18 px no texto dos slides** (o slide tem 980 px de largura lógica, o que equivale a 18 pt num slide 16:9). Vale para títulos, legendas, tabelas, listas e rodapé. Dentro das figuras copiadas dos memoriais e do estudo os rótulos são menores: ver "O que não foi verificado".
3. **Nenhum slide pode passar da borda.** Se o conteúdo não couber, corta-se texto ou divide-se o slide; não se diminui a letra.
4. Símbolos só em fórmula (KaTeX), sem travessão, português do Brasil.

## Estado em 19/11/2026

- Roteiro: 6:39 previstos, com 21 s de folga para os 7:00; 6:24 pela contagem das palavras (140 por minuto); a diferença é o tempo das animações da abertura e da vista explodida. Fabio 2:31, João Victor 2:12, Gustavo 1:56.
- Conferência dos números: sem divergências (o pacote, o sha256 e a hora conferidos estão no `CONFERENCIA-NUMEROS.md`).
- Todos os slides foram olhados no PDF renderizado e medidos no navegador quanto a transbordamento.

## Slides

| Nº | Item | O que tem |
|---|---|---|
| 1 | Capa | Tela escura com a ponte de noite, em uso (carros, caminhões e ônibus), cena 3D feita pelo Codex a partir da geometria do projeto |
| 2 | 1 · Dados do problema | Abertura narrada, um passo por clique (6 cliques): seção E0, eixo de simetria, perfil se desenhando, água oscilando entre 4,65 e 8,87 m, cotas, pilares equidistantes; no último passo, a ponte em 3D com as peças em destaque |
| 3 | 2 · Seção e sistema | Vista explodida de um tramo, com chamada em cada camada e nas longarinas L1 a L6, e os porquês |
| 4 | 3 · Método construtivo | As nove etapas do memorial e quatro imagens da obra em 3D |
| 5 | 4 · Trem-tipo e envoltórias | Trem-tipo, impacto e as duas envoltórias |
| 6 | 5 · Verificações | Uma linha por verificação, com fórmula, valor, limite e folga |
| 7 e 8 | 6 · Detalhamento | Forma da viga cotada (corte A-A e elevação); armação corrigida: cortes A-A, B-B e C-C e o detalhe do N7 em J e do N8 pela mísula (os dois com o João Victor) |
| 9 | 7 · Taxas | 189,4 kg/m³, 0,634 m e 57,0 kg/m² |
| 10 | 7 · Custo | Custo direto de uma longarina, material e mão de obra, preço com BDI do DNIT e a faixa com o TCU, a longarina em 3D |
| 11 | 8 · Análise crítica (1 de 2) | "A solução adotada poderia ser melhor?": superfície 3D de custo por vão e altura, girável, com a região inviável e o ponto adotado |
| 12 | 8 · Análise crítica (2 de 2) | O aço no limite em cascata e a conclusão |
| 13 a 25 | Apoio | Custo por m² em parcelas (por que 23 m), índice, verificações completas, fadiga, por que pré-moldada, corte e seção cotados, neoprene, degraus do aço, alternativas, mapa vão por altura, custo da ponte, etapas em 3D, escalonamento e emendas |

## O que o grupo precisa decidir

1. **Qual versão é entregue.** O deck segue a revisão 3 (desenhos corrigidos). Os arquivos do deck da revisão 1 estão em `Puentes/apresentacao-final-rev1-backup-20261118`.
2. **BDI.** Decidido em 19/11/2026: o principal é o do DNIT para obras de arte especiais, 30,04% (R$ 62.386 por longarina na revisão 3), igual ao do estudo paramétrico e do `PRECOS.md`; ao lado aparece a faixa com a média de 20,97% do acórdão do TCU (R$ 54.967). O porte médio da tabela do DNIT foi escolha nossa.
3. **Quem fala o quê.** Para trocar, mude `quem:` no frontmatter e rode `pnpm roteiro`, `pnpm notas` e `pnpm briefing`.
4. **Aparelho de neoprene.** O complemento mostra a compressão em 10,94 MPa para um limite de 11 MPa, com hipóteses da aula. Decidam se vale mencionar na fala.
5. **Taxa de armadura do slide 6.** O valor de 0,71% foi calculado para o slide (88,36 ÷ 12.408 cm²).
6. **Altura útil na força cortante.** Com a recomendação prática de 0,9h os estribos junto de P2 deixariam de atender por pouco (`PERGUNTAS.md`, item 5).
7. **Ensaio.** Ler em voz alta com cronômetro, com as duas trocas e os dois cliques, e testar o deck no notebook e o PDF no computador da sala.

## O que não foi verificado

- **Figuras para slide.** As figuras dos memoriais foram trocadas por versões para slide, com letra de 18 px na largura em que aparecem: as de matplotlib (seções, apoio, escalonamento, estribos, envoltórias, trem-tipo, cascata, custo por vão, mapa) saem de `figuras-slide\gerar_tudo.py`, com os números dos motores das entregas e do estudo; o corte longitudinal, a seção e as quatro etapas da obra saem do modelo 3D. São versões simplificadas, com menos rótulos que as do memorial, e não foram conferidas rótulo a rótulo contra ele: só olhadas. Se mudar a largura de uma figura no slide, a letra muda junto.
- **3D.** Testado no Edge sem placa de vídeo (renderização por software). Não foi medida a fluidez num notebook com GPU, nem o funcionamento com a rede desligada. São esquemáticos: comprimento das estacas, perfil da barreira, largura do terreno e o lançamento das vigas (a treliça não está modelada).
- **BDI.** O acórdão do TCU foi lido numa cópia do dispositivo; não foi confirmado na fonte que ponte se enquadra em "construção de rodovias e ferrovias".
- **Neoprene.** A espessura de elastômero é hipótese; as verificações completas do aparelho fretado não foram feitas.
- **Estudo paramétrico e memorial em movimento.** Os dois foram regerados várias vezes em 19/11/2026. Os números dos slides batem com a versão conferida por último; se mudarem de novo, o `pnpm conferir` acusa.
- **Faixa usual de taxa de aço:** não há no material da disciplina. A comparação usa o Viaduto 1 e, no memorial, as equipes anteriores.

## Correções de 30/11 (nota 80 da Entrega 4)

Aplicadas as correções da `_revisao-final/REVISAO-FINAL.md` que não dependem de desenho novo (bases das taxas, CIA 1,0 só como hipótese, custo direto sem BDI no slide 11, fecho do slide 12). Com a revisão 3 pronta (`..\entrega-4\rev3-desenhos`), os slides 7 e 8 passaram a mostrar a forma cotada e a armação corrigida, com figuras desenhadas pelo motor da revisão 3 (`figuras-slide/figs_slide_e4.py`), e todos os números de aço e custo foram trocados. O conferidor aponta para o pacote da revisão 3 (91 páginas). O escalonamento foi para o último slide de apoio.

## Arremates de 30/11 (noite)

- Slide 11: frase "vão maior: viga mais cara, mas menos pilares", eixos da superfície com unidade, o vão de 46 m incluído (todas as divisões de 92 m do estudo) e a fala explicando por que o custo por m² cai até 23 m.
- Slide 13 (apoio, logo depois do fecho): custo por m² em parcelas (superestrutura, montagem, infraestrutura) pelo vão, e pela altura em três vãos (`figuras-slide/figs_slide_estudo.py`, `fig_parcelas`). Saiu o antigo apoio "Como o vão afeta o custo".
- BRIEFING com página 2: o que o professor comentou em cada entrega e as respostas; as mesmas perguntas no PERGUNTAS.md (seção 11).
- `GUIA-GUSTAVO-TODAS-AS-PARTES.pdf` (`scripts/gera_guia.py`): os 12 slides falados, com fala, números de cor, perguntas e o plano B de divisão.


## Rodada de 30/11 para 01/12 (madrugada)

- Slide 4 agora é "obra e cargas": a obra se monta em laço no 3D, com a carga de cada etapa, e a tabela das cargas da longarina parcela a parcela (E2, p. 22 a 26), com 3 cliques. As imagens antigas das etapas saíram do slide.
- Slide 3: tráfego depois de remontar (rodas girando, fumaça discreta) e o TB-450 sobre a laje, com rótulo; rótulos "capa de concreto" e "capa asfáltica".
- Slides 7 e 10: `components/VigaArmada.vue`, a gaiola de armadura, o concreto enchendo a seção e, no 7, a fôrma metálica e a desforma; no 10, a câmera recua até a viga inteira, com as cotas.
- Slide 13: encerramento "Obrigado" (`layouts/obrigado.vue`), a ponte vista da margem, com o dia e a noite passando e o tráfego nos dois sentidos (cena da capa com `ciclo` e `camera: 'margem'`).
- Slide 2: aterros de acesso no perfil. Nos slides, nenhuma menção a revisão ou entrega; o estudo paramétrico aparece como "estudo paramétrico".
