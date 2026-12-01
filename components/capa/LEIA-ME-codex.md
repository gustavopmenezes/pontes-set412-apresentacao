Cena de abertura 16:9, sem texto, feita com o three.js local. Reproduz os quatro vãos de 23 m, tabuleiros espelhados, caimento de 2%, longarinas I, transversinas, lajes, barreiras, apoios, pilares, travessas, fundações, encontros e aterros a partir de `geometria.json`.

Carros, caminhões e ônibus circulam nas três faixas de cada sentido, pela direita, com acostamentos livres. Cada faixa mantém a ordem dos veículos e um intervalo livre mínimo de aproximadamente 1,2 s. O retorno ocorre longe do enquadramento. Há céu de crepúsculo, névoa, concreto frio, faróis com halos, lanternas, fachos discretos sobre o asfalto e dois córregos na cota fixa 4,65 m. O terço inferior fica escuro para receber o título em HTML.

Para abrir, execute `python -m http.server 8099` nesta pasta e visite `http://localhost:8099/teste.html`. `teste.html?captura` mostra a imagem produzida por `captura(2400, 1350, { t: 12 })`; `capa-arte.png` contém esse PNG original, sem edição. As bibliotecas, shaders e texturas são locais ou gerados em memória.

```js
import { criaCapa } from './cena.js';
const capa = criaCapa(container, {
  hora: 18.75,             // 18 = crepúsculo; 21 = noite; apenas iluminação
  veiculos: 54,            // total no circuito; 0 a 60
  velocidadeCamera: 1,    // multiplicador; 0 fixa a câmera
  velocidadeTrafego: 1,   // multiplicador; 0 para o tráfego
  pixelRatio: 1.25,       // teto absoluto de 1,5
  t: 0,                  // tempo inicial do laço, em segundos
});
capa.iniciar();           // entrar no slide
capa.parar();             // sair do slide; preserva o tempo
const png = await capa.captura(2400, 1350, { t: 12 });
capa.descartar();         // desmontar o componente
```

Mantenha o importmap de `teste.html` no documento anfitrião. O container precisa ter largura e altura definidas. `ResizeObserver` acompanha seu tamanho; `redimensionar()` também pode ser chamado após mudar a escala CSS do Slidev. `captura()` aguarda a geometria e funciona parada ou animada, restaurando o tamanho e o estado anterior. Falhas de carregamento rejeitam a captura e disparam `capaerro` no container.

Verificação: servidor HTTP local e Edge headless instalado, com ANGLE/SwiftShader. PNG 2400 × 1350 conferido visualmente; capturas repetidas no mesmo `t` idênticas byte a byte; movimento conferido em quadros separados por 2 s e no laço real; modo `?captura`, pausa/retomada, resize, captura durante animação, argumentos inválidos, descarte antecipado e `forceContextLoss()` verificados. Zero erros e avisos no console. Evidências e métricas em `verificacao/resultado.json` e nos PNGs dessa pasta. `python verificar.py` repete a verificação usando Playwright e Pillow já disponíveis neste ambiente, sem instalar nada.

Limitações: não foi possível medir 60 fps em uma GPU integrada real. O render usa instâncias, lotes mesclados e uma única sombra estática de 1024 px; não há bloom nem sombras dinâmicas de veículos. Reflexos e luz projetada dos faróis são aproximações leves. Estacas de 6 m e perfil New Jersey são esquemáticos como na referência; taludes laterais e paisagem fora da seção medida são interpretação artística. A água só ondula visualmente, sem variar de nível. A identidade de pixels é garantida no mesmo contexto de renderização; GPUs diferentes podem variar a rasterização.
