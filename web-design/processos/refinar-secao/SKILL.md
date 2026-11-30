---
name: refinar-secao
description: Processo em etapas para refinar qualquer seção ou página de site (hero, portfólio, carrossel, serviços, preços, depoimentos, FAQ, rodapé, card, formulário), mudando uma camada por vez: 1 limpar, 2 texto, 3 tipografia, 4 imagem, 5 cor, 6 controles, 7 layout, 8 micro-interação e 9 efeito de assinatura (opcional). Use quando pedirem para "melhorar", "refinar", "polir", "deixar menos template", "redesenhar essa seção", "tá genérico, arruma", ou para mostrar o antes/depois de um redesign passo a passo.
---

# Refinar seção: redesign em camadas

Baseado num redesign de carrossel de portfólio feito em 9 etapas, cada uma mudando uma só coisa: Declutter → Copy → Font → Imagery → Colour → Controls → Layout → Arrow Shift Button → Cylindrical Carousel. Aqui o método foi generalizado para qualquer seção.

**Princípio:** primeiro **tirar**, depois **dizer melhor**, depois **mostrar melhor**, e só no fim **encantar**. Efeito colocado antes da limpeza vira bagunça.

## Como trabalhar

1. Identifique a seção e **o trabalho dela** em uma frase: "fazer a pessoa abrir um projeto", "fazer escolher um plano", "fazer ligar".
2. Faça as etapas **em ordem**, uma por vez. Em cada uma, mude **só aquela camada**.
3. Ao terminar cada etapa, registre: **o que mudou, por quê, e o que ficou igual**. Se for código, faça um commit por etapa (`refinar(hero): 1 limpar`).
4. Pule uma etapa se ela não tiver nada a fazer, e diga que pulou e por quê.
5. A etapa 9 é **opcional**: só faça se a pessoa pedir ou se a seção for o momento de destaque da página. Senão, ofereça no final.
6. Termine com o relatório de antes/depois (formato no fim).

---

## Etapa 1: Limpar (Declutter)

**Pergunta:** o que está aqui só porque "toda seção tem"?

Marque e remova (ou junte):
- Etiqueta/eyebrow que repete o título ("OUR PORTFOLIO" acima de "Our Featured Work").
- Subtítulo que não acrescenta informação.
- Botão secundário duplicado ("View all" no topo **e** no fim).
- Categoria, descrição e link "Saiba mais" repetidos em todo card.
- Paginação (bolinhas) quando já há setas, ou vice-versa.
- Ícones decorativos, selos, badges, divisores e números sem fonte.

**Regra:** se removido, a pessoa sente falta? Se não, sai.
**Resultado:** a seção fica com o mínimo para cumprir seu trabalho. Pode parecer "vazia". Tudo bem: as próximas etapas dão peso.

## Etapa 2: Texto (Copy)

**Pergunta:** o texto diz algo que só este cliente diria?

- Troque títulos de categoria por **conteúdo real**: "Premium Packaging Design" → **"Ostra"** (nome do projeto); "Nossos Serviços" → "O que fazemos por mês"; "Planos" → "Quanto custa".
- Títulos curtos e diretos: "Our Featured Work" → **"Selected work"**.
- CTA com verbo da ação real: "Saiba mais" → "Ver o projeto Ostra", "Pedir orçamento".
- Uma linha de descrição no máximo, com fato (cliente, ano, resultado).
- Remova adjetivos vazios (premium, inovador, excelência).

## Etapa 3: Tipografia (Font)

**Pergunta:** a fonte está trabalhando ou enfeitando?

- Tire efeitos tipográficos "de template": itálico decorativo numa palavra, dois tons em todo título, caixa alta com tracking em tudo.
- No máximo 2 famílias na página. A seção usa a mesma escala do resto.
- Ajuste a hierarquia: título, nome do item e detalhe, com 3 tamanhos claros.
- Tracking negativo em títulos grandes, entrelinha confortável no texto, números tabulares em preços e dados.

## Etapa 4: Imagem (Imagery)

**Pergunta:** a imagem é o conteúdo ou a ilustração do conteúdo?

- Quando a imagem é o produto (portfólio, cardápio, imóvel), **ela vira o card**: texto sobre a imagem, com escurecimento leve (gradiente na base) ou faixa sólida.
- Uniformize: mesma proporção, mesmo corte, mesmo tratamento de cor.
- Troque banco de imagem clichê por foto do cliente, detalhe do trabalho ou nenhuma imagem.
- Em seções sem imagem (FAQ, preços), avalie se uma imagem ajudaria. Na maioria das vezes, não.

## Etapa 5: Cor (Colour)

**Pergunta:** a cor organiza ou só decora?

- Simplifique o fundo (creme genérico → branco ou a cor base da marca).
- Use cor como **identidade de item**: cada projeto, plano ou serviço com sua cor sólida, alternando com fotos (cards menta e lilás entre fotos).
- Um acento para ação. Gradientes e sombras coloridas saem.
- Verifique contraste AA do texto sobre cada cor.

## Etapa 6: Controles (Controls)

**Pergunta:** os controles estão onde a mão e o olho esperam?

- Setas de carrossel: das bordas para um grupo pequeno abaixo, com indicador de posição (2/6) ou barra de progresso.
- Botões: um principal, um secundário. Tamanho mínimo de alvo de 44 px no mobile.
- Abas, filtros e toggles (mensal/anual) perto do conteúdo que controlam.
- Teclado e foco visível; carrossel com `aria-roledescription="carousel"` e rótulos nas setas.

## Etapa 7: Layout

**Pergunta:** a composição mostra a coisa mais importante primeiro?

- Mude a **proporção** se ajudar (cards horizontais → verticais/retrato).
- **Sangre** na tela quando há continuidade (carrossel full-bleed com vizinhos cortados nas laterais indica "tem mais").
- Destaque o item central ou recomendado (maior, de frente, em cor).
- Diminua e desloque o título quando o conteúdo é o protagonista (título pequeno no canto superior esquerdo).
- Confira o ritmo vertical com as seções vizinhas e o comportamento no mobile.

## Etapa 8: Micro-interação

**Pergunta:** a interação confirma o gesto da pessoa?

Escolha **uma** micro-interação coerente com a seção:
- **Seta que troca** (arrow shift): no hover, a seta sai por um lado e outra entra pelo outro (`translateX(100%)` + clone vindo de `-100%`, 0.3 s).
- Botão com leve `scale(.97)` no clique.
- Card que levanta 4 px e revela a cor do projeto no hover.
- Número que conta ao entrar na tela; acordeão com altura animada; sublinhado que cresce no link.

Durações de 150 a 350 ms, `ease-out`. Respeite `prefers-reduced-motion`.

## Etapa 9 (opcional): Efeito de assinatura

**Faça só se** a seção for o momento de destaque da página **e** as etapas 1 a 8 estiverem resolvidas. Um efeito por página, no máximo dois.

Escolha pelo tipo de seção:

| Seção | Efeito de assinatura |
|---|---|
| Carrossel/portfólio | **Carrossel cilíndrico 3D**: cards num tambor que gira |
| Hero com nome forte | Palavra que se abre com scroll, revelando a imagem |
| História por etapas | Número/elemento fixo (sticky) que muda por seção, com crossfade |
| Galeria | Fotos tipo polaroid caindo rotacionadas |
| Produto/app | Fragmentos de UI entrando em cascata sobre a foto |
| Rodapé | Cena ilustrada com parallax (ver `long-footer`) |
| Técnico | Imagem com callouts desenhando a linha-guia (ver `estilo-hud-tecnico`) |

### Receita: carrossel cilíndrico

```css
.cyl { perspective: 1400px; overflow: hidden; }
.cyl__ring { position: relative; transform-style: preserve-3d;
  transition: transform .8s cubic-bezier(.2,.7,.2,1); height: 420px; }
.cyl__card { position: absolute; inset: 0; margin: auto; width: 260px; height: 360px;
  backface-visibility: hidden; border-radius: 12px; }
```
```js
const ring = document.querySelector('.cyl__ring');
const cards = [...ring.children];
const n = cards.length, step = 360 / n;
const radius = Math.round((260 / 2) / Math.tan(Math.PI / n)) + 40; // largura do card / 2 ÷ tan(π/n)
cards.forEach((c, i) => c.style.transform = `rotateY(${i * step}deg) translateZ(${radius}px)`);
let i = 0;
const go = d => { i += d; ring.style.transform = `translateZ(${-radius}px) rotateY(${-i * step}deg)`; };
go(0);
// setas: go(1) / go(-1); arrastar: converter deltaX em graus
```
No mobile e com `prefers-reduced-motion`, volte para o carrossel plano da etapa 7.

**Critério para manter o efeito:** ele ajuda a entender ou explorar o conteúdo? Se só impressiona, remova.

---

## Adaptação por tipo de seção (resumo)

| Seção | 1 Limpar | 2 Texto | 4 Imagem | 7 Layout |
|---|---|---|---|---|
| Hero | etiqueta, 3º botão, selo "rated" | promessa concreta | foto própria ou produto | 1 foco, CTA visível |
| Serviços | ícones iguais, "saiba mais" | o que inclui, preço | só se for o serviço em si | lista/acordeão > grade de ícones |
| Preços | features repetidas | "para quem é" cada plano | nenhuma | plano recomendado destacado |
| Depoimentos | estrelas sem fonte, carrossel de 10 | 1 citação forte com nome | foto real da pessoa | um grande > vários pequenos |
| FAQ | perguntas óbvias | respostas curtas e diretas | nenhuma | acordeão em 1 coluna |
| Rodapé | links duplicados | frase da marca | cena (ver `long-footer`) | 3 colunas no máximo |
| Formulário | campos opcionais | rótulo claro e prazo de resposta | nenhuma | 1 coluna, botão com verbo |

## Relatório de entrega

```
## Refinar seção: <nome>
Trabalho da seção: <uma frase>

| Etapa | O que mudou | Por quê |
|---|---|---|
| 1 Limpar | removidos: eyebrow, subtítulo, "View case study" ×3, bolinhas | repetiam o título / ações duplicadas |
| 2 Texto | "Our Featured Work" → "Selected work"; títulos → Arkiv, Ostra, Vela | conteúdo real no lugar de categoria |
| ... | ... | ... |
| 9 Assinatura | (pulada / feita: carrossel cilíndrico) | ... |

Antes → depois: <resumo em 2 linhas>
Próximo passo sugerido: <uma coisa>
```

## Combine com
`evitar-template-generico` (diagnóstico antes da etapa 1), a skill `estilo-*` do projeto (decide fonte, cor e imagem nas etapas 3 a 5), `make-interfaces-feel-better` e `emil-design-eng` (etapa 8) e `tapa-de-ux` (revisão final).
