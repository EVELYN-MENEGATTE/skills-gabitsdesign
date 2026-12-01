---
name: Pega Oferta
colors:
  fundo: "#f7f5f0"
  superficie: "#ffffff"
  rebaixo: "#efeae2"
  tinta: "#181614"
  tinta-2: "#57524b"
  tinta-3: "#857e75"
  linha: "rgba(24,22,20,0.08)"
  linha-forte: "rgba(24,22,20,0.16)"
  fogo: "#b45309"
  fogo-forte: "#92400e"
  fogo-suave: "#f5ede4"
  acao: "#1c1917"
  ok: "#15803d"
  erro: "#be123c"
  dark-fundo: "#121110"
  dark-superficie: "#1b1917"
  dark-fogo: "#c97a40"
---

# Design System: Pega Oferta

> **Caso real.** Painel que caça ofertas, monta a esteira de postagem e manda
> para grupos e canais. Usa a mesma dupla de fontes do Garimpo e não se parece
> com ele: prova que material, luz e jeito de mostrar número bastam para mudar a
> cara.


![esteira e fila](../prints/pega-oferta-fila.jpg)
![início](../prints/pega-oferta-inicio.jpg)

## 1. Atmosfera

Editorial quente. Off-white de papel jornal com listras diagonais sutis, cards
elevados sem borda dura, display pesada + texto humanista, terracota como marca.
Trava escrita: **cor de acento terracota fosco, super discreto, zero neon**. A
ação é grafite ("sem cansar a vista"); o laranja é marca, não botão.

## 2. Cores

| Token | Claro | Escuro | Papel |
|---|---|---|---|
| `--fundo` | `#f7f5f0` | `#121110` | papel |
| `--superficie` | `#ffffff` | `#1b1917` | card |
| `--rebaixo` | `#efeae2` | `#25221f` | campo, etiqueta |
| `--tinta` / `-2` / `-3` | `#181614` / `#57524b` / `#857e75` | `#f5f3ef` / `#bdb6ac` / `#8c857b` | texto (cinzas quentes) |
| `--linha` / `-forte` | tinta a 8% / 16% | branco quente a 8% / 16% | bordas como transparência |
| `--fogo` | `#b45309` | `#c97a40` | marca, acento |
| `--acao` | `#1c1917` | `#f5f3ef` | botão |
| `--listra-fundo` | tinta a 2,6% | branco a 2,5% | listra diagonal do fundo |

**Cor por seção do menu** (fundo suave + texto cheio): Início laranja, Fontes
azul, Ofertas rosa, Esteira âmbar, Grupos verde, Cupons roxo, VIP ciano, Monitor
índigo, Ajustes neutro. No escuro viram transparência (`rgba(59,130,246,.18)`)
com texto mais claro. É a mesma mecânica dos chefes da Central: entidade com cor
fixa, aplicada só no ícone e no selo dela.

Aliases (`--background`, `--surface`, `--accent`...) mantêm compatível com
componentes de outro sistema sem duplicar valor.

## 3. Tipografia

- **Bricolage Grotesque Variable**: display, tracking −0,03em, optical sizing.
- **Instrument Sans Variable**: texto, 15px / 1,5, `tabular-nums` no body todo.
- **Números na mesma família humanista com largura tabular, nunca mono.** É a
  diferença de temperatura em relação ao Garimpo.
- Etiqueta de seção: pílula neutra (rebaixo + tinta 2), 11px/700, maiúsculas,
  tracking +0,06em, padding 4px 12px. Sem laranja neon.

## 4. Fundo

```css
background-color: var(--fundo);
background-image: repeating-linear-gradient(135deg, var(--listra-fundo) 0 1px, transparent 1px 11px);
background-attachment: fixed;
```

## 5. Profundidade

Cards de raio 18px elevados por sombra, sem borda cinza dura:

```css
--sombra:      0 1px 2px rgba(24,22,20,.04), 0 6px 20px -10px rgba(24,22,20,.09);
--sombra-card: 0 2px 6px -1px rgba(24,22,20,.04), 0 14px 32px -14px rgba(24,22,20,.11);
--sombra-alta: 0 8px 28px -8px rgba(24,22,20,.14);
```

Sombra na cor da tinta quente, nunca preto. `--fogo-glow: none` (o glow existia e
foi desligado de propósito).

## 6. Layout

Menu lateral 264px. `.grid > * { min-width: 0 }`. Foco 2px na cor de foco,
offset 2px.
