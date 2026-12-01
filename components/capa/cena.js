import * as THREE from 'three';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';
import GEOMETRIA_JSON from '../ponte3d/geometria.json';

// Metros; X = estaca, Y = cota, Z = transversal. Nenhuma dimensão estrutural
// é deduzida da imagem: todas vêm do mesmo JSON do modelo técnico.
// No deck, a geometria vem do mesmo JSON do modelo técnico (components/ponte3d/geometria.json).
const TAU = Math.PI * 2;
const clamp = (x, a, b) => Math.max(a, Math.min(b, x));
const smooth = (a, b, x) => { const u = clamp((x - a) / (b - a), 0, 1); return u * u * (3 - 2 * u); };
const mod = (x, n) => ((x % n) + n) % n;
const V = (x, y, z) => new THREE.Vector3(x, y, z);

function aleatorio(seed) {
  return () => {
    seed |= 0; seed = seed + 0x6D2B79F5 | 0;
    let a = Math.imul(seed ^ seed >>> 15, 1 | seed);
    a = a + Math.imul(a ^ a >>> 7, 61 | a) ^ a;
    return ((a ^ a >>> 14) >>> 0) / 4294967296;
  };
}

function prismaX(pontos, comprimento) {
  const forma = new THREE.Shape(pontos.map(([z, y]) => new THREE.Vector2(-z, y)));
  const g = new THREE.ExtrudeGeometry(forma, { depth: comprimento, bevelEnabled: false, curveSegments: 1 });
  return g.rotateY(Math.PI / 2);
}

function prismaZ(pontos, largura) {
  const forma = new THREE.Shape(pontos.map(([x, y]) => new THREE.Vector2(x, y)));
  return new THREE.ExtrudeGeometry(forma, { depth: largura, bevelEnabled: false, curveSegments: 1 }).translate(0, 0, -largura / 2);
}

function malhaTriangulos(vertices, cores) {
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(vertices, 3));
  if (cores) g.setAttribute('color', new THREE.Float32BufferAttribute(cores, 3));
  g.computeVertexNormals();
  return g;
}

/**
 * Cena offline. A construção começa imediatamente; captura() aguarda o JSON.
 * iniciar/parar são idempotentes. O relógio só avança enquanto iniciada.
 * hora: 18 (crepúsculo) a 21 (noite); veiculos: 0..60;
 * ciclo: true faz o dia e a noite passarem (periodoCiclo s por dia; a hora inicial vem de t);
 * camera: 'margem' põe a câmera na altura do olho, na margem, andando devagar ao longo da ponte.
 * velocidadeCamera / velocidadeTrafego: multiplicadores, inclusive zero.
 */
export function criaCapa(container, opcoes = {}) {
  if (!container || typeof container.appendChild !== 'function') throw new TypeError('Informe um container DOM.');
  const opts = {
    hora: 18.75, veiculos: 54, velocidadeCamera: 1, velocidadeTrafego: 1,
    pixelRatio: 1.25, t: 0, ciclo: false, periodoCiclo: 80, camera: 'capa', ...opcoes,
  };
  const noite = smooth(18, 21, Number(opts.hora));
  const cena = new THREE.Scene();
  const nevoa = new THREE.Color().setRGB(0.048, 0.069, 0.097).lerp(new THREE.Color(0x111e30), noite);
  cena.fog = new THREE.FogExp2(nevoa, 0.0039);
  const camera = new THREE.PerspectiveCamera(31, 16 / 9, 0.5, 1300);
  const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: false, powerPreference: 'low-power' });
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.12 - noite * 0.12;
  // Uma única sombra de 1024 px, calculada na construção e depois congelada.
  // Veículos não entram no mapa; o contato deles usa elipses instanciadas.
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  renderer.setClearColor(nevoa, 1);
  renderer.autoClear = false;
  renderer.info.autoReset = false;
  const canvas = renderer.domElement;
  canvas.style.cssText = 'display:block;width:100%;height:100%;';
  canvas.setAttribute('aria-label', 'Ponte rodoviária de quatro vãos ao anoitecer, com tráfego nos dois sentidos');
  container.appendChild(canvas);

  const geometrias = new Set();
  const materiais = new Set();
  const texturas = new Set();
  const instancias = new Set();
  const geo = g => { geometrias.add(g); return g; };
  const mat = m => { materiais.add(m); return m; };
  const tex = t => { texturas.add(t); return t; };
  const padrao = (cor, extra = {}) => mat(new THREE.MeshStandardMaterial({ color: cor, roughness: 0.87, metalness: 0.03, ...extra }));
  const concreto = padrao(0x657487);
  const vigasMat = padrao(0x738195);
  const bordasMat = padrao(0x96a2af);
  const fundacao = padrao(0x4d5a67);
  const neoprene = padrao(0x101820);
  const marcaMat = padrao(0xc4c9c8, { roughness: 1 });
  const asfalto = padrao(0x222d3a, { roughness: 0.93 });
  // Microvariação analítica, sem textura externa, discreta mesmo em 2400 px.
  asfalto.onBeforeCompile = shader => {
    shader.vertexShader = 'varying vec3 vMundo;\n' + shader.vertexShader;
    shader.vertexShader = shader.vertexShader.replace('#include <worldpos_vertex>', '#include <worldpos_vertex>\nvMundo = (modelMatrix * vec4(transformed, 1.0)).xyz;');
    shader.fragmentShader = 'varying vec3 vMundo;\n' + shader.fragmentShader;
    shader.fragmentShader = shader.fragmentShader.replace('#include <color_fragment>', '#include <color_fragment>\nfloat grao = fract(sin(dot(floor(vMundo.xz * 24.0), vec2(127.1,311.7))) * 43758.5453);\ndiffuseColor.rgb *= 0.92 + 0.16 * grao;');
  };
  // Oclusão estática aproximada: contato do tabuleiro com as travessas e
  // proteção da face inferior. A iluminação continua vindo apenas do céu.
  for (const m of [concreto, vigasMat, bordasMat, fundacao]) {
    m.onBeforeCompile = shader => {
      shader.vertexShader = 'varying vec3 vConcreto;\n' + shader.vertexShader;
      shader.vertexShader = shader.vertexShader.replace('#include <worldpos_vertex>', `#include <worldpos_vertex>
        vec4 pConcreto=vec4(transformed,1.);
        #ifdef USE_INSTANCING
          pConcreto=instanceMatrix*pConcreto;
        #endif
        vConcreto=(modelMatrix*pConcreto).xyz;`);
      shader.fragmentShader = 'varying vec3 vConcreto;\n' + shader.fragmentShader;
      shader.fragmentShader = shader.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
        float junta=exp(-pow(mod(vConcreto.x+11.5,23.)-11.5,2.)/1.8);
        float sobLaje=smoothstep(11.5,13.6,vConcreto.y)*(1.-smoothstep(13.7,14.0,vConcreto.y));
        float granulo=fract(sin(dot(floor(vConcreto*38.),vec3(127.1,311.7,74.7)))*43758.5453);
        diffuseColor.rgb*=(.95+.09*granulo)*(1.-sobLaje*.16-junta*sobLaje*.17);`);
    };
  }
  const hemi = new THREE.HemisphereLight(0xaac8f4, 0x333c40, 1.55 - noite * 0.65);
  cena.add(hemi);
  const ceuLuz = new THREE.DirectionalLight(0xb0cdf7, 2.15 - noite * 1.1);
  ceuLuz.position.set(-55, 95, 45);
  ceuLuz.target.position.set(46, 6, 0);
  ceuLuz.castShadow = true;
  ceuLuz.shadow.mapSize.set(1024, 1024);
  Object.assign(ceuLuz.shadow.camera, { left: -82, right: 82, top: 62, bottom: -62, near: 1, far: 240 });
  ceuLuz.shadow.bias = -.00035;
  ceuLuz.shadow.normalBias = .035;
  ceuLuz.shadow.intensity = .46;
  cena.add(ceuLuz.target);
  cena.add(ceuLuz);
  const horizonteLuz = new THREE.DirectionalLight(0xffc394, 1.05 - noite * 0.75);
  horizonteLuz.position.set(15, 14, -110);
  cena.add(horizonteLuz);

  // Dois triângulos de tela: céu e vinheta. Sem render targets, bloom ou sombras.
  const telaCam = new THREE.Camera();
  const telaGeo = geo(new THREE.BufferGeometry());
  telaGeo.setAttribute('position', new THREE.Float32BufferAttribute([-1, -1, 0, 3, -1, 0, -1, 3, 0], 3));
  const telaVert = 'varying vec2 uvTela; void main(){ uvTela=position.xy*.5+.5; gl_Position=vec4(position,1.); }';
  const ceu = new THREE.Scene();
  const ceuMat = mat(new THREE.ShaderMaterial({
    depthTest: false, depthWrite: false,
    uniforms: { noite: { value: noite }, horizonte: { value: 0.59 }, dia: { value: 0 }, sol: { value: 0.5 } },
    vertexShader: telaVert,
    fragmentShader: `
      varying vec2 uvTela; uniform float noite; uniform float horizonte; uniform float dia; uniform float sol;
      void main(){
        float y=uvTela.y;
        vec3 alto=mix(vec3(.009,.020,.046),vec3(.004,.009,.024),noite);
        vec3 baixo=mix(vec3(.075,.095,.13),vec3(.022,.038,.067),noite);
        vec3 cor=mix(baixo,alto,smoothstep(horizonte-.1,1.05,y));
        float brilho=exp(-pow((y-horizonte)/.052,2.))*(.52+.48*uvTela.x);
        cor+=vec3(.054,.029,.012)*brilho*(1.-noite*.8);
        float nuvem=sin(uvTela.x*12.+y*83.)*.5+sin(uvTela.x*29.-y*32.)*.25;
        cor*=1.-.045*nuvem*smoothstep(.65,.9,y);
        vec3 diaAlto=vec3(.20,.38,.66), diaBaixo=vec3(.62,.70,.78);
        vec3 corDia=mix(diaBaixo,diaAlto,smoothstep(horizonte-.05,1.,y));
        corDia+=vec3(.9,.75,.5)*exp(-pow((uvTela.x-sol)/.05,2.)-pow((y-horizonte-.25)/.05,2.));
        cor=mix(cor,corDia,dia);
        gl_FragColor=vec4(cor,1.);
        #include <tonemapping_fragment>
        #include <colorspace_fragment>
      }`,
  }));
  ceu.add(new THREE.Mesh(telaGeo, ceuMat));
  const acabamento = new THREE.Scene();
  acabamento.add(new THREE.Mesh(telaGeo, mat(new THREE.ShaderMaterial({
    transparent: true, depthTest: false, depthWrite: false, toneMapped: false,
    vertexShader: telaVert,
    fragmentShader: `varying vec2 uvTela; void main(){
      float vinheta=smoothstep(.26,.79,length((uvTela-.5)*vec2(.91,1.06)))*.27;
      float rodape=(1.-smoothstep(.025,.35,uvTela.y))*.55;
      gl_FragColor=vec4(.008,.015,.026,clamp(vinheta+rodape,0.,.73));
    }`,
  }))));

  let descartado = false, ativo = false, raf = 0, anterior = 0;
  let tempo = Number.isFinite(opts.t) ? opts.t : 0;
  let pronto = false, falha = null, emCaptura = false;
  let atualizar = () => {};
  let largura = 1, altura = 1;
  const aborto = new AbortController();

  // Lotes estáticos por material; os veículos são instâncias por peça/material.
  const lotes = new Map();
  function peca(g, m, x = 0, y = 0, z = 0) {
    if (g.index) { const original = g; g = g.toNonIndexed(); original.dispose(); }
    g.translate(x, y, z);
    if (!lotes.has(m)) lotes.set(m, []);
    lotes.get(m).push(g);
    return g;
  }
  const caixa = (dx, dy, dz, m, x, y, z) => peca(new THREE.BoxGeometry(dx, dy, dz), m, x, y, z);
  function fechaLotes() {
    for (const [m, partes] of lotes) {
      const g = geo(mergeGeometries(partes, false));
      const objeto = new THREE.Mesh(g, m);
      objeto.castShadow = objeto.receiveShadow = true;
      cena.add(objeto);
      for (const p of partes) p.dispose();
    }
    lotes.clear();
  }
  function instancia(g, m, matrizes, dinamica = false) {
    const mesh = new THREE.InstancedMesh(geo(g), m, matrizes.length);
    if (dinamica) mesh.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
    matrizes.forEach((mtx, i) => mesh.setMatrixAt(i, mtx));
    mesh.frustumCulled = !dinamica;
    mesh.castShadow = mesh.receiveShadow = !dinamica;
    cena.add(mesh);
    instancias.add(mesh);
    return mesh;
  }
  const matriz = (x, y, z, sx = 1, sy = 1, sz = 1) => new THREE.Matrix4().compose(V(x, y, z), new THREE.Quaternion(), V(sx, sy, sz));

  async function construir() {
    const G = await Promise.resolve(GEOMETRIA_JSON);
    if (descartado) return;
    const meiaVia = G.larg + G.juntaLong / 2;
    const tachas = { b: [], a: [] };
    const caimento = u => 0.02 * (u - G.xlLocal[0]);
    const zDe = (s, u) => s * (meiaVia - u);
    const ter = x => {
      const T = G.terreno;
      if (x <= T[0][0]) return T[0][1] + G.slopeE * (x - T[0][0]);
      for (let i = 1; i < T.length; i++) {
        if (x <= T[i][0]) return THREE.MathUtils.lerp(T[i - 1][1], T[i][1], (x - T[i - 1][0]) / (T[i][0] - T[i - 1][0]));
      }
      return T.at(-1)[1] + G.slopeD * (x - T.at(-1)[0]);
    };

    // A paisagem lateral é cênica; dentro da projeção da ponte, perfil exato.
    // Fora dos encontros do greide com o terreno, a paisagem se torna um platô.
    const curva = z => Math.sin(z * 0.017) * 5.5 * smooth(18, 100, Math.abs(z));
    function relevo(x, z) {
      const base = Math.min(G.zPav - 0.045, ter(x));
      const longe = smooth(meiaVia + 2, 95, Math.abs(z));
      const seco = smooth(G.cmn, G.cmn + 2.5, base);
      return base + longe * seco * (0.8 * Math.sin(x * 0.031 + z * 0.026) + 0.7 * Math.sin(z * 0.041 - x * 0.013));
    }
    const xs = [...new Set([-360, -250, -160, -90, -45, G.xRodoviaE,
      ...G.terreno.map(p => p[0]), ...G.agua.flat(), G.xRodoviaD, 135, 180, 250, 370, 480])].sort((a, b) => a - b);
    const zs = [-850, -650, -450, -300, -200, -140, -100, -72, -50, -34, -23, -18, -15.2, 0, 15.2, 18, 23, 34, 50, 72, 100, 140, 200, 300, 450, 650, 850];
    const pos = [], cols = [], indices = [];
    const corA = new THREE.Color(0x293b39), corB = new THREE.Color(0x4b513f), cor = new THREE.Color();
    for (const z of zs) for (const x of xs) {
      const h = relevo(x, z);
      pos.push(x + curva(z), h, z);
      const varCor = .4 + .18 * Math.sin(x * .21 + z * .018) + .13 * Math.sin(x * .54 - z * .065);
      cor.copy(corA).lerp(corB, varCor * smooth(3.8, 8, h));
      cols.push(cor.r, cor.g, cor.b);
    }
    for (let j = 0; j < zs.length - 1; j++) for (let i = 0; i < xs.length - 1; i++) {
      const a = j * xs.length + i, b = a + 1, c = a + xs.length, d = c + 1;
      indices.push(a, c, b, b, c, d);
    }
    const terrenoGeo = geo(new THREE.BufferGeometry());
    terrenoGeo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
    terrenoGeo.setAttribute('color', new THREE.Float32BufferAttribute(cols, 3));
    terrenoGeo.setIndex(indices);
    terrenoGeo.computeVertexNormals();
    const terrenoMat = padrao(0xffffff, { vertexColors: true, roughness: 1 });
    terrenoMat.onBeforeCompile = shader => {
      shader.vertexShader = 'varying vec3 vTerra;\n' + shader.vertexShader;
      shader.vertexShader = shader.vertexShader.replace('#include <worldpos_vertex>', '#include <worldpos_vertex>\nvTerra=(modelMatrix*vec4(transformed,1.)).xyz;');
      shader.fragmentShader = 'varying vec3 vTerra;\n' + shader.fragmentShader;
      shader.fragmentShader = shader.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
        float sombra=(1.-smoothstep(12.,24.,abs(vTerra.z)))*smoothstep(-3.,3.,vTerra.x)*(1.-smoothstep(89.,95.,vTerra.x));
        float eixo=mod(vTerra.x+11.5,23.)-11.5;
        float pe=exp(-eixo*eixo/2.8)*(1.-smoothstep(13.,17.,abs(vTerra.z)));
        float textura=sin(vTerra.x*2.1+sin(vTerra.z*1.1))*sin(vTerra.z*1.7+vTerra.x*.9);
        diffuseColor.rgb*=(1.-.47*sombra-.16*pe)*(.97+.03*textura);`);
    };
    const terreno = new THREE.Mesh(terrenoGeo, terrenoMat);
    terreno.receiveShadow = true;
    cena.add(terreno);

    const pilares = [], estacas = [], longarinas = [];
    const hw = { t: G.talao / 2, a: G.alma / 2, m: G.mesa / 2 };
    const [n1, n2, n3, n4] = G.iNiveis;
    const secI = [[-hw.t, 0], [hw.t, 0], [hw.t, n1], [hw.a, n2], [hw.a, n3], [hw.m, n4], [hw.m, G.hLong],
      [-hw.m, G.hLong], [-hw.m, n4], [-hw.a, n3], [-hw.a, n2], [-hw.t, n1]];
    const nj = [[0, 0], [G.barreira, 0], [G.barreira, .08], [.25, .33], [.18, .81], [.03, .81], [0, .33]];
    for (const s of [1, -1]) {
      const z = u => zDe(s, u);
      const meio = z(G.larg / 2);
      for (const [nome, x] of G.eixos.filter(([n]) => n.startsWith('P'))) {
        const topo = G.blocoTopo[nome];
        for (const u of G.pilarY) {
          const [bx, bz, bh] = G.bloco;
          caixa(bx, bh, bz, fundacao, x, topo - bh / 2, z(u));
          pilares.push(matriz(x, (topo + G.zTravInf) / 2, z(u), 1, G.zTravInf - topo, 1));
          for (const dz of [-G.estDy, G.estDy]) estacas.push(matriz(x, topo - bh - 3, z(u) + dz));
        }
        caixa(G.bTrav, G.hTrav, G.larg, concreto, x, G.zTravInf + G.hTrav / 2, meio);
      }
      for (const [nome, e] of Object.entries(G.encontros)) {
        const [b0, b1] = e.bloco;
        caixa(b1 - b0, G.blocoEnc[1], G.larg, fundacao, (b0 + b1) / 2, e.bloco_topo - G.blocoEnc[1] / 2, meio);
        const [c0, c1] = [...e.cortina].sort((a, b) => a - b);
        caixa(c1 - c0, G.zApoio - e.bloco_topo, G.larg, concreto, (c0 + c1) / 2, (G.zApoio + e.bloco_topo) / 2, meio);
        const [t0, t1] = [...e.testa].sort((a, b) => a - b);
        caixa(t1 - t0, G.zLaje - G.zApoio, G.larg, concreto, (t0 + t1) / 2, (G.zLaje + G.zApoio) / 2, meio);
        // Dente e laje de transição, ocultos pelo pavimento/aterro na vista geral.
        const [d0, d1] = [...e.dente].sort((a, b) => a - b);
        caixa(d1 - d0, .3, G.larg, concreto, (d0 + d1) / 2, G.zLajeInf - .15, meio);
        const [l0, l1] = [...e.lt].sort((a, b) => a - b);
        peca(prismaX([[z(0), G.zLajeInf - G.ltH], [z(G.larg), G.zLajeInf - G.ltH + caimento(G.larg)],
          [z(G.larg), G.zLajeInf + caimento(G.larg)], [z(0), G.zLajeInf]], l1 - l0), concreto, l0);
        for (const x of e.estacas) for (let k = 0; k < 6; k++) estacas.push(matriz(x, e.bloco_topo - G.blocoEnc[1] - 3, z(1.575 + 2.4 * k)));
      }
      G.vigas.forEach(([xa, xb], tramo) => {
        G.xlLocal.forEach((u, i) => {
          longarinas.push(matriz(xa, G.zSof + caimento(u), z(u)));
          for (const ponta of [0, 1]) {
            const x = G.eixos[tramo + ponta][1] + (ponta ? -G.apoDx : G.apoDx);
            caixa(.4, G.calcos[i], .4, concreto, x, G.zApoio + G.calcos[i] / 2, z(u));
            caixa(G.neo[0], G.neo[2], G.neo[1], neoprene, x, G.zSof + caimento(u) - G.neo[2] / 2, z(u));
          }
        });
      });
      for (const [xa, xb] of G.transversinas) {
        const u0 = G.xlLocal[0], u1 = G.xlLocal.at(-1), u = (u0 + u1) / 2;
        caixa(xb - xa, G.hTransv, u1 - u0, concreto, (xa + xb) / 2, G.zTransvInf + G.hTransv / 2 + caimento(u), z(u));
      }
      const secao = (y, h, u0 = 0, u1 = G.larg) => [[z(u0), y + caimento(u0)], [z(u1), y + caimento(u1)],
        [z(u1), y + h + caimento(u1)], [z(u0), y + h + caimento(u0)]];
      for (const [xa, xb] of [[G.vigas[0][0], G.vigas[1][1]], [G.vigas[2][0], G.vigas[3][1]]]) {
        peca(prismaX(secao(G.zLajeInf, G.hLaje), xb - xa), vigasMat, xa);
        peca(prismaX(secao(G.zLaje, G.ePav, G.barreira, G.larg - G.barreira), xb - xa), asfalto, xa);
        for (const interna of [false, true]) {
          peca(prismaX(nj.map(([u, h]) => {
            u = interna ? G.larg - u : u;
            return [z(u), G.zLaje + caimento(u) + h];
          }), xb - xa), bordasMat, xa);
        }
      }
      // Rodovia sobre os aterros e fora de quadro. O laço fecha na névoa.
      for (const [xa, xb] of [[-175, -.02], [92.02, 267]]) {
        peca(prismaX(secao(G.zLaje, G.ePav), xb - xa), asfalto, xa);
      }
      // Bordos das pistas e divisórias: 3 faixas de 3,75 m, acostamentos livres.
      for (const u of [G.barreira + 2.5, G.barreira + 2.5 + 3 * 3.75]) {
        peca(prismaX(secao(G.zPav + .012, .009, u - .06, u + .06), 442), marcaMat, -175);
      }
      for (const u of [G.barreira + 2.5 + 3.75, G.barreira + 2.5 + 7.5]) {
        for (let x = -174; x < 267; x += 12) peca(prismaX(secao(G.zPav + .013, .008, u - .055, u + .055), 4), marcaMat, x);
      }
      for (const x of [0, 46, 92]) peca(prismaX(secao(G.zPav + .014, .012, .4, G.larg - .4), .055), neoprene, x - .0275);
      // Tachas refletivas ("tartarugas"): brancas entre as faixas, âmbar nos bordos, a cada 12 m;
      // brilham com os faróis à noite (material sem iluminação, mais forte que o asfalto).
      for (const [cor, us] of [['b', [G.barreira + 2.5 + 3.75, G.barreira + 2.5 + 7.5]], ['a', [G.barreira + 2.5, G.barreira + 2.5 + 3 * 3.75]]]) {
        for (const u of us) for (let x = -168; x < 260; x += 12) tachas[cor].push(matriz(x, G.zPav + caimento(u) + .04, z(u)));
      }
    }
    for (const [cor, hex] of [['b', 0xfff3d8], ['a', 0xffb43a]]) {
      const m = new THREE.MeshBasicMaterial({ color: hex, toneMapped: false });
      materiais.add(m);
      const mesh = instancia(new THREE.BoxGeometry(.32, .05, .32), m, tachas[cor]);
      mesh.castShadow = mesh.receiveShadow = false;
    }
    instancia(prismaX(secI, G.vigas[0][1] - G.vigas[0][0]), vigasMat, longarinas);
    instancia(new THREE.CylinderGeometry(G.dPilar / 2, G.dPilar / 2, 1, 20), concreto, pilares);
    // Comprimento esquemático de 6 m, como na referência; enterradas e opacas.
    instancia(new THREE.CylinderGeometry(G.dEst / 2, G.dEst / 2, 6, 12), fundacao, estacas);

    // Aterro até a interseção calculada entre greide e terreno. Taludes laterais
    // cênicos 1,5H:1V; plataforma e perfil longitudinal respeitam o JSON.
    for (const [xa, xb] of [[G.xRodoviaE, -.32], [92.32, G.xRodoviaD]]) {
      const xx = [xa, ...G.terreno.map(p => p[0]).filter(x => x > xa && x < xb), xb];
      const vv = [];
      for (let i = 0; i < xx.length - 1; i++) {
        const a = xx[i], b = xx[i + 1];
        for (const s of [-1, 1]) {
          const hA = G.zLaje + caimento(0), hB = hA;
          const ta = ter(a), tb = ter(b);
          const z0 = s * meiaVia, za = s * (meiaVia + Math.max(0, hA - ta) * 1.5), zb = s * (meiaVia + Math.max(0, hB - tb) * 1.5);
          vv.push(a, hA, z0, b, hB, z0, a, ta, za, b, hB, z0, b, tb, zb, a, ta, za);
        }
        const bordos = [-meiaVia, -.05, .05, meiaVia];
        for (let j = 0; j < bordos.length - 1; j++) {
          const z0 = bordos[j], z1 = bordos[j + 1];
          const y0 = G.zLaje + caimento(meiaVia - Math.abs(z0));
          const y1 = G.zLaje + caimento(meiaVia - Math.abs(z1));
          vv.push(a, y0, z0, b, y0, z0, a, y1, z1, b, y0, z0, b, y1, z1, a, y1, z1);
        }
      }
      peca(malhaTriangulos(vv), padrao(0x43483f, { side: THREE.DoubleSide }));
    }
    fechaLotes();

    // Textura radial criada em memória, compartilhada por todos os halos.
    const brilhoCanvas = document.createElement('canvas');
    brilhoCanvas.width = brilhoCanvas.height = 64;
    const ctx = brilhoCanvas.getContext('2d');
    const grad = ctx.createRadialGradient(32, 32, 0, 32, 32, 32);
    grad.addColorStop(0, 'rgba(255,255,255,1)');
    grad.addColorStop(.09, 'rgba(255,255,255,.76)');
    grad.addColorStop(.25, 'rgba(255,255,255,.16)');
    grad.addColorStop(.6, 'rgba(255,255,255,.025)');
    grad.addColorStop(1, 'rgba(255,255,255,0)');
    ctx.fillStyle = grad; ctx.fillRect(0, 0, 64, 64);
    const brilhoTex = tex(new THREE.CanvasTexture(brilhoCanvas));

    // Água horizontal no nível normal; os dois intervalos são os de G.agua.
    // Reflexos são estrias suaves ligadas aos faróis, sem espelho de cena caro.
    const luzesAgua = Array.from({ length: 60 }, () => new THREE.Vector4(0, 0, 0, 0));
    const aguaMat = mat(new THREE.ShaderMaterial({
      fog: true, transparent: false, side: THREE.DoubleSide,
      uniforms: {
        ...THREE.UniformsLib.fog, tempo: { value: 0 }, olho: { value: new THREE.Vector3() },
        luzes: { value: luzesAgua }, nLuzes: { value: 0 },
      },
      vertexShader: `varying vec3 pMundo;
        #include <fog_pars_vertex>
        void main(){ pMundo=(modelMatrix*vec4(position,1.)).xyz;
          vec4 mvPosition=viewMatrix*vec4(pMundo,1.); gl_Position=projectionMatrix*mvPosition;
          #include <fog_vertex>
        }`,
      fragmentShader: `varying vec3 pMundo; uniform float tempo; uniform vec3 olho;
        uniform vec4 luzes[60]; uniform int nLuzes;
        #include <fog_pars_fragment>
        void main(){
          vec2 p=pMundo.xz;
          float r=.7*sin(p.y*1.7+sin(p.x*.67+tempo*.13)*1.9+tempo*.5)
            +.3*sin(p.y*3.8+p.x*.37+tempo*.32);
          vec3 vista=normalize(olho-pMundo);
          float fresnel=pow(1.-max(vista.y,0.),3.);
          vec3 cor=mix(vec3(.006,.016,.024),vec3(.056,.095,.14),fresnel*.65);
          cor+=vec3(.003,.004,.005)*r*(.35+.65*fresnel);
          cor*=1.-.33*(1.-smoothstep(13.,23.,abs(p.y)))*smoothstep(0.,7.,p.x)*(1.-smoothstep(85.,92.,p.x));
          for(int i=0;i<60;i++){
            if(i>=nLuzes) break;
            vec4 l=luzes[i];
            float dx=(p.x-l.x)+sin(p.y*4.+tempo)*.15;
            float dy=p.y-l.y;
            float faixa=exp(-dx*dx/1.4)*exp(-dy*dy/230.);
            vec3 c=mix(vec3(1.,.055,.018),vec3(1.,.71,.40),l.z);
            cor+=c*faixa*l.w*(.018+.011*r);
          }
          gl_FragColor=vec4(cor,1.);
          #include <tonemapping_fragment>
          #include <colorspace_fragment>
          #include <fog_fragment>
        }`,
    }));
    const wp = [], wi = [];
    for (const [a, b] of G.agua) {
      const inicio = wp.length / 3;
      zs.forEach(z => wp.push(a + curva(z), G.cmn, z, b + curva(z), G.cmn, z));
      for (let j = 0; j < zs.length - 1; j++) {
        const k = inicio + 2 * j;
        wi.push(k, k + 2, k + 1, k + 1, k + 2, k + 3);
      }
    }
    const aguaGeo = geo(new THREE.BufferGeometry());
    aguaGeo.setAttribute('position', new THREE.Float32BufferAttribute(wp, 3));
    aguaGeo.setIndex(wi);
    cena.add(new THREE.Mesh(aguaGeo, aguaMat));

    // Instâncias de peças low-poly. Cada carro usa a mesma geometria e cores
    // por instância; caminhões e ônibus têm rodas, cabine e volumes próprios.
    const paint = padrao(0xffffff, { roughness: .38, metalness: .37 });
    const vidro = padrao(0x142838, { roughness: .22, metalness: .48 });
    const pneu = padrao(0x10141b, { roughness: 1 });
    const cromo = padrao(0x647382, { roughness: .35, metalness: .7 });
    const farol = mat(new THREE.MeshBasicMaterial({ color: 0xffdfaa, toneMapped: false }));
    const lanterna = mat(new THREE.MeshBasicMaterial({ color: 0xff2918, toneMapped: false }));
    const haloMat = mat(new THREE.MeshBasicMaterial({ map: brilhoTex, color: 0xffd8a2, transparent: true,
      depthWrite: false, blending: THREE.AdditiveBlending, toneMapped: false, opacity: .66, side: THREE.DoubleSide }));
    const haloVermelho = mat(haloMat.clone()); haloVermelho.color.set(0xff2616); haloVermelho.opacity = .5;
    const fachoMat = mat(new THREE.ShaderMaterial({
      transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, toneMapped: false,
      vertexShader: `varying vec2 vUv; void main(){vUv=uv;gl_Position=projectionMatrix*modelViewMatrix*instanceMatrix*vec4(position,1.);}`,
      uniforms: { forca: { value: 1 } },
      fragmentShader: `varying vec2 vUv; uniform float forca; void main(){
        float x=vUv.x; float w=.16+.82*x;
        float a=(1.-smoothstep(w*.15,w,abs(vUv.y-.5)*2.))*pow(1.-x,2.);
        gl_FragColor=vec4(.8,.69,.47,a*.22*forca);
      }`,
    }));
    const contatoMat = mat(new THREE.ShaderMaterial({
      transparent: true, depthWrite: false, side: THREE.DoubleSide, toneMapped: false,
      vertexShader: 'varying vec2 p; void main(){p=uv*2.-1.;gl_Position=projectionMatrix*modelViewMatrix*instanceMatrix*vec4(position,1.);}',
      fragmentShader: 'varying vec2 p; void main(){float a=(1.-smoothstep(.35,1.,length(p)))*.56;gl_FragColor=vec4(.005,.009,.015,a);}',
    }));
    const rodaGeo = geo(new THREE.CylinderGeometry(.31, .31, .2, 12).rotateX(Math.PI / 2));
    const pecasVeic = [];
    const lotesVeic = new Map();
    const specs = {
      carro: { comprimento: 4.5, largura: 1.8, altura: 1.5 },
      caminhao: { comprimento: 13.8, largura: 2.6, altura: 3.8 },
      onibus: { comprimento: 12, largura: 2.5, altura: 3.25 },
    };
    const rnd = aleatorio(48197);
    const paleta = [0xd5dbdd, 0x8796a4, 0x334958, 0xb4b9b8, 0x763e34, 0xbcc1b6, 0x243342, 0xc3b39b];
    const veiculos = [];
    const fimLoop = 262, inicioLoop = -170, ciclo = fimLoop - inicioLoop;
    const total = clamp(Math.round(Number(opts.veiculos) || 0), 0, 60);
    for (let faixa = 0; faixa < 6; faixa++) {
      const n = Math.floor(total / 6) + (faixa < total % 6 ? 1 : 0);
      if (!n) continue;
      const s = faixa < 3 ? 1 : -1, f = faixa % 3;
      const u = .4 + 2.5 + 3.75 * (f + .5);
      const vel = [19.6, 22.3, 25.4][f] + (s < 0 ? .65 : 0);
      const linha = [];
      for (let i = 0; i < n; i++) {
        const escolha = rnd();
        const tipo = f === 2 ? 'carro' : escolha < .28 ? 'caminhao' : escolha < .35 ? 'onibus' : 'carro';
        linha.push({ tipo, s, f, faixa, vel, z: zDe(s, u), y: G.zPav + caimento(u),
          cor: new THREE.Color(paleta[Math.floor(rnd() * paleta.length)]),
          comprimento: specs[tipo].comprimento, jitter: .85 + rnd() * .3, x: 0, fase: 0 });
      }
      // Distâncias centro a centro incluem meia soma dos comprimentos + 1,25 s
      // de intervalo livre. A folga restante é distribuída sem alterar a ordem.
      const gaps = linha.map((v, i) => (v.comprimento + linha[(i + 1) % n].comprimento) / 2 + vel * 1.25 + 2);
      const minimo = gaps.reduce((a, b) => a + b, 0);
      const pesos = linha.reduce((a, v) => a + v.jitter, 0);
      let dist = (faixa * 31.3 + 34) % ciclo;
      linha.forEach((v, i) => {
        v.fase = dist;
        dist += gaps[i] + (ciclo - minimo) * v.jitter / pesos;
        veiculos.push(v);
      });
    }
    function parte(tipo, g, m, x = 0, y = 0, z = 0, corPorInstancia = false) {
      const lista = veiculos.filter(v => v.tipo === tipo);
      if (!lista.length) { g.dispose(); return; }
      if (g.index) { const original = g; g = g.toNonIndexed(); original.dispose(); }
      g.translate(x, y, z);
      const chave = `${tipo}:${m.id}:${corPorInstancia}`;
      if (!lotesVeic.has(chave)) lotesVeic.set(chave, { partes: [], m, lista, corPorInstancia });
      lotesVeic.get(chave).partes.push(g);
    }
    const box = (x, y, z) => new THREE.BoxGeometry(x, y, z);
    function rodas(tipo, eixos, largura, raio) {
      const vv = [];
      for (const x of eixos) for (const z of [-largura / 2, largura / 2]) {
        vv.push(rodaGeo.clone().scale(raio / .31, raio / .31, 1).translate(x, raio, z));
      }
      const g = mergeGeometries(vv); vv.forEach(p => p.dispose());
      parte(tipo, g, pneu);
    }
    parte('carro', prismaZ([[-2.25, .4], [-2.12, .85], [-1.3, .94], [.9, .94], [2.12, .76], [2.25, .42], [2.1, .3], [-2.05, .3]], 1.8), paint, 0, 0, 0, true);
    parte('carro', prismaZ([[-1.45, .88], [-.88, 1.46], [.45, 1.46], [1.13, .88]], 1.57), vidro);
    parte('carro', box(1.34, .075, 1.58), paint, -.22, 1.46, 0, true);
    parte('carro', box(.09, .54, 1.59), paint, -.35, 1.17, 0, true);
    parte('carro', box(4.0, .10, 1.82), cromo, 0, .39);
    rodas('carro', [-1.4, 1.38], 1.65, .31);
    for (const z of [-.62, .62]) {
      parte('carro', box(.055, .16, .37), farol, 2.17, .67, z);
      parte('carro', box(.055, .14, .31), lanterna, -2.18, .68, z);
    }
    parte('caminhao', box(13.5, .30, 2.35), pneu, -.1, .68);
    parte('caminhao', box(10.1, 2.75, 2.6), paint, -1.8, 2.4, 0, true);
    parte('caminhao', prismaZ([[3.65, .7], [6.7, .7], [6.88, 1.4], [6.62, 3.0], [5.9, 3.35], [3.65, 3.35]], 2.5), paint, 0, 0, 0, true);
    parte('caminhao', box(.05, .77, 2.14), vidro, 6.68, 2.5);
    for (const z of [-1.26, 1.26]) parte('caminhao', box(1.7, .76, .025), vidro, 5.12, 2.5, z);
    parte('caminhao', box(.11, .35, 1.45), pneu, 6.83, 1.14);
    parte('caminhao', box(10.12, .08, 2.62), cromo, -1.8, 1.1);
    rodas('caminhao', [-5.6, -4.4, 2.9, 5.55], 2.32, .47);
    parte('onibus', box(12, 2.4, 2.5), paint, 0, 1.88, 0, true);
    parte('onibus', box(11.2, .95, 2.53), vidro, 0, 2.43);
    parte('onibus', box(.05, 1.25, 2.28), vidro, 6.02, 2.26);
    for (let x = -4.9; x <= 4.9; x += 1.4) parte('onibus', box(.10, 1, 2.55), paint, x, 2.4, 0, true);
    parte('onibus', box(11.9, .16, 2.54), cromo, 0, 1.82);
    rodas('onibus', [-3.7, 3.7], 2.23, .43);
    for (const tipo of ['caminhao', 'onibus']) {
      const d = specs[tipo];
      for (const z of [-.94, .94]) {
        parte(tipo, box(.07, .20, .36), farol, d.comprimento / 2, 1.02, z);
        parte(tipo, box(.07, .21, .24), lanterna, -d.comprimento / 2, 1.02, z);
      }
    }
    for (const { partes, m, lista, corPorInstancia } of lotesVeic.values()) {
      const g = mergeGeometries(partes);
      partes.forEach(p => p.dispose());
      const mesh = instancia(g, m, lista.map(() => new THREE.Matrix4()), true);
      if (corPorInstancia) lista.forEach((v, i) => mesh.setColorAt(i, v.cor));
      pecasVeic.push({ mesh, lista });
    }
    lotesVeic.clear();

    // Halos em billboards instanciados; luz só aparece pelo lado correto.
    const haloLista = [];
    for (const v of veiculos) for (const frente of [true, false]) for (const lado of [-1, 1]) haloLista.push({ v, frente, lado });
    const listasHalo = [haloLista.filter(h => h.frente), haloLista.filter(h => !h.frente)];
    const halos = listasHalo.map((lista, i) => lista.length ? instancia(new THREE.PlaneGeometry(1, 1), i ? haloVermelho : haloMat, lista.map(() => new THREE.Matrix4()), true) : null);
    const fachos = veiculos.length ? instancia(new THREE.PlaneGeometry(1, 1).rotateX(-Math.PI / 2), fachoMat, veiculos.map(() => new THREE.Matrix4()), true) : null;
    const contatos = veiculos.length ? instancia(new THREE.PlaneGeometry(1, 1).rotateX(-Math.PI / 2), contatoMat, veiculos.map(() => new THREE.Matrix4()), true) : null;
    const dummy = new THREE.Object3D();
    const rot = new THREE.Quaternion(), eixoY = V(0, 1, 0);
    const olhar = new THREE.Vector3();
    const velocidadeCam = clamp(Number(opts.velocidadeCamera) || 0, 0, 5);
    const velocidadeTraf = clamp(Number(opts.velocidadeTrafego) || 0, 0, 3);
    const corNoite = nevoa.clone(), corDia = new THREE.Color(0x9fb3c6), corNevoa = new THREE.Color();
    let ultimaSombra = -1;
    function cicloDia(t) {
      // hora do dia: o laço começa no meio da tarde, passa pelo pôr do sol, a noite e o amanhecer
      const hora = mod(15 + 24 * t / Number(opts.periodoCiclo), 24);
      const altSol = Math.sin((hora - 6) / 12 * Math.PI);          // > 0 de dia
      const dia = smooth(-0.08, 0.35, altSol);
      const n = 1 - dia;
      hemi.intensity = 0.55 + 1.35 * dia;
      ceuLuz.intensity = 0.45 + 2.3 * dia;
      const ang = (hora - 6) / 12 * Math.PI;
      ceuLuz.position.set(46 - 150 * Math.cos(ang), 15 + 110 * Math.max(0.05, altSol), 60);
      ceuLuz.color.setRGB(1, 0.78 + 0.22 * smooth(0, 0.4, altSol), 0.62 + 0.38 * smooth(0, 0.4, altSol));
      horizonteLuz.intensity = 0.3 + 0.9 * (1 - Math.abs(altSol)) * dia;
      renderer.toneMappingExposure = 1.0 + 0.1 * n;
      corNevoa.copy(corNoite).lerp(corDia, dia);
      cena.fog.color.copy(corNevoa);
      cena.fog.density = 0.0039 * (1 - 0.55 * dia);
      renderer.setClearColor(corNevoa, 1);
      ceuMat.uniforms.dia.value = dia;
      ceuMat.uniforms.noite.value = smooth(0.2, 1, n);
      ceuMat.uniforms.sol.value = clamp(0.5 - 0.45 * Math.cos(ang), 0.02, 0.98);
      const farois = smooth(0.25, 0.75, n);
      haloMat.opacity = 0.66 * farois; haloVermelho.opacity = 0.5 * farois;
      fachoMat.uniforms.forca.value = farois;
      // a sombra do sol é recalculada duas vezes por segundo
      const k = Math.floor(t * 2);
      if (k !== ultimaSombra) { ultimaSombra = k; renderer.shadowMap.needsUpdate = true; }
    }
    function atualiza(t) {
      const tc = t * velocidadeCam;
      if (opts.ciclo) cicloDia(t);
      let el;
      if (opts.camera === 'margem') {
        // olho de pedestre na margem de jusante, andando devagar ao longo da ponte e voltando
        const s = 0.5 - 0.5 * Math.cos(tc * TAU / 70);
        const zc = 52, xc = 8 + 76 * s;
        const chao = Math.max(relevo(xc - curva(zc), zc), G.cmn + 0.4);
        camera.position.set(xc, chao + 1.7, zc);
        olhar.set(xc + 10 + 6 * Math.sin(tc * TAU / 41), G.zPav - 1.5, 0);
        camera.lookAt(olhar);
        el = Math.atan2(olhar.y - camera.position.y, Math.hypot(olhar.x - xc, zc));
      } else {
        // Três quartos de jusante (+Z); ±2° em 150 s, sem cortes nem giro completo.
        const az = (-27 + 2.0 * Math.sin(tc * TAU / 150)) * Math.PI / 180;
        el = (10.5 + .4 * Math.sin(tc * TAU / 173)) * Math.PI / 180;
        const distancia = Math.max(146, 146 * (16 / 9) / camera.aspect);
        olhar.set(46, 5.9, 0);
        camera.position.set(olhar.x + distancia * Math.sin(az) * Math.cos(el), olhar.y + distancia * Math.sin(el), olhar.z + distancia * Math.cos(az) * Math.cos(el));
        camera.lookAt(olhar);
      }
      camera.updateMatrixWorld();
      ceuMat.uniforms.horizonte.value = .5 + Math.tan(el) / (2 * Math.tan(camera.fov * Math.PI / 360));
      const tt = t * velocidadeTraf;
      for (const v of veiculos) {
        const distancia = v.vel * tt + .7 * (Math.sin(tt * .16 + v.faixa) - Math.sin(v.faixa)) / .16;
        v.x = inicioLoop + mod(v.fase + v.s * distancia, ciclo);
      }
      for (const { mesh, lista } of pecasVeic) {
        lista.forEach((v, i) => {
          rot.setFromAxisAngle(eixoY, v.s === 1 ? 0 : Math.PI);
          dummy.position.set(v.x, v.y, v.z);
          dummy.quaternion.copy(rot); dummy.scale.set(1, 1, 1);
          dummy.updateMatrix(); mesh.setMatrixAt(i, dummy.matrix);
        });
        mesh.instanceMatrix.needsUpdate = true;
      }
      listasHalo.forEach((lista, k) => {
        const mesh = halos[k]; if (!mesh) return;
        lista.forEach((h, i) => {
          const v = h.v, d = specs[v.tipo], frente = h.frente ? 1 : -1;
          const x = v.x + v.s * frente * (d.comprimento / 2 + .045);
          const y = v.y + (v.tipo === 'carro' ? .68 : 1.02);
          const z = v.z + h.lado * (v.tipo === 'carro' ? .62 : .94);
          const cos = (camera.position.x - x) * v.s * frente / camera.position.distanceTo(V(x, y, z));
          const visibilidade = smooth(-.04, .36, cos);
          const tamanho = (h.frente ? 2.8 : 1.7) * visibilidade;
          dummy.position.set(x, y, z); dummy.quaternion.copy(camera.quaternion); dummy.scale.setScalar(tamanho);
          dummy.updateMatrix(); mesh.setMatrixAt(i, dummy.matrix);
        });
        mesh.instanceMatrix.needsUpdate = true;
      });
      if (fachos) {
        veiculos.forEach((v, i) => {
          dummy.position.set(v.x + v.s * (specs[v.tipo].comprimento / 2 + 5), v.y + .023, v.z);
          dummy.quaternion.setFromAxisAngle(eixoY, v.s === 1 ? 0 : Math.PI);
          dummy.scale.set(10, 1, 3.3); dummy.updateMatrix(); fachos.setMatrixAt(i, dummy.matrix);
        });
        fachos.instanceMatrix.needsUpdate = true;
      }
      if (contatos) {
        veiculos.forEach((v, i) => {
          dummy.position.set(v.x, v.y + .005, v.z);
          dummy.quaternion.setFromAxisAngle(eixoY, v.s === 1 ? 0 : Math.PI);
          dummy.scale.set(specs[v.tipo].comprimento * 1.04, 1, specs[v.tipo].largura * 1.25);
          dummy.updateMatrix(); contatos.setMatrixAt(i, dummy.matrix);
        });
        contatos.instanceMatrix.needsUpdate = true;
      }
      // Apenas veículos próximos aos córregos entram no pequeno laço do shader.
      let n = 0;
      for (const v of veiculos) if (v.x > 15 && v.x < 66 && n < 60) {
        const front = (camera.position.x - v.x) * v.s > 0;
        luzesAgua[n++].set(v.x + (front ? 1 : -1) * v.s * specs[v.tipo].comprimento / 2, v.z + 6, front ? 1 : 0, .8);
      }
      aguaMat.uniforms.nLuzes.value = n;
      aguaMat.uniforms.tempo.value = t;
      aguaMat.uniforms.olho.value.copy(camera.position);
    }
    atualizar = atualiza;
    pronto = true;
    desenhar(tempo);
  }

  function renderizar() {
    renderer.info.reset();
    renderer.clear();
    renderer.render(ceu, telaCam);
    renderer.render(cena, camera);
    renderer.render(acabamento, telaCam);
    renderer.shadowMap.autoUpdate = false;
    renderer.shadowMap.needsUpdate = false;
  }
  function desenhar(t) {
    if (descartado || !pronto) return;
    atualizar(t);
    renderizar();
  }
  function redimensionar() {
    if (descartado || emCaptura) return;
    largura = Math.max(1, container.clientWidth);
    altura = Math.max(1, container.clientHeight);
    const ret = container.getBoundingClientRect();
    const escala = ret.width / largura || 1;
    const dpr = Math.min(1.5, Math.max(.5, Number(opts.pixelRatio) || 1.25), (window.devicePixelRatio || 1) * escala);
    renderer.setPixelRatio(dpr);
    renderer.setSize(largura, altura, false);
    camera.aspect = largura / altura;
    camera.updateProjectionMatrix();
    desenhar(tempo);
  }
  const observador = new ResizeObserver(redimensionar);
  observador.observe(container);
  redimensionar();
  const carregamento = construir().catch(erro => {
    if (descartado && erro.name === 'AbortError') return;
    falha = erro;
    parar();
    // A página/Slidev pode escutar esse evento sem depender de globals.
    container.dispatchEvent(new CustomEvent('capaerro', { detail: erro }));
  });
  function quadro(agora) {
    raf = 0;
    if (!ativo || descartado) return;
    if (pronto) tempo += Math.min(.1, Math.max(0, (agora - anterior) / 1000));
    anterior = agora;
    desenhar(tempo);
    raf = requestAnimationFrame(quadro);
  }
  function iniciar() {
    if (descartado || ativo || falha) return;
    ativo = true; anterior = performance.now();
    raf = requestAnimationFrame(quadro);
  }
  function parar() {
    ativo = false;
    if (raf) cancelAnimationFrame(raf);
    raf = 0;
  }
  async function captura(w, h, { t = 12 } = {}) {
    if (descartado) throw new Error('A cena já foi descartada.');
    if (!Number.isInteger(w) || !Number.isInteger(h) || w < 1 || h < 1 || w > 8192 || h > 8192) throw new RangeError('Dimensões inteiras entre 1 e 8192 pixels.');
    if (!Number.isFinite(t)) throw new TypeError('t deve ser um número finito em segundos.');
    await carregamento;
    if (falha) throw falha;
    if (descartado) throw new Error('A cena já foi descartada.');
    // Trecho síncrono: nenhum RAF ou ResizeObserver pode intercalar estes passos.
    const dpr = renderer.getPixelRatio();
    emCaptura = true;
    try {
      renderer.setPixelRatio(1);
      renderer.setSize(w, h, false);
      camera.aspect = w / h;
      camera.updateProjectionMatrix();
      desenhar(t);
      return canvas.toDataURL('image/png');
    } finally {
      renderer.setPixelRatio(dpr);
      renderer.setSize(largura, altura, false);
      camera.aspect = largura / altura;
      camera.updateProjectionMatrix();
      emCaptura = false;
      desenhar(tempo);
      anterior = performance.now();
    }
  }
  function descartar() {
    if (descartado) return;
    parar(); descartado = true;
    aborto.abort(); observador.disconnect();
    for (const partes of lotes.values()) for (const p of partes) p.dispose();
    lotes.clear();
    for (const mesh of instancias) mesh.dispose();
    for (const g of geometrias) g.dispose();
    for (const m of materiais) m.dispose();
    for (const tx of texturas) tx.dispose();
    cena.clear(); ceu.clear(); acabamento.clear();
    renderer.renderLists.dispose();
    ceuLuz.shadow.dispose();
    renderer.dispose(); renderer.forceContextLoss();
    canvas.remove();
    geometrias.clear(); materiais.clear(); texturas.clear(); instancias.clear();
    atualizar = () => {};
  }
  return { iniciar, parar, descartar, redimensionar, captura };
}
