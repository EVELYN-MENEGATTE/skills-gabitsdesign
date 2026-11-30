---
name: long-footer
description: Cria rodapés longos e ilustrados ("long footer"), que ocupam a tela inteira, com logo, frase-metáfora da marca e 3 colunas de links no topo, e uma grande cena ilustrada ou fotográfica sangrando até a borda de baixo (gravura, nanquim, pixel art, 3D surreal, sumi-e, toile). Use sempre que pedirem um footer/rodapé "com ilustração", "long footer", "rodapé bonito", "rodapé que fecha o site", "tipo Meridian/Offline/QED/Linger/Vellmont/Phosphor/Kenzan/Hashi", ou ao finalizar uma landing que merece um encerramento memorável.
---

# Long footer: rodapé ilustrado de tela cheia

O rodapé deixa de ser uma lista de links e vira a **última cena do site**: a informação fica leve no topo e uma ilustração grande, que resume a metáfora da marca, ocupa o resto da tela e sangra pela borda inferior.

**Referências estudadas:**
- **Meridian:** gestão de projetos. Trem a vapor sobre viaduto, gravura sépia.
- **Offline:** Macintosh antigo com barras de cor num morro de grama, foto/3D.
- **QED:** IA para empresas. Montanhas em nanquim, papel texturizado, grade tracejada visível.
- **Linger:** retiros. Poltrona feita de margaridas à noite, 3D surreal.
- **Vellmont Partners:** investimentos. Torre art déco P&B saindo das nuvens, papel cinza com grão.
- **Phosphor:** workspace criativo. Pixel art de monitor CRT num campo florido, tudo em fonte mono.
- **Kenzan:** facas japonesas. Kanji gigante, links em grade de células, samurai em aguada (sumi-e).
- **Hashi:** API gateway. Ponte e pagode em gravura monocromática azul-violeta (toile/ukiyo-e).

## Quando usar / quando não

- **Use** em landings e sites institucionais com identidade forte, quando o rodapé pode ser um momento de marca: SaaS com personalidade, estúdio, hotel, retiro, produto artesanal, escritório premium.
- **Não use** em e-commerce com muitas categorias (o rodapé precisa ser denso e utilitário), em sistemas/dashboards ou quando não houver uma ilustração de qualidade. Uma ilustração ruim é pior que nenhuma.

## Anatomia

```
┌──────────────────────────────────────────────────────────┐
│  [logo] Marca          Coluna A    Coluna B    Coluna C   │  ← faixa de info (≈ 25–35% da altura)
│  Frase-metáfora        link        link        link       │
│  em 1–2 linhas         link        link        link       │
│  © 2026 Marca          link        link        link       │
│                                                            │
│              (céu / papel vazio: respiro)                  │
│                                                            │
│        ▓▓▓▓  CENA ILUSTRADA  ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓         │  ← ilustração (≈ 55–70%),
│  ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓ │     sangra nas laterais e embaixo
│  Privacy · Terms               (opcional sobre a imagem)   │
└──────────────────────────────────────────────────────────┘
```

**Regras de composição**
1. **Altura:** `min-height: 100svh` (de 90 a 120svh). O rodapé é a última "tela".
2. **Faixa de info no topo:** logo + frase à esquerda (≈ 1/3 da largura); 3 colunas à direita. No máximo 3 a 5 links por coluna.
3. **Céu vazio:** a parte de cima da ilustração é fundo liso (céu, papel, noite) para o texto respirar e ter contraste.
4. **A cena sangra:** encosta na borda inferior e nas laterais, sem moldura, sem cantos arredondados.
5. **Ponto focal deslocado ou central:** objeto único no centro (Offline, Linger), horizonte que atravessa tudo (Meridian, QED, Hashi) ou figura num lado com a informação no outro (Vellmont, Kenzan).
6. **Linha legal** (Privacidade, Termos, Cookies, "Voltar ao topo ↑") pode ficar sobre a imagem, na base, em texto pequeno.

## As 3 variações de layout

| Variação | Como é | Referências |
|---|---|---|
| **A. Horizonte** | Info em cima, cena larga atravessando toda a base | Meridian, QED, Hashi, Phosphor |
| **B. Objeto-herói** | Info em cima, um objeto único no centro sobre fundo liso | Offline, Linger |
| **C. Metade/metade** | Info e links à esquerda (pode ter "Contato" grande, endereço, telefone, newsletter); figura à direita sangrando | Vellmont, Kenzan |

## Texto: o que faz o rodapé funcionar

- **Frase-metáfora** em 1 ou 2 linhas, ligando o produto à imagem:
  - Meridian: "The scenic route to shipped work. Plan, track, and deliver from station to station." (trem)
  - Hashi: "An API gateway with the calm of an old wooden bridge." (ponte)
  - Offline: "Everything you need to know before you finally log off." (computador desligado na natureza)
  - Linger: "Retreats in nature for people who forgot how to rest." (poltrona de flores)
- **Nomes das colunas no tema** (opcional, de 1 a 2 colunas no máximo): Meridian usa "Explore / Journeys / Depot". Em PT: "Ateliê / Serviços / Balcão" numa lavanderia.
- **Assinatura do lugar:** "Hand-forged in Seki", "Kitchen knives since 1868", "crafted to connect".
- **Newsletter com personalidade:** "Letters from the forge, twice a year" ("Cartas do ateliê, duas vezes por ano").

## Catálogo de estilos de ilustração

Escolha **um**, coerente com o estilo visual do site (ver `web-design/estilos/`).

| Estilo | Paleta | Combina com | Exemplo |
|---|---|---|---|
| **Gravura sépia** (engraving) | creme `#fbf8f1` + sépia `#5a4030` | editorial claro, SaaS com alma | Meridian |
| **Nanquim/lápis + grade tracejada** | papel `#f1efe9` + grafite `#2a2a2a` | suíço, editorial, IA séria | QED |
| **Toile monocromático** (1 cor sobre creme) | creme `#f7f6ee` + índigo/violeta `#5a52b8` | editorial, marca com cor própria | Hashi |
| **Foto/3D surreal de dia** | céu azul, grama, objeto retrô | produto em fragmentos | Offline |
| **3D surreal noturno** | azul-noite `#0c1230` + branco/creme | noturno cinematográfico | Linger |
| **P&B com nuvens e grão** | cinza papel `#e9e8e4` + preto | profissional caloroso (premium), finanças | Vellmont |
| **Pixel art** | verde-escuro `#0b1a1c` + verdes + 1 rosa `#e0508f` | SaaS escuro, ferramentas criativas, games | Phosphor |
| **Sumi-e / aguada** | papel `#efede6` + preto aguado | artesanal, gastronomia, oriental | Kenzan |

### Prompts para gerar a ilustração (ajuste o objeto-metáfora)

Gere em 2560 × 1440 ou maior, com **o terço de cima vazio**:

- **Gravura sépia:** `detailed 19th-century copperplate engraving of [OBJETO-METÁFORA], sepia ink on cream paper, fine cross-hatching, wide panoramic composition, subject in lower half, empty plain sky in upper third, no text, no border`
- **Nanquim:** `highly detailed pen and ink illustration of [CENA], black ink stippling and hatching on textured off-white paper, panoramic, lower 60% of the frame, empty paper above, no text`
- **Toile monocromático:** `monochrome [COR] toile de jouy / ukiyo-e style etching of [CENA], single ink color on cream paper, intricate linework, panoramic, empty sky in upper third, no text`
- **3D surreal:** `surreal minimal 3D render, a single [OBJETO] made of [MATERIAL INESPERADO] standing on [CHÃO], [dia: clear blue sky | noite: deep navy night with faint stars], soft cinematic light, centered in lower half, vast empty sky above, photorealistic`
- **Pixel art:** `detailed pixel art landscape, [OBJETO] resting in a field of [FLORES], dusk palette of dark teal and greens with [COR DE ACENTO] highlights, dithering, wide panoramic, empty sky above`
- **Sumi-e:** `sumi-e ink wash painting of [FIGURA], black ink on warm rice paper, expressive brush strokes, figure on the right half, lots of empty paper, no text, no seal`

**Ideias de metáfora para clientes:**
- **Átrio Contabilidade:** gravura de um átrio clássico com claraboia, ou dos Arcos da Lapa ("os números passam, a estrutura fica").
- **Aura Lavanderia:** varal com lençóis brancos ao vento num morro, em toile azul-marinho.
- **GabitsDesign:** mesa de desenho com régua T e compasso em nanquim.

Em todos os casos, prefira ilustração própria ou gerada para o cliente. Nunca use arte de terceiros sem licença.

## Implementação (HTML + CSS base)

```html
<footer class="lf" aria-labelledby="lf-title">
  <div class="lf__info">
    <div class="lf__brand">
      <a href="/" class="lf__logo" id="lf-title">Marca</a>
      <p class="lf__tagline">A frase-metáfora da marca, em uma ou duas linhas.</p>
      <p class="lf__copy">© 2026 Marca</p>
    </div>
    <nav class="lf__cols" aria-label="Rodapé">
      <div><h2>Explorar</h2><ul><li><a href="#">Serviços</a></li><li><a href="#">Preços</a></li><li><a href="#">Contato</a></li></ul></div>
      <div><h2>Empresa</h2><ul><li><a href="#">Sobre</a></li><li><a href="#">Equipe</a></li><li><a href="#">Diário</a></li></ul></div>
      <div><h2>Siga</h2><ul><li><a href="#">Instagram</a></li><li><a href="#">LinkedIn</a></li></ul></div>
    </nav>
  </div>
  <img class="lf__scene" src="/img/footer-scene.avif" alt="" loading="lazy" decoding="async"
       width="2560" height="1440">
  <div class="lf__legal"><a href="#">Privacidade</a><a href="#">Termos</a><a href="#top">Voltar ao topo ↑</a></div>
</footer>
```

```css
.lf {
  --lf-bg: #fbf8f1; --lf-ink: #2b2118; --lf-muted: #7c6f63;
  position: relative; isolation: isolate; overflow: hidden;
  min-height: 100svh; background: var(--lf-bg); color: var(--lf-ink);
  display: grid; grid-template-rows: auto 1fr auto;
}
.lf__info {
  display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.6fr);
  gap: 4rem; padding: clamp(3rem, 7vw, 6rem) clamp(1.5rem, 8vw, 9rem) 0;
  position: relative; z-index: 2;
}
.lf__tagline { color: var(--lf-muted); max-width: 32ch; margin-top: 1.25rem; }
.lf__copy { color: var(--lf-muted); font-size: .875rem; margin-top: 2rem; }
.lf__cols { display: grid; grid-template-columns: repeat(3, 1fr); gap: 2rem; }
.lf__cols h2 { font-size: 1.125rem; font-weight: 500; margin-bottom: 1.25rem; }
.lf__cols li + li { margin-top: .75rem; }
.lf__cols a { color: var(--lf-muted); text-decoration: none; }
.lf__cols a:hover, .lf__cols a:focus-visible { color: var(--lf-ink); text-decoration: underline; }

.lf__scene {
  position: absolute; inset: auto 0 0 0; z-index: 1;
  width: 100%; height: 70%; object-fit: cover; object-position: center bottom;
  /* funde a borda de cima da imagem com o fundo */
  -webkit-mask-image: linear-gradient(to bottom, transparent 0, #000 18%);
          mask-image: linear-gradient(to bottom, transparent 0, #000 18%);
}
/* gravuras sobre papel: deixa o "branco" da imagem sumir no fundo */
.lf--paper .lf__scene { mix-blend-mode: multiply; }

.lf__legal {
  position: relative; z-index: 2; display: flex; gap: 1.5rem; justify-content: flex-end;
  padding: 1.5rem clamp(1.5rem, 8vw, 9rem); font-size: .8125rem;
}
.lf__legal a { color: var(--lf-muted); }

@media (max-width: 760px) {
  .lf__info { grid-template-columns: 1fr; gap: 2.5rem; }
  .lf__cols { grid-template-columns: repeat(2, 1fr); }
  .lf__scene { height: 48%; object-position: 60% bottom; }
}
```

**Extras por estilo**
- **Grade tracejada (QED):** colunas com `border-left: 1px dashed rgba(0,0,0,.25)` que descem até a ilustração; texto centralizado em cada coluna.
- **Grade de células (Kenzan):** links em `display:grid` com bordas de 1px entre células (Loja / Serviço / Empresa / Visite / Escreva / Siga) e newsletter embaixo.
- **Grão de papel:** pseudo-elemento com PNG de ruído a 5–8% (`mix-blend-mode: multiply`).
- **Logo tipográfico gigante (Kenzan):** nome ou ideograma em 8–12 vw no topo da coluna de info.
- **Pixel art (Phosphor):** `image-rendering: pixelated`, fonte mono (*JetBrains Mono*, *VT323* para o título) em todo o rodapé, labels em caixa alta.

## Movimento (opcional, sutil)

| Efeito | Como | Valores |
|---|---|---|
| Parallax da cena | `translateY` de 0 a -6% enquanto o rodapé entra na tela | scrub |
| Fumaça, nuvens, névoa | camada PNG separada deslizando lentamente | 20–40 s, infinito |
| Pássaros, pétalas, dentes-de-leão | 3 a 6 elementos SVG com trajetória curva | 8–14 s, desencontrados |
| Tela "viva" (CRT, relógio) | hora real no monitor, scanlines, piscar do cursor | 1 s |
| Entrada da info | colunas com `opacity` + `translateY(12px)` | 0.6 s, stagger de 80 ms |

Desligue tudo com `prefers-reduced-motion: reduce`.

## Acessibilidade e performance

- A ilustração é decorativa: `alt=""`. Se carregar significado (ex.: endereço desenhado), descreva em texto.
- **Contraste:** o texto fica só sobre a área lisa. Se houver legal sobre a imagem, use um gradiente local por trás (`linear-gradient(transparent, rgba(0,0,0,.35))`) ou um fundo sólido.
- Links com alvo de pelo menos 24 × 24 px e foco visível.
- Imagem em **AVIF/WebP**, com `srcset` (1280 / 1920 / 2560), `loading="lazy"` e menos de 400 KB no desktop. Gravura e pixel art comprimem muito bem em PNG-8/AVIF.
- No mobile, reduza a altura da cena e reposicione o `object-position` para manter o ponto focal.

## Checklist

- [ ] A ilustração resume a metáfora da marca (não é paisagem aleatória)
- [ ] Um único estilo de ilustração, coerente com o resto do site
- [ ] Terço superior limpo; texto sempre sobre área lisa e com contraste AA
- [ ] Frase-metáfora de 1 ou 2 linhas
- [ ] No máximo 3 colunas e 5 links por coluna
- [ ] A cena sangra nas laterais e embaixo, sem moldura
- [ ] Testado em 360 px de largura e com `prefers-reduced-motion`
- [ ] Imagem otimizada e com licença ou autoria própria

## Combine com

Qualquer skill de `web-design/estilos/` (o rodapé herda paleta e fontes do estilo escolhido), `make-interfaces-feel-better` para o polimento e `evitar-template-generico` no final.
