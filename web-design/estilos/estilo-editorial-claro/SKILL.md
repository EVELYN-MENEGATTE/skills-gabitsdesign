---
name: estilo-editorial-claro
description: Direção visual "Editorial claro" para sites e landings, com fundo creme, serifada com itálico, ritmo calmo e fotos de uma só direção de arte. Use para lavanderia premium, skincare, clínica estética, terapeuta, advocacia, consultoria de alto padrão, agência de viagem boutique, marca de bem-estar ou serviço que vende cuidado; ou quando pedirem "editorial", "revista", "elegante e claro", "tipo maison olive/Aurelle/Harvey/Fernwell".
---

# Estilo: Editorial claro

Parece uma revista impressa bem diagramada: papel creme, serifada elegante, muita margem e frases com ritmo. Transmite cuidado, calma e critério.

**Referências estudadas:** maison olive, Aurelle (skincare), Rooted in community, Meet Thalia, Build something worth paying for, Fernwell (viagens), Harvey (advocacia), "Turn your company into a high-growth machine".

## Quando usar / quando não

- **Use** quando o cliente vende atenção e cuidado (tratar uma peça, uma pele, um caso, uma viagem) e o público decide com calma.
- **Não use** quando a pessoa chega com pressa (emergência, delivery) ou quando o produto é software complexo que precisa mostrar telas. Para isso, veja `estilo-produto-em-fragmentos`.

## DNA

### Cor
Fundo de papel, tinta quase preta, **um** acento terroso ou botânico.

```css
:root {
  --paper: #f4f0e8;     /* fundo */
  --paper-2: #ebe5d9;   /* seção alternada */
  --ink: #1f1b16;
  --muted: #7a7268;
  --line: rgba(31,27,22,.14);
  --accent: #5e6b4e;    /* sálvia; alternativas: terracota #b8572f, azul-tinta #23395b, vinho #6b2232 */
  --deep: #1d2a24;      /* bloco escuro de contraste, 1 ou 2 vezes na página */
}
```

### Tipografia
- **Display:** serifada editorial com itálico bonito: *Fraunces*, *Newsreader*, *Instrument Serif*, *Playfair Display* (só peso 400) ou *Cormorant*. Misture romano e itálico na mesma frase: "Skin, *quietly* perfected."
- **Texto:** sans humanista ou grotesca leve: *Hanken Grotesk*, *Geist*, *Figtree*, de 15 a 17 px, entrelinha de 1.6.
- **Caixa alta serifada condensada** é uma variação válida (Fernwell, Harvey): "PRIVATE JOURNEYS, PLANNED WITHOUT HURRY".
- **Títulos em dois tons:** primeira parte em `--ink`, resto em `--muted` ("SIX PRACTICES. *ONE STANDARD.*"). No máximo 2 vezes na página.

### Imagem
- **Uma direção de arte para tudo:** mesma luz (manhã difusa, janela, névoa), mesma paleta. Fotos do blog, dos depoimentos e do hero parecem da mesma sessão.
- Cortes generosos e assimétricos; foto pequena ao lado de foto grande; formato oval ou cápsula como respiro.
- **Imagem dentro do título:** foto em cápsula entre as palavras ("Cada [foto de linho] peça, cuidada [foto de mão] uma a uma").
- Ilustração em gravura ou traço fino funciona muito bem (high-growth machine: grama em gravura; versão isométrica em traço).

### Layout
- Grade de 12 colunas com bastante margem lateral (≥ 6 vw no desktop).
- Títulos podem ser centralizados no hero e alinhados à esquerda no resto.
- Seções numeradas discretas ("(01) Por que a Aura") com linha fina e um dado de confiança alinhado à direita ("Desde 2014 · 4.9 no Google").
- Cards quase sem sombra: borda `1px var(--line)` ou só a foto.

## Seções típicas

1. **Hero:** foto grande (ou paisagem) + título serifado + 1 frase + 2 CTAs (principal sólido, secundário em contorno).
2. **Promessa concreta:** um parágrafo grande que acende com a rolagem, com uma promessa que só esse cliente faz ("o valor é combinado antes de começarmos").
3. **Serviços/práticas:** grade de 3 a 6 fotos com nome em serifada sobre a imagem ou logo abaixo; ou lista em acordeão.
4. **Processo:** 3 ou 4 passos numerados em texto, sem ícone.
5. **Depoimento único e grande:** uma citação em 32–40 px, avatares para trocar de pessoa, nome + contexto ("7 dias em Kyoto & Osaka").
6. **Preço** (se houver): 2 ou 3 planos, o do meio destacado só com fundo `--deep` ou leve elevação. Mostre "a partir de".
7. **Diário/blog:** 3 cards com foto da mesma direção de arte e título serifado.
8. **CTA final + rodapé:** frase curta, e-mail sublinhado, nome grande e desbotado no fundo.

## Movimento

| Efeito | Como fazer | Valores |
|---|---|---|
| Desfoque para nitidez | `filter: blur(12px)→0`, `opacity 0→1` | 1.0–1.2 s, `cubic-bezier(.2,.7,.2,1)` |
| Foto crescendo de baixo | `clip-path: inset(100% 0 0 0)→inset(0)` ou `scale .92→1` | 1.2 s |
| Título por palavra | palavras com `translateY(40%)` + `opacity` | 60–80 ms entre palavras |
| Parágrafo que acende | palavra a palavra de `--muted` para `--ink` com scroll | scrub |
| Card que desliza sobre a foto | bloco colorido `translateX(40px)→0` sobre a imagem | 0.8 s, atraso de 0.3 s |
| Marquee de lugares/serviços | faixa infinita com separador • | 30–40 s por volta |

Movimento discreto: nada pula nem brilha. Desligue tudo com `prefers-reduced-motion`.

## Voz do texto

- Específica e tranquila: "Lavamos à mão o que a máquina estraga." / "Ateliê em Botafogo, aberto desde 2014."
- Fatos no lugar de adjetivos: endereço, ano, tamanho da equipe, prazo, o que está incluído.
- Evite "excelência", "soluções", "qualidade incomparável".

## Armadilhas

- Creme + serifada sem ideia própria vira "template de casamento". A promessa concreta e a direção de arte é que dão personalidade.
- Fotos de banco com luzes diferentes quebram o efeito revista.
- Itálico em excesso cansa. Use em uma ou duas palavras por título.
- Contraste do `--muted` sobre o creme: confira AA.

## Checklist

- [ ] Uma direção de arte única para todas as imagens
- [ ] Pelo menos uma promessa que só esse cliente pode fazer
- [ ] Serifada usada com peso leve; itálico com moderação
- [ ] Um só acento
- [ ] Depoimento com nome e contexto real
- [ ] Contato (WhatsApp, e-mail, endereço) visível sem procurar

## Combine com

`hallmark` (construção), `taste-skill` (quando o texto pesa muito), `tapa-de-ux` (revisão) e `evitar-template-generico` no final.
