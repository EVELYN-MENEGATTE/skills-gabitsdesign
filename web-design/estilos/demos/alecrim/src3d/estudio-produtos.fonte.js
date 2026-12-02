// Estúdio de fotos 3D dos produtos Alecrim (renderiza uma imagem por rotina).
import {
  WebGLRenderer, Scene, PerspectiveCamera, Group, Mesh, Color, Vector2, Vector3,
  LatheGeometry, CylinderGeometry, PlaneGeometry, BoxGeometry, CanvasTexture, SRGBColorSpace,
  MeshPhysicalMaterial, MeshStandardMaterial, MeshBasicMaterial, DirectionalLight,
  PMREMGenerator, ACESFilmicToneMapping, RepeatWrapping, DoubleSide,
} from 'three';
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js';

const pts = (a) => a.map(([x, y]) => new Vector2(x, y));

function vidroAmbar() {
  return new MeshPhysicalMaterial({
    color: 0xd8944a, roughness: 0.07, transmission: 1, thickness: 0.3, ior: 1.5,
    attenuationColor: new Color('#9a5220'), attenuationDistance: 0.9, clearcoat: 1, clearcoatRoughness: 0.04,
  });
}
function listras(base = '#efe9dd', linha = '#b4ab9f', rep = 6) {
  const c = document.createElement('canvas'); c.width = 256; c.height = 8;
  const g = c.getContext('2d'); g.fillStyle = base; g.fillRect(0, 0, 256, 8);
  g.fillStyle = linha; for (let x = 0; x < 256; x += 8) g.fillRect(x, 0, 2, 8);
  const t = new CanvasTexture(c); t.colorSpace = SRGBColorSpace; t.wrapS = RepeatWrapping; t.repeat.set(rep, 1);
  return t;
}
function rotulo(nome, tam, w = 1400, h = 1000) {
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  const g = c.getContext('2d');
  g.fillStyle = '#f8f4ec'; g.fillRect(0, 0, w, h);
  g.strokeStyle = '#1f1b16'; g.lineWidth = 5; g.strokeRect(w * 0.2, 36, w * 0.6, h - 72);
  g.textAlign = 'center'; g.fillStyle = '#1f1b16';
  g.font = `400 ${Math.round(h * 0.2)}px Fraunces, Georgia, serif`; g.fillText('Alecrim', w / 2, h * 0.3);
  g.strokeStyle = 'rgba(31,27,22,.6)'; g.lineWidth = 3;
  g.beginPath(); g.moveTo(w * 0.3, h * 0.38); g.lineTo(w * 0.7, h * 0.38); g.stroke();
  g.font = `600 ${Math.round(h * (w > h * 2 ? 0.1 : 0.085))}px "Hanken Grotesk", system-ui, sans-serif`; g.fillStyle = '#14110e';
  const linhas = nome.split('\n');
  linhas.forEach((l, i) => g.fillText(l, w / 2, h * 0.52 + i * h * 0.105));
  g.fillStyle = '#4f4840'; g.font = `600 ${Math.round(h * 0.07)}px "Hanken Grotesk", system-ui, sans-serif`;
  g.fillText(tam, w / 2, h * 0.86);
  const t = new CanvasTexture(c); t.colorSpace = SRGBColorSpace; t.anisotropy = 8;
  return t;
}
function faixaRotulo(tex, r, alt, y, arco = 2.1) {
  const m = new Mesh(new CylinderGeometry(r, r, alt, 96, 1, true, -arco / 2, arco),
    new MeshStandardMaterial({ map: tex, roughness: 0.9, toneMapped: false, envMapIntensity: 0.5 }));
  m.position.y = y; return m;
}
const creme = () => new MeshStandardMaterial({ map: listras(), roughness: 0.5 });

// frasco conta-gotas (sérum)
function contaGotas(nome, tam, liq = 0xc29048) {
  const g = new Group();
  g.add(new Mesh(new LatheGeometry(pts([[0, 0], [0.82, 0], [0.95, 0.03], [1, 0.14], [1, 2.5], [0.985, 2.66], [0.93, 2.8],
    [0.8, 2.92], [0.6, 3.0], [0.45, 3.06], [0.42, 3.12], [0.42, 3.34], [0.47, 3.36], [0.47, 3.44], [0.4, 3.46]]), 96), vidroAmbar()));
  const l = new Mesh(new CylinderGeometry(0.93, 0.93, 2.1, 64), new MeshPhysicalMaterial({ color: liq, roughness: 0.22, emissive: 0x4a2e12, emissiveIntensity: 0.18 }));
  l.position.y = 0.07 + 1.05; g.add(l);
  const tampa = new Mesh(new CylinderGeometry(0.52, 0.52, 0.5, 96), creme()); tampa.position.y = 3.6; g.add(tampa);
  g.add(new Mesh(new LatheGeometry(pts([[0, 3.84], [0.3, 3.84], [0.27, 3.92], [0.3, 4.06], [0.31, 4.26], [0.28, 4.42], [0.2, 4.53], [0.09, 4.58], [0, 4.59]]), 64),
    new MeshPhysicalMaterial({ color: 0x2a2420, roughness: 0.55, clearcoat: 0.35 })));
  g.add(faixaRotulo(rotulo(nome, tam), 1.006, 1.5, 1.3));
  return g;
}
// frasco com válvula pump (gel, óleo, leite)
function pump(nome, tam, liq = 0xd9c27a, opaco = false) {
  const g = new Group();
  g.add(new Mesh(new LatheGeometry(pts([[0, 0], [0.62, 0], [0.74, 0.03], [0.78, 0.14], [0.78, 3.4], [0.76, 3.56], [0.66, 3.72],
    [0.48, 3.82], [0.36, 3.86], [0.34, 3.92], [0.34, 4.08]]), 96), vidroAmbar()));
  const l = new Mesh(new CylinderGeometry(0.72, 0.72, 2.9, 64), new MeshPhysicalMaterial({
    color: liq, roughness: opaco ? 0.6 : 0.2, emissive: opaco ? 0x000000 : 0x3a2a0c, emissiveIntensity: 0.15,
  }));
  l.position.y = 0.07 + 1.45; l.scale.y = 1.05; g.add(l);
  const anel = new Mesh(new CylinderGeometry(0.42, 0.42, 0.36, 96), creme()); anel.position.y = 4.12; g.add(anel);
  const haste = new Mesh(new CylinderGeometry(0.11, 0.11, 0.42, 32), new MeshStandardMaterial({ color: 0xefe9dd, roughness: 0.45 }));
  haste.position.y = 4.5; g.add(haste);
  const cabeca = new Mesh(new CylinderGeometry(0.3, 0.32, 0.3, 64), new MeshStandardMaterial({ color: 0xefe9dd, roughness: 0.45 }));
  cabeca.position.y = 4.82; g.add(cabeca);
  const bico = new Mesh(new BoxGeometry(0.62, 0.14, 0.16), new MeshStandardMaterial({ color: 0xefe9dd, roughness: 0.45 }));
  bico.position.set(0.5, 4.86, 0); g.add(bico);
  g.add(faixaRotulo(rotulo(nome, tam), 0.786, 1.7, 1.75, 2.3));
  return g;
}
// pote baixo com tampa (bálsamo, creme)
function pote(nome, tam, conteudo = 0xf1e6cc) {
  const g = new Group();
  g.add(new Mesh(new LatheGeometry(pts([[0, 0], [1.05, 0], [1.16, 0.05], [1.2, 0.16], [1.2, 1.15], [1.14, 1.2], [1.12, 1.32]]), 96), vidroAmbar()));
  const c = new Mesh(new CylinderGeometry(1.1, 1.1, 1.0, 64), new MeshStandardMaterial({ color: conteudo, roughness: 0.7 }));
  c.position.y = 0.6; g.add(c);
  const tampa = new Mesh(new CylinderGeometry(1.24, 1.24, 0.5, 128), new MeshStandardMaterial({ map: listras('#efe9dd', '#c9c0b2', 14), roughness: 0.5 }));
  tampa.position.y = 1.5; g.add(tampa);
  const topo = new Mesh(new CylinderGeometry(1.22, 1.24, 0.02, 128), new MeshStandardMaterial({ color: 0xf1ece2, roughness: 0.5 }));
  topo.position.y = 1.76; g.add(topo);
  g.add(faixaRotulo(rotulo(nome, tam, 1600, 700), 1.206, 0.78, 0.66, 1.9));
  return g;
}

function sombraTex(forca = 0.5) {
  const c = document.createElement('canvas'); c.width = c.height = 256;
  const g = c.getContext('2d'); const r = g.createRadialGradient(128, 128, 0, 128, 128, 128);
  r.addColorStop(0, `rgba(30,20,10,${forca})`); r.addColorStop(0.5, `rgba(30,20,10,${forca * 0.4})`); r.addColorStop(1, 'rgba(30,20,10,0)');
  g.fillStyle = r; g.fillRect(0, 0, 256, 256); return new CanvasTexture(c);
}
function comSombra(obj, raio, forca) {
  const s = new Mesh(new PlaneGeometry(raio * 2, raio * 2), new MeshBasicMaterial({ map: sombraTex(forca), transparent: true, depthWrite: false }));
  s.rotation.x = -Math.PI / 2; s.position.y = 0.002; obj.add(s); return obj;
}

function fundoTex(cor1, cor2) {
  const c = document.createElement('canvas'); c.width = c.height = 512;
  const g = c.getContext('2d'); g.fillStyle = cor2; g.fillRect(0, 0, 512, 512);
  const r = g.createRadialGradient(230, 200, 0, 256, 256, 330);
  r.addColorStop(0, cor1); r.addColorStop(1, cor2); g.fillStyle = r; g.fillRect(0, 0, 512, 512);
  const t = new CanvasTexture(c); t.colorSpace = SRGBColorSpace; return t;
}

const CENAS = {
  manha: {
    fundo: ['#f6f0e4', '#e4dccb'], chao: '#e7dfcf', sol: [0xfff0d6, 2.6, [-4, 7, 5]], sombra: 0.42,
    itens: () => [
      [pump('Gel de limpeza\nde alecrim', '150 ml', 0xbfc98a), -1.55, 0.1, -0.6, 0.35],
      [contaGotas('Sérum de\ncalêndula', '30 ml'), 0.35, 0, 0.2, -0.2],
      [pote('Hidratante leve\nde aloe', '50 ml', 0xeef0dc), 2.05, 0, 0.7, 0.3],
    ],
  },
  noite: {
    fundo: ['#33443a', '#1d2a24'], chao: '#24322b', sol: [0xffd8a8, 2.2, [4, 6, 4]], sombra: 0.6,
    itens: () => [
      [pump('Óleo de limpeza\nde girassol', '100 ml', 0xd6a440), -0.85, 0, -0.3, -0.25],
      [pote('Bálsamo de karité\ne alecrim', '50 g', 0xe9d49a), 1.25, 0, 0.6, 0.2],
    ],
  },
  reativa: {
    fundo: ['#eef0e6', '#d9ded0'], chao: '#dde2d4', sol: [0xf4f2ea, 2.4, [-3, 7, 6]], sombra: 0.38,
    itens: () => [
      [pote('Creme de aveia\ne camomila', '50 ml', 0xf3eee2), -0.9, 0, 0.7, 0.15],
      [pump('Leite de limpeza\nde camomila', '150 ml', 0xf2ecdc, true), 0.95, 0, -0.5, -0.3],
    ],
  },
};

export async function renderiza(nomeCena, largura = 1200, altura = 900) {
  await Promise.race([Promise.all([document.fonts.load('400 200px Fraunces'), document.fonts.load('600 80px "Hanken Grotesk"')]), new Promise((r) => setTimeout(r, 3000))]).catch(() => {});
  const cfg = CENAS[nomeCena];
  const canvas = document.createElement('canvas'); document.body.appendChild(canvas);
  const r = new WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
  r.setPixelRatio(1); r.setSize(largura, altura, false);
  r.toneMapping = ACESFilmicToneMapping; r.toneMappingExposure = 1.0;
  const scene = new Scene();
  const pm = new PMREMGenerator(r);
  scene.environment = pm.fromScene(new RoomEnvironment(), 0.04).texture; scene.environmentIntensity = 0.85;
  const [cor, int, pos] = cfg.sol; const sol = new DirectionalLight(cor, int); sol.position.set(...pos); scene.add(sol);
  const rim = new DirectionalLight(0xffffff, 1.0); rim.position.set(3, 4, -5); scene.add(rim);
  // fundo curvo (parede + chão) simples: parede e chão como planos
  const parede = new Mesh(new PlaneGeometry(40, 20), new MeshBasicMaterial({ map: fundoTex(...cfg.fundo), toneMapped: false }));
  parede.position.set(0, 6, -6); scene.add(parede);
  const chao = new Mesh(new PlaneGeometry(40, 20), new MeshBasicMaterial({ color: new Color(cfg.chao), toneMapped: false }));
  chao.rotation.x = -Math.PI / 2; chao.position.z = 2; scene.add(chao);
  // o chão some na parede com um degradê
  const junta = document.createElement('canvas'); junta.width = 4; junta.height = 256;
  const jg = junta.getContext('2d'); const lg = jg.createLinearGradient(0, 0, 0, 256);
  lg.addColorStop(0, cfg.fundo[1] + '00'); lg.addColorStop(1, cfg.chao); jg.fillStyle = lg; jg.fillRect(0, 0, 4, 256);
  const jt = new CanvasTexture(junta); jt.colorSpace = SRGBColorSpace;
  const jm = new Mesh(new PlaneGeometry(40, 3), new MeshBasicMaterial({ map: jt, transparent: true, toneMapped: false, depthWrite: false }));
  jm.position.set(0, 1.5, -5.99); scene.add(jm);

  const grupo = new Group(); scene.add(grupo);
  for (const [obj, x, y, z, ry] of cfg.itens()) {
    obj.position.set(x, y, z); obj.rotation.y = ry; comSombra(obj, 1.9, cfg.sombra); grupo.add(obj);
  }
  const cam = new PerspectiveCamera(26, largura / altura, 0.1, 100);
  cam.position.set(0, 4.6, 15.5); cam.lookAt(new Vector3(0.1, 1.9, 0));
  r.render(scene, cam);
  return canvas.toDataURL('image/png');
}
