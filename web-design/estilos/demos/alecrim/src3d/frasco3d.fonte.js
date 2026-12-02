// Frasco 3D do sérum (seção "O sérum por dentro").
// Lê o estado da rolagem em sec._estado ({nivel 0..5, on[5], p}) e devolve a
// posição da boca do frasco em sec._boca, para as gravuras voarem até ela.
import {
  WebGLRenderer, Scene, PerspectiveCamera, Group, Mesh, Color, Vector2, Vector3,
  LatheGeometry, CylinderGeometry, PlaneGeometry, CanvasTexture, SRGBColorSpace,
  MeshPhysicalMaterial, MeshStandardMaterial, MeshBasicMaterial, DirectionalLight,
  PMREMGenerator, ACESFilmicToneMapping, DoubleSide, RepeatWrapping,
} from 'three';
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js';

const NOMES = ['Óleo de girassol', 'Calêndula', 'Camomila', 'Alecrim', 'Aloe vera'];
const FUNDO = '#1d2a24';

const pts = (a) => a.map(([x, y]) => new Vector2(x, y));

function canvasRotulo() {
  const c = document.createElement('canvas');
  c.width = 2048; c.height = 1528;
  return c;
}

// rótulo: o texto fica no miolo (de 18% a 82% da largura), que é a parte de frente do frasco
function desenhaRotulo(c, on) {
  const g = c.getContext('2d');
  const W = c.width, H = c.height, cx = W / 2;
  g.fillStyle = '#f8f4ec'; g.fillRect(0, 0, W, H);
  g.globalAlpha = 0.04; g.fillStyle = '#6b6359';
  for (let i = 0; i < 2400; i++) g.fillRect((i * 97.13) % W, (i * 53.7) % H, 3, 3);
  g.globalAlpha = 1;
  g.strokeStyle = '#1f1b16'; g.lineWidth = 6; g.strokeRect(330, 50, W - 660, H - 100);
  g.textAlign = 'center'; g.textBaseline = 'alphabetic';
  g.fillStyle = '#1f1b16'; g.font = '400 230px Fraunces, Georgia, serif'; g.fillText('Alecrim', cx, 300);
  g.fillStyle = '#3d3730'; g.font = '600 74px "Hanken Grotesk", system-ui, sans-serif';
  g.fillText('Sérum de calêndula · 30 ml', cx, 410);
  g.strokeStyle = '#1f1b16'; g.lineWidth = 4;
  g.beginPath(); g.moveTo(430, 470); g.lineTo(W - 430, 470); g.stroke();
  g.textAlign = 'left';
  const x0 = 470;
  NOMES.forEach((n, i) => {
    const y = 610 + i * 150;
    g.font = '600 100px "Hanken Grotesk", system-ui, sans-serif';
    if (on[i]) {
      g.fillStyle = '#14110e'; g.fillText((i + 1) + '. ' + n, x0, y);
    } else {
      g.fillStyle = 'rgba(31,27,22,.32)'; g.fillText((i + 1) + '.', x0, y);
      g.strokeStyle = 'rgba(31,27,22,.25)'; g.lineWidth = 4;
      g.beginPath(); g.moveTo(x0 + 120, y - 10); g.lineTo(W - 470, y - 10); g.stroke();
    }
  });
  g.textAlign = 'center'; g.fillStyle = '#3d3730'; g.font = '600 60px "Hanken Grotesk", system-ui, sans-serif';
  g.fillText('Lote 14 · Colombo (PR)', cx, H - 110);
}

function texturaListras() {
  const c = document.createElement('canvas'); c.width = 256; c.height = 8;
  const g = c.getContext('2d');
  g.fillStyle = '#efe9dd'; g.fillRect(0, 0, 256, 8);
  g.fillStyle = '#b4ab9f';
  for (let x = 0; x < 256; x += 8) g.fillRect(x, 0, 2, 8);
  const t = new CanvasTexture(c); t.colorSpace = SRGBColorSpace;
  t.wrapS = RepeatWrapping; t.repeat.set(6, 1);
  return t;
}

function texturaHalo() {
  const c = document.createElement('canvas'); c.width = c.height = 512;
  const g = c.getContext('2d');
  g.fillStyle = '#1d2a24'; g.fillRect(0, 0, 512, 512);
  const r = g.createRadialGradient(256, 236, 0, 256, 256, 256);
  r.addColorStop(0, '#465641'); r.addColorStop(0.3, '#2e3c31'); r.addColorStop(0.58, '#1d2a24'); r.addColorStop(1, '#1d2a24');
  g.fillStyle = r; g.fillRect(0, 0, 512, 512);
  const t = new CanvasTexture(c); t.colorSpace = SRGBColorSpace;
  return t;
}

function texturaSombra() {
  const c = document.createElement('canvas'); c.width = c.height = 256;
  const g = c.getContext('2d');
  const r = g.createRadialGradient(128, 128, 0, 128, 128, 128);
  r.addColorStop(0, 'rgba(0,0,0,.55)'); r.addColorStop(0.55, 'rgba(0,0,0,.22)'); r.addColorStop(1, 'rgba(0,0,0,0)');
  g.fillStyle = r; g.fillRect(0, 0, 256, 256);
  return new CanvasTexture(c);
}

export async function iniciar(cena, sec) {
  const fraco = matchMedia('(max-width: 860px)').matches || (navigator.hardwareConcurrency || 8) <= 4;
  const canvas = document.createElement('canvas');
  canvas.className = 'f3d';
  canvas.setAttribute('role', 'img');
  canvas.setAttribute('aria-label', 'Frasco âmbar do sérum de calêndula, em 3D, enchendo conforme você rola a página');

  let renderer;
  try {
    renderer = new WebGLRenderer({ canvas, antialias: true, powerPreference: 'high-performance' });
  } catch (e) { return; }
  renderer.setPixelRatio(Math.min(devicePixelRatio || 1, fraco ? 1.5 : 2));
  renderer.toneMapping = ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.05;

  const scene = new Scene();
  scene.background = new Color(FUNDO);
  const pmrem = new PMREMGenerator(renderer);
  scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;
  scene.environmentIntensity = 0.9;
  const sol = new DirectionalLight(0xffe2b8, 2.2); sol.position.set(-3, 6, 4); scene.add(sol);
  const contra = new DirectionalLight(0xc9d1b8, 1.4); contra.position.set(4, 3, -3); scene.add(contra);

  const camera = new PerspectiveCamera(24, 1, 0.1, 100);
  const frasco = new Group(); scene.add(frasco);

  // vidro âmbar
  const perfil = pts([[0, 0], [0.82, 0], [0.95, 0.03], [1, 0.14], [1, 2.5], [0.985, 2.66], [0.93, 2.8],
    [0.8, 2.92], [0.6, 3.0], [0.45, 3.06], [0.42, 3.12], [0.42, 3.34], [0.47, 3.36], [0.47, 3.44], [0.4, 3.46]]);
  const vidro = new Mesh(new LatheGeometry(perfil, 96), new MeshPhysicalMaterial({
    color: 0xd8944a, roughness: 0.07, metalness: 0, transmission: 1, thickness: 0.3, ior: 1.5,
    attenuationColor: new Color('#b5692a'), attenuationDistance: 2.4, clearcoat: 1, clearcoatRoughness: 0.04,
    specularIntensity: 1, envMapIntensity: 1.2,
  }));
  frasco.add(vidro);

  // líquido (cilindro com base em y=0, altura pela escala)
  const geoLiq = new CylinderGeometry(0.93, 0.93, 1, 96, 1); geoLiq.translate(0, 0.5, 0);
  const liquido = new Mesh(geoLiq, new MeshPhysicalMaterial({
    color: 0xc29048, roughness: 0.22, emissive: 0x4a2e12, emissiveIntensity: 0.18, clearcoat: 0.5,
  }));
  liquido.position.y = 0.07; liquido.scale.y = 0.001; liquido.visible = false;
  frasco.add(liquido);

  // pipeta de vidro
  const pipeta = new Mesh(new CylinderGeometry(0.06, 0.05, 3.1, 24, 1, true), new MeshPhysicalMaterial({
    color: 0xffffff, roughness: 0.05, transmission: 1, thickness: 0.05, ior: 1.45, side: DoubleSide,
  }));
  pipeta.position.y = 1.95; frasco.add(pipeta);

  // tampa canelada e bulbo de borracha
  const tampa = new Mesh(new CylinderGeometry(0.52, 0.52, 0.5, 96), new MeshStandardMaterial({
    map: texturaListras(), roughness: 0.5, metalness: 0,
  }));
  tampa.position.y = 3.6; frasco.add(tampa);
  const bulbo = new Mesh(new LatheGeometry(pts([[0, 3.84], [0.3, 3.84], [0.27, 3.92], [0.3, 4.06], [0.31, 4.26],
    [0.28, 4.42], [0.2, 4.53], [0.09, 4.58], [0, 4.59]]), 64), new MeshPhysicalMaterial({
    color: 0x2a2420, roughness: 0.55, clearcoat: 0.35, clearcoatRoughness: 0.4,
  }));
  frasco.add(bulbo);

  // rótulo de papel, curvo
  const cvR = canvasRotulo();
  let assinatura = '';
  if (document.fonts && document.fonts.load) {
    await Promise.race([
      Promise.all([document.fonts.load('400 230px Fraunces'), document.fonts.load('600 100px "Hanken Grotesk"')]),
      new Promise((r) => setTimeout(r, 1500)),
    ]).catch(() => {});
  }
  desenhaRotulo(cvR, [false, false, false, false, false]);
  const texR = new CanvasTexture(cvR); texR.colorSpace = SRGBColorSpace;
  texR.anisotropy = renderer.capabilities.getMaxAnisotropy();
  const arco = 2.0;
  const rotulo = new Mesh(new CylinderGeometry(1.006, 1.006, 1.5, 128, 1, true, -arco / 2, arco),
    new MeshStandardMaterial({ map: texR, roughness: 0.9, envMapIntensity: 0.5, toneMapped: false }));
  rotulo.position.y = 1.3; frasco.add(rotulo);

  // luz de estúdio atrás do frasco: dá ao vidro âmbar algo para deixar passar
  const halo = new Mesh(new PlaneGeometry(9, 9), new MeshBasicMaterial({ map: texturaHalo(), toneMapped: false }));
  halo.position.set(0, 2.4, -2.6); scene.add(halo);

  // sombra de contato
  const sombra = new Mesh(new PlaneGeometry(3.4, 3.4), new MeshBasicMaterial({ map: texturaSombra(), transparent: true, depthWrite: false }));
  sombra.rotation.x = -Math.PI / 2; sombra.position.y = 0.001; frasco.add(sombra);

  // enquadramento: frasco inteiro durante a rolagem; no fim a câmera chega perto do rótulo
  const ALVO = new Vector3(0, 2.28, 0), ALVO_PERTO = new Vector3(0, 1.6, 0), BOCA = new Vector3(0, 3.5, 0);
  const olhar = new Vector3();
  let largura = 1, altura = 1, dLonge = 10, dPerto = 6;
  function distancia(alturaVista, larguraVista) {
    const t = Math.tan((camera.fov * Math.PI / 180) / 2);
    return Math.max(alturaVista / 2 / t, larguraVista / 2 / (t * camera.aspect));
  }
  function ajusta() {
    const r = cena.getBoundingClientRect();
    largura = Math.max(1, r.width); altura = Math.max(1, r.height);
    renderer.setSize(largura, altura, false);
    camera.aspect = largura / altura;
    const celular = largura < 600;
    dLonge = distancia(4.7 / (celular ? 0.88 : 0.84), 2.2 / 0.7);
    dPerto = distancia(celular ? 3.0 : 3.7, celular ? 2.4 : 2.8);
    camera.updateProjectionMatrix();
  }
  function camLugar(z) {
    const d = dLonge + (dPerto - dLonge) * z;
    olhar.lerpVectors(ALVO, ALVO_PERTO, z);
    camera.position.set(0, olhar.y + d * 0.1 * (1 - z * 0.6), d);
    camera.lookAt(olhar);
  }
  ajusta(); camLugar(0);
  new ResizeObserver(ajusta).observe(cena);
  let zoom = 0;

  // leve inclinação seguindo o mouse (só com mouse)
  let px = 0, pxAlvo = 0;
  if (matchMedia('(pointer: fine)').matches) {
    sec.addEventListener('pointermove', (e) => {
      const r = cena.getBoundingClientRect();
      pxAlvo = Math.max(-1, Math.min(1, ((e.clientX - r.left) / r.width - 0.5) * 2));
    }, { passive: true });
    sec.addEventListener('pointerleave', () => { pxAlvo = 0; });
  }

  let visivel = false, rodando = false, ultimo = 0, t = 0, nivelVisto = 0;
  const v = new Vector3();
  function quadro(agora) {
    if (!visivel) { rodando = false; return; }
    requestAnimationFrame(quadro);
    const dt = Math.min(0.05, (agora - (ultimo || agora)) / 1000); ultimo = agora; t += dt;
    const est = sec._estado || { nivel: 0, on: [], p: 0 };

    const sig = (est.on || []).map((b) => (b ? 1 : 0)).join('');
    if (sig !== assinatura) { assinatura = sig; desenhaRotulo(cvR, est.on || []); texR.needsUpdate = true; }

    nivelVisto += (est.nivel - nivelVisto) * Math.min(1, dt * 6);
    const h = (nivelVisto / 5) * 2.42;
    liquido.visible = h > 0.01;
    liquido.scale.y = Math.max(0.001, h);
    const balanco = Math.abs(est.nivel - nivelVisto);
    liquido.rotation.z = Math.sin(t * 2.2) * Math.min(0.025, balanco * 0.05);

    px += (pxAlvo - px) * Math.min(1, dt * 4);
    // gira até ficar de frente no fim, quando o rótulo está completo
    frasco.rotation.y = -0.34 * (1 - (est.p || 0)) + Math.sin(t * 0.5) * 0.03 + px * 0.18;
    frasco.position.y = Math.sin(t * 0.8) * 0.03;

    // aproxima no fim (de 86% a 100% da seção), com entrada e saída suaves
    const zp = Math.min(1, Math.max(0, ((est.p || 0) - 0.84) / 0.12));
    zoom += ((zp * zp * (3 - 2 * zp)) - zoom) * Math.min(1, dt * 5);
    camLugar(zoom);
    halo.scale.setScalar(1 - 0.42 * zoom); halo.position.y = 2.4 - 0.8 * zoom;
    renderer.render(scene, camera);

    // boca do frasco na tela, para as gravuras
    v.copy(BOCA).applyMatrix4(frasco.matrixWorld).project(camera);
    const r = cena.getBoundingClientRect();
    sec._boca = { x: r.left + (v.x + 1) / 2 * largura, y: r.top + (1 - v.y) / 2 * altura };

    if (!cena.classList.contains('tres')) cena.classList.add('tres');
  }
  // visibilidade medida direto (o primeiro aviso do IntersectionObserver pode chegar atrasado)
  function confere() {
    const r = sec.getBoundingClientRect();
    visivel = r.bottom > 0 && r.top < innerHeight;
    if (visivel && !rodando) { rodando = true; ultimo = 0; requestAnimationFrame(quadro); }
  }
  new IntersectionObserver(confere).observe(sec);
  addEventListener('scroll', confere, { passive: true });
  confere();

  canvas.addEventListener('webglcontextlost', (e) => {
    e.preventDefault(); visivel = false; cena.classList.remove('tres'); sec._boca = null; canvas.remove();
  });
  cena.prepend(canvas);
}
