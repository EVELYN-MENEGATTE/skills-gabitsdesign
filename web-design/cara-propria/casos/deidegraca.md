---
name: deidegraca
colors:
  bg: "#070709"
  ink: "#fafafa"
  ink-2: "#a1a1aa"
  ink-3: "#71717a"
  gold: "#e9b43c"
  gold-2: "#f2c55c"
  line: "rgba(255,255,255,0.1)"
  fita: "#e01b2b"
---

# Design System: deidegraca.com.br

> **Caso real.** A vitrine de todos os projetos (o que é vendido, o que é dado de
> graça e quem está no pódio). É o caso **escuro** da coleção e mostra um truque
> que vale ouro: uma página que vende vários produtos, onde cada vitrine usa a
> roupa do produto dela.

![deidegraca](../prints/deidegraca-1440.jpg)

## 1. Atmosfera

Noite. Fundo quase preto `#070709`, um único dourado `#e9b43c` (o mesmo do
mascote do Garimpo), e uma estátua do Cristo Redentor de óculos escuros com luz
dourada por trás, de braços abertos sobre as três colunas. A piada da página está
na tipografia: "Eu dei ~~de graça~~" riscado com fita vermelha rasgada. Humor
com uma ideia só, executado com capricho, não com dez piadas.

## 2. Cores

| Token | Valor | Papel |
|---|---|---|
| `--bg` | `#070709` | fundo (preto azulado, nunca `#000`) |
| `--ink` / `-2` / `-3` | `#fafafa` / `#a1a1aa` / `#71717a` | texto |
| `--gold` / `-2` | `#e9b43c` / `#f2c55c` | a única cor: "de graça", números, sobrelinha, selo R$0 |
| `--line` | branco a 10% | divisórias |
| fita | `#e01b2b` | o risco rasgado, uma vez |

## 3. Tipografia

- **Bricolage Grotesque** com eixo de largura (`wdth 75..100`) e tamanho óptico:
  o título gigante condensado.
- **Source Sans 3**: texto.
- **Geist Mono**: navegação numerada (`01 vendo · 02 grátis · 03 pódio`),
  sobrelinhas e números. É a voz de "terminal" da página.
- Oswald, Montserrat e Newsreader entram **só dentro da vitrine do Mamãe Virei
  Dev**, porque são as fontes dele.

## 4. O truque: cada vitrine com a roupa do seu produto

Três colunas, três mundos, uma página:

| Coluna | Tokens | Mundo |
|---|---|---|
| ← O que eu vendo | `--k-*`: escuro `#0d0d0d`, superfície `#1a1a1a`, acento que troca por nicho (`#a3401b` barbearia, `#b45309` pet, `#9e3f5c` estética) | o sistema real, navegável, com abas de nicho e a barra de endereço `suamarca.com.br` |
| O que eu dou de graça | os tokens da página (preto + dourado + mono) | abas com o ícone de cada projeto, selos BÔNUS / NOVO, print real |
| Quem tá no pódio → | `--m-*`: papel `#fbf8f1`, borda `#dccfb6`, azul `#1677d4`, vermelho `#e01b2b` | o pódio ao vivo do Mamãe Virei Dev, com papel rasgado e contador |

Regra: os tokens de cada produto ficam num prefixo próprio (`--k-`, `--m-`) e
só valem dentro do bloco dele. A página não mistura; ela **emoldura**.

## 5. Composição

- Navegação numerada em mono, centralizada; à direita, contador "lá ele" e os
  ícones de X e GitHub.
- Sobrelinha em mono dourado ("calma, lá ele —") em cima do título.
- Título partido em dois lados da estátua: a imagem fica **dentro** da frase.
- Três números grandes (projetos, estrelas, R$ 0) com rótulo em mono maiúsculo.
- Rótulos de coluna com seta indicando a direção (`← o que eu vendo`, `quem tá
  no pódio →`): a leitura vira um percurso.
- Medidas com container queries (`100cqh`) e `min()` para a estátua caber em
  qualquer tela sem cortar o rosto.

## 6. O que tirar daqui

- Página escura bem feita = um fundo, uma cor, uma luz.
- Humor é estrutura, não enfeite: um risco, uma palavra, uma imagem.
- Vender vários produtos numa página só: emoldure cada um com a roupa dele, em
  tela real, e deixe a página-mãe neutra.
