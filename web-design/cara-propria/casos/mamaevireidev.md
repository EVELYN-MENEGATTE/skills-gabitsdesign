---
name: Mamãe Virei Dev
colors:
  ceu: "#1677d4"          # ação, céu do afresco
  ceu-fundo: "#0d58b0"
  ceu-claro: "#5aa6ee"
  ceu-noite: "#08326a"
  marmore: "#efe6d6"      # fundo
  marmore-2: "#e5d8c1"
  marmore-3: "#d6c4a6"
  marmore-borda: "#cdb995"
  tinta: "#0c0c0c"
  tinta-2: "#3b3631"
  tinta-3: "#7a7067"
  creme: "#f3e7cc"
  dourado: "#d4b264"
  papel: "#fbf8f1"
  vermelho-fita: "#e01b2b"
---

# Design System: Mamãe Virei Dev

> **Caso real.** Site de ranking de projetos de devs (mamaevireidev.com.br), com
> fórum (Ateneu) e área logada (Olimpo). É o caso mais teatral dos cinco: mostra
> até onde dá para levar um mundo sem cair em enfeite, porque cada peça da
> metáfora responde uma pergunta do visitante.

![home](../prints/mamaevireidev-home-1440.jpg)
![projeto](../prints/mamaevireidev-projeto-1440.jpg)

## 1. Atmosfera

Um Olimpo pintado a óleo: céu azul de afresco com nuvens creme, terraço de
mármore, luz dourada de fim de tarde, papel rasgado por cima da pedra, letras
entalhadas. Tudo que é "impresso" leva grão de papel. Trava escrita: **mármore,
papel rasgado, serifa; nada de vidro escuro nem cara de IA**.

## 2. Cores

| Token | Valor | Papel |
|---|---|---|
| `--ceu` | `#1677d4` | ação, link, seleção de texto, céu |
| `--marmore` | `#efe6d6` | fundo da página |
| marmore 2 / 3 / borda | `#e5d8c1` / `#d6c4a6` / `#cdb995` | pedra em degraus, friso, bordas |
| `--tinta` | `#0c0c0c` | texto |
| tinta 2 / 3 | `#3b3631` / `#7a7067` | apoio e rótulo (marrom, não cinza) |
| papel | `#fbf8f1` | folha de leitura |
| vermelho fita | `#e01b2b` | fita rasgada riscando uma palavra, botão de chamada única |

Os cinzas são marrons: tinta 2 e 3 puxam para a terra da pedra. É por isso que
nada parece Tailwind padrão.

## 3. Tipografia

Cinco famílias, cada uma com papel fixo e escrito no `tailwind.config`:

| Família | Papel |
|---|---|
| **Montserrat** (display, extra-bold, `leading-[0.98]`, `tracking-[-0.035em]`) | títulos |
| **Roboto** | texto de leitura, 17px, sempre em folha branca |
| **Newsreader** (serifa) | copy editorial no centro do hero |
| **Oswald** (condensada de estádio) | botões e placar, maiúsculas, tracking +0,06em |
| **Cinzel** | o mito: letras entalhadas na pedra, nomes do Panteão |

Rótulo: 11px, 600, maiúsculas, tracking +0,18em. Escala 1,25 a partir de 17px
(11 · 14 · 17 · 21 · 27 · 33 · 42 · 52 · 65 · 81). Título do hero calculado pela
fórmula (52px no celular, 81px no desktop, `clamp`). Dentro do Olimpo a tipografia
é a do painel (Montserrat/Roboto/Cinzel), com faixa no topo.

## 4. Materiais feitos com CSS

- **Grão de papel:** `::after` com SVG `feTurbulence` (fractalNoise .85, 3
  oitavas) a 32% em `multiply`, cor puxada para a terra. Versão clara a 18% em
  `soft-light`.
- **Pedra:** brilho radial no meio + quatro veios em `linear-gradient` finos com
  cor `rgba(140,118,84,.1–.16)` em ângulos diferentes + degradê `#e9dfcb → #d9ccb1`
  + sombra interna. Por cima, outro grão.
- **Friso:** faixa de mármore com grega desenhada em SVG repetida na borda de
  baixo, sombra interna em cima (o sulco) e linha clara embaixo.
- **Letra entalhada:** Cinzel com miolo em degradê, luz embaixo e sombra em cima.
- **Papel rasgado:** `clip-path: polygon(...)` com 15–25 pontos irregulares. A
  fita vermelha que risca uma palavra usa o mesmo truque.
- **Carimbo:** máscara de ruído sobre o texto para falhar como tinta de carimbo.
- **Nuvens:** `radial-gradient` branco com desfoque de 6px, derivando 3% em 60s
  (só sem `reduced-motion`).
- **Sombra de recorte:** `drop-shadow(0 18px 30px rgba(6,34,77,.35))` — sombra
  azul do céu, não cinza.
- **Colunas:** capitel, equino, fuste e base desenhados em CSS; o rodapé são
  colunas caídas na grama.

## 5. Componentes

- **Botão:** pílula (`rounded-full`), `px-5 py-3`, Oswald 15px maiúsculas,
  `active:scale-[0.97]`, transição só de transform, fundo, sombra e cor (150ms).
- **Placa de latão** e **placa com moldura** para rótulos de seção.
- **Ficha** de projeto com aba de papel e rasgo no topo.
- **Plaqueta** de placar que vira como relógio de aeroporto (50–170ms por face).
- **Medalha bloqueada:** apagada, para a coleção pedir para ser completada.

## 6. Composição: a página do projeto

Metáfora: **o salão do projeto no Olimpo.**

| Capítulo | Função | Pergunta | Eixo / colunas | Porquê |
|---|---|---|---|---|
| Hero (cena) | fisgar | "o que é e vale o clique?" | texto 7/12 + trono 5/12; celular: CTA antes do trono | Visitar com 48px na 1ª dobra a 360×640 |
| Friso de números | provar | "tem gente usando?" | 4 números com fio vertical, Oswald 42px | sobrepõe o hero em −40px (costura) |
| A escalada | provar | "está subindo?" | cabeçalho 7/5 + bento 8/4 (gráfico + 30 dias) | cards que mostram, nada de ícone solto |
| Pedestais | orgulho | "já ganhou algo?" | pódio de 3 alturas, o melhor no meio | escala hierárquica |
| Estante | curiosidade | "quanto conquistou?" | grade 6 (3 no celular), faltantes apagados | progresso visível |
| A história | explicar | "quem fez e por quê?" | folha branca rasgada, 66ch, fotos em pilha deslocada | leitura em Roboto 17px no branco |
| Chamada final | chamar | "e agora?" | painel de céu centrado | o céu do hero volta (rima) |

Costuras: o friso morde o hero; a escalada abre com o fio do gráfico; os
pedestais nascem do mesmo mármore do friso; a folha da história é papel rasgado
sobre a pedra; a chamada final é o céu do hero voltando.

## 7. Prova

Só dado real do banco: cliques, curtidas, comentários, posições semanais,
emblemas, impulsos. Nada inventado. Sem prova, sem seção.

## 8. Imagem

Pinturas da marca (terraço, trono do Hall da Fama). A capa do dono do projeto
entra atrás de um véu azul à esquerda. Prompt de capa em
`../referencias/07-imagem-e-icone.md`.

## 9. Movimento

Itens do ranking sobem 14px em 520ms `cubic-bezier(.2,.8,.2,1)`; cartões giram
em 220ms; nuvem deriva 60s. Tudo dentro de `prefers-reduced-motion:
no-preference`.

## 10. Medidas

Público amplo, aparelho médio: corpo 17px, mínimo 13px, alvo 44px, CTA 48px,
contraste 4,5:1, ≤ 5 opções por tela, primeira carga ≤ 1200 KB, JS ≤ 250 KB,
LCP ≤ 2,5s, vídeo de fundo proibido no celular.
