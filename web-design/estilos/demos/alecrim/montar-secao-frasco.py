import json
G=json.load(open('gravuras.json'))
ING=[('girassol','Óleo de girassol','Prensado a frio, no Paraná','É a base do sérum. Deixa ele leve e sem cheiro.'),
     ('calendula','Calêndula','Do nosso sítio, em Colombo','Plantada no meio do alecrim. Ajuda a pele seca ou irritada a melhorar.'),
     ('camomila','Camomila','De Mandirituba, a cidade vizinha','Comprada de duas famílias. Acalma a pele vermelha.'),
     ('alecrim','Alecrim','Do nosso canteiro','Colhido às sete da manhã, quando a folha tem mais óleo. Ajuda a pele oleosa.'),
     ('aloe','Aloe vera','Folha fresca','Usamos o gel tirado da folha. Hidrata sem deixar a pele pesada.')]
FRASCO='''<svg class="vidro" viewBox="0 0 240 400" role="img" aria-label="Frasco âmbar do sérum de calêndula">
  <defs>
    <clipPath id="corpo-clip"><path d="M60 150 Q60 128 84 124 L96 122 L96 104 L144 104 L144 122 L156 124 Q180 128 180 150 L180 372 Q180 392 160 392 L80 392 Q60 392 60 372 Z"/></clipPath>
    <linearGradient id="liq" x1="0" x2="1"><stop offset="0" stop-color="#b9772a"/><stop offset=".55" stop-color="#d29a44"/><stop offset="1" stop-color="#8f5418"/></linearGradient>
    <linearGradient id="ambar" x1="0" x2="1"><stop offset="0" stop-color="#6b3a16" stop-opacity=".55"/><stop offset=".4" stop-color="#8a4e1d" stop-opacity=".28"/><stop offset="1" stop-color="#4a2610" stop-opacity=".6"/></linearGradient>
  </defs>
  <g clip-path="url(#corpo-clip)">
    <rect x="50" y="90" width="140" height="310" fill="url(#ambar)"/>
    <g id="liquido" transform="translate(0 0)">
      <path id="onda" d="M40 0 Q70 -6 100 0 T160 0 T220 0 L220 300 L40 300 Z" fill="url(#liq)" opacity=".92"/>
      <path d="M40 0 Q70 -6 100 0 T160 0 T220 0" fill="none" stroke="#f6dca8" stroke-width="1.4" opacity=".8"/>
    </g>
    <g stroke="#1f1b16" stroke-width=".8" opacity=".22">
      <path d="M164 160 L176 148 M164 176 L178 162 M164 192 L178 178 M164 208 L178 194 M164 224 L178 210 M164 240 L178 226 M164 256 L178 242 M164 272 L178 258 M164 288 L178 274 M164 304 L178 290 M164 320 L178 306 M164 336 L178 322 M164 352 L178 338 M164 368 L176 356"/>
    </g>
    <path d="M74 160 Q72 260 76 360" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".35" fill="none"/>
  </g>
  <path d="M60 150 Q60 128 84 124 L96 122 L96 104 L144 104 L144 122 L156 124 Q180 128 180 150 L180 372 Q180 392 160 392 L80 392 Q60 392 60 372 Z" fill="none" stroke="#1f1b16" stroke-width="1.8"/>
  <rect x="90" y="70" width="60" height="36" rx="3" fill="#efe9dd" stroke="#1f1b16" stroke-width="1.6"/>
  <path d="M96 76 v24 M104 76 v24 M112 76 v24 M120 76 v24 M128 76 v24 M136 76 v24 M144 76 v24" stroke="#1f1b16" stroke-width=".7" opacity=".45"/>
  <path d="M100 70 Q98 20 120 14 Q142 20 140 70 Z" fill="#2a2420" stroke="#1f1b16" stroke-width="1.6"/>
  <path d="M108 60 Q107 30 118 24" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".25" fill="none"/>
  <g class="rotulo-frasco">
    <rect x="70" y="200" width="100" height="132" rx="2" fill="#f7f3ea" stroke="#1f1b16" stroke-width="1.2"/>
    <text x="120" y="224" text-anchor="middle" font-family="Fraunces,Georgia,serif" font-size="17" fill="#1f1b16">Alecrim</text>
    <text x="120" y="238" text-anchor="middle" font-family="Hanken Grotesk,sans-serif" font-size="8" fill="#6b6359">Sérum de calêndula · 30 ml</text>
    <line x1="80" y1="246" x2="160" y2="246" stroke="#1f1b16" stroke-width=".6" opacity=".5"/>
    {LINHAS}
  </g>
</svg>'''
linhas=''
for i,(k,nome,_,_) in enumerate(ING):
    y=262+i*14
    linhas+=f'<text class="rl" data-i="{i}" x="82" y="{y}" font-family="Hanken Grotesk,sans-serif" font-size="8.5" fill="#1f1b16">{i+1}. {nome}</text><line class="rv" data-i="{i}" x1="92" y1="{y+1}" x2="158" y2="{y+1}" stroke="#1f1b16" stroke-width=".6" opacity=".35"/>'
FRASCO=FRASCO.replace('{LINHAS}',linhas)
plantas=''.join(f'<div class="planta p{i}" data-i="{i}">{G[k]}</div>' for i,(k,_,_,_) in enumerate(ING))
passos=''.join(f'<li class="passo" data-i="{i}"><span class="n">{i+1} de 5</span><h3>{nome}</h3><p class="orig">{orig}</p><p>{txt}</p></li>' for i,(k,nome,orig,txt) in enumerate(ING))
SEC=f'''<section class="frasco" id="frasco" aria-labelledby="h-frasco">
  <div class="palco w">
    <div class="texto-f">
      <div class="rot"><span>O sérum por dentro</span><span>Sérum de calêndula · 30 ml</span></div>
      <h2 class="titulo" id="h-frasco">Cinco ingredientes. <em>Nenhum que você não saiba pronunciar.</em></h2>
      <ol class="passos">{passos}<li class="passo fim" data-i="5"><span class="n">Pronto</span><h3>Só isso dentro do frasco.</h3><p>Sem perfume, sem corante, sem nada escondido. O rótulo traz a lista igual a esta.</p><a class="btn" href="#rotinas">Ver o sérum na rotina da manhã</a></li></ol>
    </div>
    <div class="cena-f" aria-hidden="false">
      {plantas}
      {FRASCO}
      <div class="dica" aria-hidden="true">Role para encher o frasco ↓</div>
    </div>
  </div>
</section>'''
CSS='''
/* o sérum por dentro */
.frasco{background:var(--papel);border-top:1px solid var(--linha)}
.frasco .palco{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);gap:32px clamp(32px,5vw,80px);align-items:center;padding-block:clamp(64px,8vw,120px)}
.frasco .titulo{margin:20px 0 28px;max-width:16ch}
.passos{list-style:none;margin:0;padding:0;display:grid;gap:20px}
.passo{border-top:1px solid var(--linha);padding-top:14px}
.passo .n{font-size:13px;color:var(--apoio)}
.passo h3{font-size:clamp(26px,2.6vw,38px);font-weight:400;line-height:1.1;margin:4px 0 6px}
.passo .orig{font-size:14px;font-weight:500;color:var(--salvia-esc);margin-bottom:4px}
.passo .btn{margin-top:14px}
.cena-f{position:relative;aspect-ratio:1/1;max-width:600px;width:100%;justify-self:center;color:var(--salvia)}
.cena-f .vidro{position:absolute;left:50%;bottom:0;width:44%;transform:translateX(-50%);overflow:visible}
.planta{position:absolute;width:30%;aspect-ratio:1;will-change:transform,opacity}
.planta svg{width:100%;height:100%}
.p0{left:0;top:6%}.p1{left:16%;top:-6%}.p2{left:35%;top:-10%}.p3{right:16%;top:-6%}.p4{right:0;top:6%}
.dica{display:none}
.frasco.vivo{height:520svh}
.frasco.vivo .palco{position:sticky;top:76px;height:calc(100svh - 76px);padding-block:24px}
.frasco.vivo .passo{position:absolute;inset:auto 0 auto 0;border:0;opacity:0;transform:translateY(12px);transition:opacity .45s var(--ease),transform .45s var(--ease);pointer-events:none}
.frasco.vivo .passo.ativo{opacity:1;transform:none;pointer-events:auto}
.frasco.vivo .passos{position:relative;min-height:220px;display:block}
.frasco.vivo .dica{display:block;position:absolute;left:50%;bottom:-34px;transform:translateX(-50%);font-size:13px;color:var(--apoio);white-space:nowrap;transition:opacity .4s}
.rl,.rv{transition:opacity .4s}
.frasco.vivo .rl{opacity:0}.frasco.vivo .rl.on{opacity:1}
.frasco.vivo .rv{opacity:.35}.frasco.vivo .rv.on{opacity:0}
@media (max-width:860px){
  .frasco .palco{grid-template-columns:1fr;gap:12px}
  .frasco.vivo .palco{top:68px;height:calc(100svh - 68px);grid-template-rows:auto minmax(0,1fr);align-items:stretch;padding-block:18px 28px}
  .frasco .titulo{font-size:30px;margin:10px 0 12px}
  .frasco.vivo .passos{min-height:150px}
  .passo h3{font-size:26px}.passo p{font-size:15px}
  .cena-f{max-width:none;aspect-ratio:auto;height:100%;min-height:300px}
  .cena-f .vidro{width:auto;height:66%}
  .planta{width:27%}
  .frasco:not(.vivo) .cena-f{height:420px}
}
'''
JS='''
  // O sérum por dentro: as plantas entram no frasco com a rolagem
  (function () {
    const sec = document.getElementById('frasco');
    if (!sec || reduz) return;
    sec.classList.add('vivo');
    const plantas = [...sec.querySelectorAll('.planta')], passos = [...sec.querySelectorAll('.passo')];
    const rl = [...sec.querySelectorAll('.rl')], rv = [...sec.querySelectorAll('.rv')];
    const liq = sec.querySelector('#liquido'), dica = sec.querySelector('.dica'), vidro = sec.querySelector('.vidro');
    const TOPO = 392, ALTURA = 250; // fundo do frasco e altura útil (coordenadas do SVG)
    const ease = (t) => t < .5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2;
    let ativo = -1, pend = false, visivel = false, onda = 0;
    function alvo(p) { // centro da boca do frasco em relação à planta
      const c = sec.querySelector('.cena-f').getBoundingClientRect(), v = vidro.getBoundingClientRect(), r = p.getBoundingClientRect();
      const mx = v.left + v.width / 2, my = v.top + v.height * 0.27;
      return [mx - (r.left + r.width / 2) + (parseFloat(p.dataset.tx) || 0), my - (r.top + r.height / 2) + (parseFloat(p.dataset.ty) || 0)];
    }
    function desenha() {
      pend = false;
      const r = sec.getBoundingClientRect(), palco = sec.querySelector('.palco').offsetHeight;
      const p = Math.min(1, Math.max(0, -r.top / (r.height - palco)));
      const f = p * 6, idx = Math.min(5, Math.floor(f));
      let nivel = 0;
      plantas.forEach((pl, i) => {
        const t = Math.min(1, Math.max(0, f - i));
        const m = ease(Math.min(1, t / 0.75));
        const [dx, dy] = alvo(pl);
        pl.dataset.tx = String(dx * m); pl.dataset.ty = String(dy * m);
        const s = 1 - 0.72 * m;
        const op = i > idx ? 0.35 : (t >= 1 ? 0 : (t < 0.75 ? 1 : 1 - (t - 0.75) / 0.25));
        pl.style.transform = 'translate3d(' + (dx * m).toFixed(1) + 'px,' + (dy * m).toFixed(1) + 'px,0) scale(' + s.toFixed(3) + ')';
        pl.style.opacity = op.toFixed(3);
        nivel += ease(Math.min(1, Math.max(0, (t - 0.55) / 0.45)));
        rl[i].classList.toggle('on', t > 0.8); rv[i].classList.toggle('on', t > 0.8);
      });
      const y = TOPO - (nivel / 5) * ALTURA;
      liq.setAttribute('transform', 'translate(' + (Math.sin(onda) * 6).toFixed(1) + ' ' + y.toFixed(1) + ')');
      if (idx !== ativo) { ativo = idx; passos.forEach((ps, i) => ps.classList.toggle('ativo', i === idx)); }
      dica.style.opacity = p > 0.04 ? 0 : 1;
    }
    const pede = () => { if (!pend) { pend = true; requestAnimationFrame(desenha); } };
    addEventListener('scroll', () => { if (visivel) pede(); }, { passive: true });
    addEventListener('resize', pede);
    new IntersectionObserver((es) => { visivel = es[0].isIntersecting; if (visivel) pede(); }).observe(sec);
    (function balanca() { requestAnimationFrame(balanca); if (!visivel) return; onda += 0.03; pede(); })();
    passos[0].classList.add('ativo'); ativo = 0; desenha();
  })();
'''
p='v3/index.html';s=open(p).read()
i=s.index('<section class="rotinas w"')
s=s[:i]+SEC+'\n\n'+s[i:]
s=s.replace('/* rotinas + quiz */',CSS+'\n/* rotinas + quiz */',1)
s=s.replace("  // WhatsApp flutuante:",JS+"\n  // WhatsApp flutuante:",1)
# consistência com o acordeão de ingredientes
for a,b in (('<p>Vai no gel de limpeza e no bálsamo da noite.</p>','<p>Vai no sérum, no gel de limpeza e no bálsamo da noite.</p>'),
            ('<p>Vai no leite de limpeza e no creme de aveia.</p>','<p>Vai no sérum, no leite de limpeza e no creme de aveia.</p>'),
            ('<p>Vai no óleo de limpeza da noite.</p>','<p>Vai no sérum e no óleo de limpeza da noite.</p>'),
            ('<p>Vai no hidratante da manhã.</p>','<p>Vai no sérum e no hidratante da manhã.</p>')):
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,'w').write(s)
print('ok',len(s)//1024,'KB')
