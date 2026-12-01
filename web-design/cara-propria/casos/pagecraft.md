---
name: PageCraft
colors:
  bg: "#f4f4f2"
  panel: "#ffffff"
  panel-2: "#f7f7f5"
  line: "#e6e4e0"
  line-2: "#d6d3ce"
  ink: "#1b1a18"
  ink-2: "#57534e"
  ink-3: "#9a958f"
  accent: "#2563eb"
  danger: "#dc2626"
  ok: "#16a34a"
  dark-bg: "#0e0e10"
  dark-panel: "#17171a"
  dark-accent: "#4f83ff"
---

# Design System: PageCraft

> **Caso real.** Editor visual de landing page que abre no navegador (estilo
> Elementor/Figma), com IA só para o que o editor não faz. É o caso "ferramenta":
> aqui o design certo é o que some, porque quem tem que aparecer é a página do
> usuário. E é o caso que mostra como levar o DNA de design para dentro de uma
> ferramenta que edita páginas de outras pessoas.


![print](../prints/pagecraft-editor-1440.jpg)

## 1. Atmosfera

Mesa de trabalho neutra, quase sem cor. Painéis brancos sobre cinza morno, borda
fina, sombra só no que flutua. Um azul de ação. Interface reconstruída do zero
(a anterior, com cara de "neon", ficou como legado).

## 2. Tokens

```css
--bg: #f4f4f2;  --panel: #ffffff;  --panel-2: #f7f7f5;
--line: #e6e4e0;  --line-2: #d6d3ce;
--ink: #1b1a18;  --ink-2: #57534e;  --ink-3: #9a958f;
--accent: #2563eb;  --accent-ink: #fff;  --accent-soft: rgba(37,99,235,.1);
--danger: #dc2626;  --ok: #16a34a;
--radius: 8px;
--shadow-pop: 0 12px 32px -12px rgba(20,18,15,.28), 0 2px 6px rgba(20,18,15,.06);
--font: 'Inter', ui-sans-serif, system-ui, sans-serif;
--mono: 'JetBrains Mono', ui-monospace, monospace;   /* 11,5px nos valores */
```

Escuro: `#0e0e10` / `#17171a` / `#1d1d21`, linhas `#2a2a2f` / `#3a3a41`, acento
`#4f83ff`, sombra pop mais densa.

Inter aqui é escolha, não preguiça: ferramenta densa, 13–14px, raio único de 8px.
O que tira a cara de IA é o neutro morno (`#f4f4f2`, não `#f9fafb`), a tinta
marrom-escura e a sombra só em pop-over.

## 3. Regras de ferramenta

- **Tudo que dá para fazer sem IA é feito sem IA.** A IA é botão para o que a
  pessoa não consegue sozinha.
- Painéis que escondem (pílula na borda). Seções do inspetor fechadas por padrão:
  a página fica no centro.
- Campos numéricos que arrastam (como no Figma).
- Valores em mono 11,5px.

## 4. O DNA de design da página

Quando a IA troca um elemento, ela não vê a conversa: vê só o elemento e o **DNA
de design** lido da página (cores por papel: fundo, texto, botão, card; par de
fontes; raio; espaço). É a mesma ideia do DESIGN.md em miniatura: o estilo vira
dado, e qualquer agente segue.

O tema se aplica em qualquer página lendo os papéis das cores (fundo, texto,
botão, card) e reescrevendo `<style>`, `:root` e `style=` por papel, não por hex.

## 5. Tirar slop (verificador embutido)

Painel com 32 regras rodando na página renderizada (visual, texto PT/EN,
acabamento); 25 têm conserto automático, "Corrigir tudo" em até 3 passadas vira
um único desfazer. Contraste lido do que está de fato atrás do texto
(`elementsFromPoint`, camadas irmãs, pseudo-elementos). Regras sem conserto
(propaganda, prova social, exemplo esquecido) só apontam. Mesma filosofia do
passo 7 da skill: medir no renderizado, não no código.

## 6. Efeitos

36 efeitos (texto, bloco, seção) sem biblioteca, cada um com ajustes, salvos como
atributo e rodando no site publicado por um runtime embutido. Tudo que um efeito
mexe volta ao estado original quando para. Movimento respeita
`prefers-reduced-motion`.
