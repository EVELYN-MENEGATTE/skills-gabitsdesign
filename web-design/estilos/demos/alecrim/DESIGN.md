---
name: Alecrim
description: Cosmética botânica em pequenos lotes — editorial claro com gravuras em traço único
colors:
  papel: "#f4f0e8"
  papel-2: "#ebe5d9"
  folha: "#fbf9f4"
  tinta: "#1f1b16"
  texto: "#3d3730"
  apoio: "#6b6359"
  salvia: "#5e6b4e"
  salvia-escura: "#4f5a41"
  mata: "#1d2a24"
  ambar: "#b9772a"
  ouro-claro: "#d9b77a"
  salvia-clara: "#c9d1b8"
  salvia-nevoa: "#b9c2ad"
  salvia-acende: "#cfd8c0"
  linha-mata: "#c7cdbf"
  erro: "#8a3324"
  vidro-ambar: "#d8944a"
  liquido-mel: "#c29048"
typography:
  display:
    fontFamily: "Fraunces, Georgia, serif"
    fontSize: "clamp(52px, 7vw, 108px)"
    fontWeight: 300
    lineHeight: 0.96
    letterSpacing: "-0.04em"
  titulo:
    fontFamily: "Fraunces, Georgia, serif"
    fontSize: "clamp(36px, 4.4vw, 68px)"
    fontWeight: 300
    lineHeight: 1.05
    letterSpacing: "-0.03em"
  card-titulo:
    fontFamily: "Fraunces, Georgia, serif"
    fontSize: "34px"
    fontWeight: 400
    lineHeight: 1
  corpo:
    fontFamily: "Hanken Grotesk, system-ui, sans-serif"
    fontSize: "17px"
    fontWeight: 400
    lineHeight: 1.6
  apoio:
    fontFamily: "Hanken Grotesk, system-ui, sans-serif"
    fontSize: "14px"
    fontWeight: 400
    lineHeight: 1.5
rounded:
  pill: "999px"
  card: "20px"
  bloco: "16px"
  campo: "10px"
  foto: "12px"
  bloco-2: "14px"
  cartao: "18px"
  miudo: "4px"
spacing:
  lado: "max(5vw, 20px)"
  secao: "clamp(64px, 8vw, 128px)"
components:
  button-primary:
    backgroundColor: "{colors.salvia}"
    textColor: "#ffffff"
    rounded: "{rounded.pill}"
    padding: "0 24px"
    height: "50px"
  button-primary-hover:
    backgroundColor: "{colors.salvia-escura}"
  button-outline:
    textColor: "{colors.tinta}"
    rounded: "{rounded.pill}"
    padding: "0 24px"
    height: "50px"
  card-rotina:
    backgroundColor: "{colors.folha}"
    rounded: "{rounded.card}"
    padding: "10px"
  field:
    backgroundColor: "#ffffff"
    textColor: "{colors.tinta}"
    rounded: "{rounded.campo}"
    height: "50px"
---

# Design System: Alecrim

## Overview
Uma revista impressa sobre uma marca pequena do Paraná: papel creme, serifada leve com itálico em uma ou duas palavras, muito ar, fotos de produto na mesma luz de janela sobre linho, e um mundo de gravuras em traço único verde-sálvia (plantas, frasco, canteiro com araucárias). O momento de assinatura é a cena "O sérum por dentro": o frasco âmbar fixo enche enquanto as cinco plantas entram nele com a rolagem.

## Colors
### Primary
- **Sálvia `#5e6b4e`** — botões cheios, ícones, gravuras, itálicos de destaque. Hover `#4f5a41`.
### Neutral
- **Papel `#f4f0e8`** fundo principal; **Papel 2 `#ebe5d9`** seções alternadas; **Folha `#fbf9f4`** cartões e formulário.
- **Tinta `#1f1b16`** títulos; **Texto `#3d3730`** corpo; **Apoio `#6b6359`** legendas (5,2:1 no papel).
- **Mata `#1d2a24`** só na cena do frasco e no menu do celular.
### Tertiary
- **Âmbar `#b9772a` / ouro `#d9b77a`** só no líquido do frasco, nas estrelas e nas origens dentro da cena escura.
### Named Rules
- **Um acento só:** sálvia é a única cor de ação. Âmbar nunca vira botão.
- `#7a7268` só no título em dois tons (texto grande).

## Typography
Fraunces (300/400, itálico) para títulos, nomes e citações; Hanken Grotesk (400/500/600) para texto, rótulos e botões.
### Hierarchy (variáveis CSS em `:root`, uma por papel)
| Variável | Tamanho | Uso |
|---|---|---|
| `--t-display` / `--t-display-cel` | clamp 52–108 / 50–64 | h1 do hero |
| `--t-h2-xl` | clamp 38–88 | título com cápsulas ("Cada frasco feito à mão") |
| `--t-h2` | clamp 36–68 | título de seção (`.titulo`) |
| `--t-h2-s` | clamp 30–52 | títulos de bloco menores |
| `--t-h3-xl` / `--t-h3-l` / `--t-h3` | clamp 30–46 / 28–38 / 26–34 | passo do sérum / "Perguntas comuns" / nome do card |
| `--t-num` | clamp 44–64 | números (5, 300, 4,8) |
| `--t-manifesto` | clamp 22–32 | parágrafo serifado |
| `--t-h4` / `--t-h4-l` | clamp 24–28 / 22–30 | ingrediente, post, quiz |
| `--t-h5` | 21 | citação, resumo do pedido |
| `--t-lead` | clamp 17–20 | texto de abertura |
| `--t-corpo` | 17 | corpo, `--lh-corpo` 1,6 |
| `--t-small` | 15 | botões, campos, cartões |
| `--t-meta` | 13 | rótulos e metadados (mínimo do site) |

Nenhum `font-size` em px solto no CSS: tudo passa por essas variáveis. Parágrafos com `text-wrap: pretty`, títulos com `balance`.
### Named Rules
- Itálico colorido em no máximo uma parte do título, e só no hero, em "Cada frasco feito à mão", no sérum e no pedido. As outras seções têm título reto.
- Rótulo acima do título (eyebrow) só no hero ("Cuidados para o rosto, feitos com plantas"), no sérum ("Por dentro do sérum de calêndula · 30 ml") e no quiz. As outras seções começam direto pelo título.
- Nada de rótulo em caixa alta acima de título.

## Layout
- Margem lateral `max(5vw, 20px)`; seções com `clamp(64px, 8vw, 128px)` de respiro.
- Grades assimétricas (7/5, 5/6, 4/7). No celular, rotinas e avaliações viram carrossel com encaixe (86% da largura).
- Cabeçalho fixo que some a 85% do rodapé.

## Elevation & Depth
Plano. Sombras só em hover de card (`0 22px 40px -28px`), no cartão do lote e no frasco (sombra de contato no 3D).

## Shapes
Pílula para botões e etiquetas; 20 px nos cards de rotina; 16 px nos blocos de entrega; 10 px nos campos; 12 px nas fotos; cápsulas de foto dentro do título.

## Components
### Buttons
Cheio sálvia com texto branco; contorno 1 px tinta 35%. Altura 50 px (44 px no cabeçalho). Ícone do WhatsApp à esquerda quando abre conversa.
### Chips
"De manhã / À noite / Pele sensível" com ícone sobre a foto; selo "Indicada para você" sálvia.
### Cards / Containers
Card de rotina: foto 4:3 dos próprios produtos (renderizada em 3D, fundo por rotina: papel de manhã, mata à noite, sálvia-névoa para pele reativa; arquivos `img/rotina-*-3d.webp`), nome, frase de uso, passos numerados (verbo, produto, tamanho, preço), total e botão no pé.
### Inputs / Fields
50 px, borda 1 px, raio 10 px, fundo branco; borda vermelha `#8a3324` quando falta.
### Navigation
Desktop: links + "Fazer pedido". Celular: botão "Menu" abre tela cheia verde-mata com Esc e foco preso. WhatsApp flutuante no celular, escondido no topo, na cena do frasco, no formulário e no rodapé.
### O sérum por dentro (assinatura, overdrive)
Seção de 520svh com palco fixo: texto do passo à esquerda, frasco em 3D (Three.js, `js/frasco3d.js`) e cinco gravuras à direita. A planta da vez fica clara e voa até a boca do frasco (posição projetada do 3D); o líquido sobe 1/5 e o nome entra no rótulo curvo. O frasco gira até ficar de frente e, nos últimos 14% da seção, a câmera se aproxima do rótulo completo. "Pular animação ↓". O 3D só baixa perto da seção; o frasco SVG continua como reserva (movimento reduzido, sem WebGL, perda de contexto). Adicional fora do plano Plus.

## Motion
Segue o catálogo `ANIMACOES-PLUS.md` (plano Plus), com a curva `--ease`:
- Listas entram em sequência ao rolar (ingredientes com a gravura girando de leve, cartões de entrega, cartões de contato); atraso de 0,07–0,08 s, repetindo a cada 4. Títulos e parágrafos não animam.
- Fotos do diário e do pedido aparecem como cortina que sobe (`clip-path`).
- Botões afundam (`scale(.96)`); ícone do WhatsApp gira de leve no hover; seta "→" anda; ramo do logo balança.
- Ao tocar num link de WhatsApp: fundo sálvia-escuro, check e "Abrindo o WhatsApp…" por 1,8 s.
- Desktop: linha sálvia desliza sob o item do menu da seção visível.
- Celular: o topo sai ao descer e volta ao subir; o WhatsApp flutuante entra e sai com escala.
- Tudo só com a classe `js` no `<html>`; sem JS e com movimento reduzido, o conteúdo aparece direto.
- Foco: o frasco 3D. Nenhuma outra seção tem entrada ao rolar.
- Quiz: opções da pergunta nova entram da direita (320 ms, atraso total 120 ms).
- Resumo do pedido acende em sálvia (1,2 s) quando a rotina chega do quiz ou do card.
- Botões: `scale(.98)` ao pressionar. Card de rotina: fica parado no hover; só a foto aproxima (1,035).
- Movimento reduzido: sem deslocamento; cor, opacidade e borda continuam com transição de 180 ms.

## Delight
- O texto sob o formulário e a confirmação dizem quando a Marta responde, pelo horário de Colombo (seg a sex, 8h às 17h).

## Do's and Don'ts
### Do:
- Usar gravuras próprias no lugar de ícones decorativos.
- Mostrar origem e quantidade em vez de adjetivos.
- Frases curtas e diretas.
### Don't:
- Não usar gatilhos de urgência ou escassez no topo.
- Não usar mais de um acento de ação.
- Não animar a mesma entrada em todas as seções.
