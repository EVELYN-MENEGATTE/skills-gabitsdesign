---
name: Garimpo
colors:
  fundo: "#f5f6f8"
  superficie: "#ffffff"
  rebaixo: "#eef0f3"
  tinta: "#0f1419"
  tinta-2: "#3d4450"
  tinta-3: "#6b7280"
  linha: "#e3e6eb"
  linha-forte: "#cdd2da"
  acao: "#1b1f26"
  acao-forte: "#000000"
  acao-suave: "#eef1f6"
  ok: "#15803d"
  alerta: "#a15c07"
  erro: "#c0262d"
  info: "#3e63dd"
  marca-ouro: "#e9b43c"
  dark-fundo: "#0d0f12"
  dark-superficie: "#15181d"
  dark-rebaixo: "#1b1f25"
  dark-tinta: "#eceef2"
---

# Design System: Garimpo

> **Caso real.** Painel de prospecção 24/7 (leads, conversas no WhatsApp,
> follow-up, lista negra). Open source, roda em Mac, Windows, Linux, VPS. É o
> caso "seco": prova que dá para ter cara própria quase sem cor, sem sombra
> decorativa e sem gradiente.


![esteira](../prints/garimpo-esteira.jpg)
![visão geral](../prints/garimpo-inicio.jpg)

## 1. Atmosfera

Papel técnico. Neutro levemente frio, tinta quase preta, uma cor de ação que é a
própria tinta (grafite). Cor de estado só para estado. Números e chaves em mono,
como instrumento. Trava escrita: **sem sombra decorativa, sem gradiente, sem
vidro: borda de 1px separa**. E: **identidade própria; nada das cores nem da
composição do Mamãe Virei Dev**.

A marca é um mascote dourado (`#e9b43c`) sobre quadrado grafite em degradê
(`#2b313b → #0f1217`), raio 16 em 64. O dourado só aparece na marca.

## 2. Cores

| Token | Claro | Escuro | Papel |
|---|---|---|---|
| `--fundo` | `#f5f6f8` | `#0d0f12` | mesa |
| `--superficie` | `#ffffff` | `#15181d` | caixa |
| `--rebaixo` | `#eef0f3` | `#1b1f25` | campo, chip de ícone |
| `--tinta` / `-2` / `-3` | `#0f1419` / `#3d4450` / `#6b7280` | `#eceef2` / `#b5bbc5` / `#858c98` | texto |
| `--linha` / `-forte` | `#e3e6eb` / `#cdd2da` | `#262b33` / `#363c46` | bordas |
| `--acao` | `#1b1f26` | `#eceef2` | botão primário (inverte no escuro) |
| `--ok` | `#15803d` | `#4ade80` | estado |
| `--alerta` | `#a15c07` | `#f0b45a` | estado |
| `--erro` | `#c0262d` | `#f38b8b` | estado |
| `--info` / `--foco` | `#3e63dd` | `#8ea6ff` | link, foco, sobrelinha |

Cada estado tem `-suave` (claro: tom pastel; escuro: tom fundo, ex. `#13251a`).
Escuro por `prefers-color-scheme` respeitando `data-tema="claro"`, e forçado por
`data-tema="escuro"`.

## 3. Tipografia

- **Bricolage Grotesque Variable** (`font-display`, `font-optical-sizing: auto`):
  h1/h2/h3, peso 600, tracking −0,022em (h1 −0,032em), `text-wrap: balance`.
- **Instrument Sans Variable**: texto, 15px / 1,5.
- **IBM Plex Mono** 400/500: `.num` (tabular, tracking −0,02em), chaves, `kbd`,
  código.
- Parágrafo com `text-wrap: pretty`. Rótulo 12px/500 tinta 3. Sobrelinha 12px/600
  maiúsculas, tracking +0,08em, cor info.

## 4. Componentes

- **Caixa:** superfície, borda 1px linha, raio 16, `--sombra` mínima. Clicável:
  hover borda forte + sombra alta + sobe 1px em 160ms (só com hover real).
- **Chip de ícone:** 40×40 (32 no pequeno), raio 12/10, fundo rebaixo, anel interno.
- **Botão:** 38px (sm 30, lg 46), raio 10 (7, 12), 14px/600. Ação com brilho
  interno de 1px. Linha, fantasma, perigo. `:active scale(.98)`.
- **Campo:** 42px, raio 10, borda forte, foco com anel de 3px info suave. Select
  com seta SVG própria.
- **Selo:** pílula 22px, 12px/500, suave + cor cheia.
- **Tabela:** 14px, th 12px tinta 3, hover em `color-mix` do rebaixo.
- **Gaveta:** entra da direita (no celular, de baixo), 260ms
  `cubic-bezier(.22,1,.36,1)`, `--sombra-gaveta: -24px 0 64px -24px`.
- **Hachura:** linhas diagonais de 1px a cada 7px no fundo do card, sumindo de um
  canto com máscara radial. Textura de papel técnico quase invisível.
- Menu lateral de 264px.

## 5. Foto

`--foto-filtro: brightness(1.16) saturate(.85) contrast(.94)` no claro,
`brightness(.78) saturate(.85) contrast(1.02)` no escuro: foto de lead de qualquer
origem fica com a mesma cara.

## 6. Movimento

Entrada 180ms `translateY(4px)`; fundo 200ms; gaveta e expandir 260ms
(`grid-template-rows`). Tudo dentro de `prefers-reduced-motion: no-preference`.

## 7. Regra de layout

`.grid > * { min-width: 0 }`: filho de grade nunca empurra a página para o lado
(tabela, código, link longo).
