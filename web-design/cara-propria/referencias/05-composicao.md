# 05. Composição

## Moldura: igual em toda tela

O que faz um sistema parecer um produto só é a moldura repetida. Na Central:

1. **Sobrelinha:** traço curto + texto pequeno em maiúsculas na cor de ação
   (`— AGENDA · HOJE`).
2. **Título grande com ponto final** na fonte de display ("Agenda."). O ponto pode
   vir na cor de ação.
3. **Uma linha de subtítulo** na tinta 2. Nunca dois parágrafos.
4. **Controles à direita**, na linha do título (período em pílulas, ação
   principal). No celular descem para baixo do subtítulo.

## Miolo: diferente em cada tela

A tela de IA é sempre a mesma: faixa de 4 KPIs + gráfico + tabela. A defesa é
nomear a estrutura dominante antes de montar, com o porquê:

```
Estrutura dominante: prontuário.
Por quê: é um documento sobre o negócio que todos leem; ler primeiro, editar onde está.
```

### Catálogo de estruturas dominantes

| Estrutura | Quando | Exemplo real |
|---|---|---|
| **Pôster de decisão** (bloco 8/4 com peso de cartaz, rosto de quem executa saindo pela borda) | a tela existe para uma decisão por vez | Início da Central: card do Norte com gradiente por estado, ruído fino, retrato do chefe |
| **Prontuário** (coluna fixa de identidade + capítulos editáveis no lugar) | ficha, perfil, cadastro longo | Ficha da Central: anel "Ficha 72% completa", clicar no texto edita |
| **Painel de controle** (faixa de estado geral no topo, provedores em blocos) | "está tudo ligado?" | Conexões da Central: estado antes do detalhe; guia de token 7/12 + campo fixo 5/12 |
| **Extrato** (agrupado por mês, total, valor à direita) | dinheiro, histórico | Compras da Central |
| **Log com instrumentos** (métricas com mini-gráficos + tabela densa agrupada por dia, ponto de status) | ferramenta de quem desenvolve | Execuções da Central |
| **Número gigante** (um número, rótulo pequeno, comparação em uma linha) | a tela responde uma pergunta numérica | resumo de faturamento |
| **Calendário com miniaturas** | agenda, conteúdo programado | agenda de posts |
| **Pódio** (três alturas, o melhor no meio) | ranking, conquistas | pedestais do Mamãe Virei Dev |
| **Estante** (coleção com faltantes apagados) | progresso, emblemas | emblemas do Panteão |
| **Friso** (números gravados numa faixa que morde o hero) | prova rápida | friso de pedra do Mamãe Virei Dev |
| **Esteira / funil horizontal** | itens que passam por etapas | esteira de ofertas do Pega Oferta |
| **Linha do tempo vertical** | processo, histórico, passo a passo | no lugar do "1-2-3 lado a lado" |
| **Pilha deslocada** (cartas sobrepostas, levemente giradas) | galeria pequena, depoimentos reais | fotos da história do projeto |
| **Mapa** | coisa que tem lugar | leads por cidade |
| **Gaveta lateral** (até 440px) | detalhe sem perder a lista | lead aberto no Garimpo |

Duas telas seguidas com a mesma estrutura: reprovação. Escreva a tabela "tela →
estrutura → porquê" no DESIGN.md (ver `casos/central.md`, seção 6.11).

## Capítulos (página de venda ou site)

Cada seção é um capítulo com função. Use `modelos/composicao.md`:

| Capítulo | Função | Pergunta do visitante | Eixo / colunas | Peso | Porquê |
|---|---|---|---|---|---|

Funções possíveis: fisgar, provar, explicar, desarmar objeção, chamar. Duas seções
com a mesma função viram uma. "Benefícios" e "Vantagens" na mesma página é IA.

Hero: uma frase, uma linha de apoio, um CTA (o secundário em contorno). Texto 7/12
+ imagem 5/12 no desktop; no celular a ação vem antes da imagem e aparece na
primeira dobra a 360×640.

## Hierarquia

- Um peso 1 por tela (a coisa que a pessoa vê primeiro). Dois peso 1 = nenhum.
- **Um único bloco cheio na cor de ação por tela**, texto branco. O resto em
  superfície.
- Escala hierárquica: o mais importante é o maior e o mais alto (pódio).
- Lei de Hick: ≤ 5 opções por tela. Lei de Fitts: o CTA é o maior alvo.

## Números

- Número grande (display, `tabular-nums`) + **rótulo pequeno em maiúsculas**
  (12–13px, tracking +0,06em, tinta 3).
- Variação em chip: ▲/▼ + percentual, fundo suave (verde 10–12% para subida,
  vermelho para queda), texto na cor cheia.
- Comparação embaixo, em uma linha curta: "vs. 30 dias antes: 35.377".
- Faixa de KPI: um painel só, números lado a lado com divisória vertical, 2 por
  linha no celular. Nunca 4 cards separados com ícone colorido.
- Faixa de 4 números iguais ("+500 clientes", "+10 anos"): troque pelo número mais
  forte, gigante, com contexto.

## Costuras entre seções

O que separa página de IA de página desenhada é como uma seção passa para a outra.

- **Sobreposição:** o friso de números morde a borda do hero em −40px.
- **Elemento que atravessa:** a linha do gráfico começa numa seção e termina na outra.
- **Forma do mundo:** papel rasgado, coluna de mármore, onda, recorte diagonal.
- **Rima:** a última seção repete o material da primeira (o céu do hero volta na
  chamada final).
- **Pergunta-ponte:** a última linha de uma seção é a pergunta que a próxima responde.

Proibido como costura: linha cinza de 1px entre seções, troca seca de fundo
branco/cinza alternado.

## Cabeçalho e rodapé

- Cabeçalho 56–64px, CTA fora do menu, comportamento escolhido (some ao descer,
  encolhe, vira barra de ação). Cápsula absoluta sobre a cena funciona bem em site.
- Painel: conta e perfil no rodapé da barra lateral (avatar + nome abrindo menu
  para cima), fora da navegação do trabalho.
- Rodapé de site é o último capítulo: chamada → prático → legal, com a forma do
  mundo (as colunas caídas na grama do Mamãe Virei Dev). Nunca 40 links em 5
  colunas.
