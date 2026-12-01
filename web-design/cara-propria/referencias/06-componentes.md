# 06. Componentes

Medidas tiradas do Garimpo, do Pega Oferta e da Central. Todas usam só tokens.
Em tela de toque, tudo que é clicável sobe para ≥ 44px de alvo (com padding ou
`::after` invisível, sem mudar o visual).

## Botão

| Variante | Visual |
|---|---|
| ação | fundo `--acao`, texto `--acao-texto`, brilho interno `0 1px 0 rgba(255,255,255,.12) inset` + sombra curta `0 1px 2px rgba(tinta,.2)` |
| linha | fundo superfície, borda `--linha-forte`; hover: borda `--tinta-3` |
| fantasma | só texto tinta 2; hover: fundo `--rebaixo` |
| perigo | superfície, borda forte, texto `--erro`; hover: borda erro |

| Tamanho | Altura | Padding | Fonte | Raio |
|---|---|---|---|---|
| sm | 30–32px | 0 10–14px | 13px | 7–8px |
| md | 38–44px | 0 16–24px | 14–15px | 10–12px |
| lg / CTA | 46–48px | 0 22–32px | 15–16px | 12px |

- `gap: 8px` entre ícone e texto. `white-space: nowrap`.
- `:active { transform: scale(.98) }`. Desabilitado: opacidade .45 + `pointer-events: none`.
- Transição só das propriedades que mudam (`background-color, border-color, color, transform` 120ms ease-out). Nunca `transition: all`.
- Texto do botão diz o que acontece ("Salvar ficha", "Ver no mapa"), nunca "Enviar" ou "Clique aqui".
- Um primário por área. O segundo vira linha ou fantasma.

## Campo

- Altura 42–44px, padding 0 13–16px, raio 10–12px, borda `--linha-forte`, fundo superfície, fonte 15px (16px no celular, senão o iOS dá zoom).
- Foco: borda `--foco` + anel `0 0 0 3px var(--info-suave)`.
- Placeholder tinta 3 a 80%. Placeholder nunca substitui rótulo.
- `select` sem aparência nativa, com seta SVG de traço 1,5 na tinta 3.
- Rótulo em cima, 13px, peso 500. Erro embaixo, 13px, cor erro, com o que fazer.

## Selo / badge / chip

- Selo de estado: pílula 22px de altura, padding 0 8px, 12px peso 500, fundo `-suave` + texto na cor cheia do estado.
- Chip de filtro com contador: raio 12px, padding 10px 16px, contador em pílula dentro.
- Chip de ícone: quadrado 40px (32px no pequeno), raio 12px, fundo rebaixo, anel interno `inset 0 0 0 1px var(--linha)`.

## Número

```css
.num { font-variant-numeric: tabular-nums; letter-spacing: -0.02em; }
.rotulo { font-size: 12px; font-weight: 600; letter-spacing: .06em; text-transform: uppercase; color: var(--tinta-3); }
```

Variação em chip ▲/▼. Comparação em uma linha. Ver `05-composicao.md`.

## Card / caixa

- `min-width: 0` sempre (filho de grade não empurra a página).
- Fundo superfície, raio 16px.
- Escolha uma: **borda 1px `--linha` + `--sombra` mínima** (Garimpo) **ou** **sombra
  macia sem borda** (Central, Pega Oferta). Nunca sombra pesada + borda colorida.
- Card clicável (`caixa-viva`): hover sobe 1px, borda forte, sombra alta, 160ms.
  Só com `@media (hover: hover)`.
- Painel com cabeçalho: cabeçalho 52px (título 15px/600 + uma ação), corpo 20px.
- Nunca card dentro de card.

## Tabela

- 14px, `border-collapse: collapse`.
- `th`: 12px, peso 500, tinta 3, à esquerda, padding 10px 14px, linha embaixo.
- `td`: padding 11px 14px, linha embaixo, última linha sem linha.
- Hover da linha: `color-mix(in oklab, var(--rebaixo) 50%, transparent)`.
- Número à direita, `tabular-nums`. Status como ponto colorido + texto, não selo gigante.
- No celular: a tabela vira lista de linhas com os 2–3 campos que importam, ou rola dentro do próprio contêiner (nunca a página).

## Gaveta / sheet

- Lateral à direita, até 440px, `--sombra-gaveta`.
- Entra com `translateX(32px) → 0` + opacidade, 260ms `cubic-bezier(.22,1,.36,1)`. No celular vira folha de baixo (`translateY(40px)`).
- Fundo escurece em 200ms ease-out.
- Fecha com Esc, clique fora e botão visível.

## Estado vazio

- Ícone em círculo 64px sobre `--acao-suave`, título 15px/600, uma linha de apoio, **uma** ação.
- Diz o que vai aparecer ali e como fazer aparecer. Nunca "Nenhum dado encontrado".
- Opcional: hachura no fundo do card, sumindo de um canto (textura de papel técnico).

## Avatar

- Foto redonda 40px. Sem foto: iniciais sobre `--acao-suave` (ou `--chefe-suave`).

## Interruptor

- 44×24, ligado na cor de ação, Radix ou `<button role="switch">`.

## Link, tecla, código

```css
.link { color: var(--info); text-decoration: underline; text-decoration-color: color-mix(in oklab, var(--info) 35%, transparent); text-underline-offset: 3px; }
.kbd  { font-family: var(--font-mono); font-size: 12px; padding: 1px 6px; border-radius: 5px; border: 1px solid var(--linha-forte); background: var(--rebaixo); }
.codigo { font-family: var(--font-mono); font-size: 13px; background: var(--rebaixo); border: 1px solid var(--linha); border-radius: 8px; padding: 12px 14px; overflow-x: auto; }
```

## Foco e seleção

```css
:focus-visible { outline: 2px solid var(--foco); outline-offset: 2px; }
::selection { background: var(--info-suave); color: var(--tinta); }
```
