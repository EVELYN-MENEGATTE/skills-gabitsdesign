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
  c.width = 1024; c.height = 720;
  return c;
}

function desenhaRotulo(c, on) {
  const g = c.getContext('2d');
  g.fillStyle = '#f7f3ea'; g.fillRect(0, 0, c.width, c.height);
  // leve textura de papel
  g.globalAlpha = 0.05; g.fillStyle = '#6b6359';
  for (let i = 0; i < 900; i++) g.fillRect((i * 97.13) % c.width, (i * 53.7) % c.height, 2, 2);
  g.globalAlpha = 1;
  g.strokeStyle = '#1f1b16'; g.lineWidth = 3; g.strokeRect(150, 26, 724, 668);
  g.fillStyle = '#1f1b16'; g.textAlign = 'center'; g.textBaseline = 'alphabetic';
  g.font = '400 120px Fraunces, Georgia, serif'; g.fillText('Alecrim', 512, 152);
  g.fillStyle = '#4f4840'; g.font = '600 36px "Hanken Grotesk", system-ui, sans-serif';
  g.fillText('Sérum de calêndula · 30 ml', 512, 206);
  g.strokeStyle = 'rgba(31,27,22,.5)'; g.lineWidth = 2;
  g.beginPath(); g.moveTo(210, 246); g.lineTo(814, 246); g.stroke();
  g.textAlign = 'left';
  NOMES.forEach((n, i) => {
    const y = 322 + i * 68;
    if (on[i]) {
      g.fillStyle = '#1f1b16'; g.font = '600 48px "Hanken Grotesk", system-ui, sans-serif';
      g.fillText((i + 1) + '. ' + n, 226, y);
    } else {
      g.strokeStyle = 'rgba(31,27,22,.28)'; g.lineWidth = 2;
      g.beginPath(); g.moveTo(276, y - 4); g.lineTo(720, y - 4); g.stroke();
      g.fillStyle = 'rgba(31,27,22,.4)'; g.font = '600 48px "Hanken Grotesk", system-ui, sans-serif';
      g.fillText((i + 1) + '.', 226, y);
    }
  });
  g.fillStyle = '#4f4840'; g.font = '600 28px "Hanken Grotesk", system-ui, sans-serif'; g.textAlign = 'center';
  g.fillText('Lote 14 · feito em Colombo (PR)', 512, 668);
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
      Promise.all([document.fonts.load('400 104px Fraunces'), document.fonts.load('600 48px "Hanken Grotesk"')]),
      new Promise((r) => setTimeout(r, 1500)),
    ]).catch(() => {});
  }
  desenhaRotulo(cvR, [false, false, false, false, false]);
  const texR = new CanvasTexture(cvR); texR.colorSpace = SRGBColorSpace;
  texR.anisotropy = renderer.capabilities.getMaxAnisotropy();
  const arco = 1.9;
  const rotulo = new Mesh(new CylinderGeometry(1.006, 1.006, 1.34, 96, 1, true, -arco / 2, arco),
    new MeshStandardMaterial({ map: texR, roughness: 0.85 }));
  rotulo.position.y = 1.32; frasco.add(rotulo);

  // luz de estúdio atrás do frasco: dá ao vidro âmbar algo para deixar passar
  const halo = new Mesh(new PlaneGeometry(9, 9), new MeshBasicMaterial({ map: texturaHalo(), toneMapped: false }));
  halo.position.set(0, 2.4, -2.6); scene.add(halo);

  // sombra de contato
  const sombra = new Mesh(new PlaneGeometry(3.4, 3.4), new MeshBasicMaterial({ map: texturaSombra(), transparent: true, depthWrite: false }));
  sombra.rotation.x = -Math.PI / 2; sombra.position.y = 0.001; frasco.add(sombra);

  // enquadramento: o frasco ocupa ~84% da altura da área
  const ALVO = new Vector3(0, 2.28, 0), BOCA = new Vector3(0, 3.5, 0);
  let largura = 1, altura = 1;
  function ajusta() {
    const r = cena.getBoundingClientRect();
    largura = Math.max(1, r.width); altura = Math.max(1, r.height);
    renderer.setSize(largura, altura, false);
    camera.aspect = largura / altura;
    const t = Math.tan((camera.fov * Math.PI / 180) / 2);
    const ocupa = largura < 600 ? 0.78 : 0.84;
    const dAlt = (4.7 / ocupa) / 2 / t;
    const dLarg = (2.2 / 0.7) / 2 / (t * camera.aspect);
    const d = Math.max(dAlt, dLarg);
    camera.position.set(0, ALVO.y + d * 0.12, d);
    camera.lookAt(ALVO);
    camera.updateProjectionMatrix();
  }
  ajusta();
  new ResizeObserver(ajusta).observe(cena);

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
    frasco.rotation.y = -0.32 + (est.p || 0) * 0.64 + Math.sin(t * 0.5) * 0.05 + px * 0.22;
    frasco.position.y = Math.sin(t * 0.8) * 0.03;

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
