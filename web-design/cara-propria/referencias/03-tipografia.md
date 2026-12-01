# 03. Tipografia

Inter + tamanhos soltos + título sem tracking = cara de IA na hora. A tipografia é
o lugar onde menos decisão muda mais.

## Pares que funcionaram nos casos

| Par | Onde | Por que funciona |
|---|---|---|
| **Bricolage Grotesque** (título, peso 600–800, `font-optical-sizing: auto`) + **Source Sans 3** (texto) | Central | grotesca larga e com quirk no título; humanista calma no texto de trabalho |
| **Bricolage Grotesque** + **Instrument Sans** + **IBM Plex Mono** (números e chaves) | Garimpo | seco, técnico; o mono dá cara de instrumento |
| **Bricolage Grotesque** + **Instrument Sans**, número na própria Instrument com `tabular-nums` | Pega Oferta | editorial; número humanista é mais quente que mono |
| **Montserrat** (display) + **Roboto** (leitura) + **Newsreader** (frase editorial) + **Oswald** (placar, botão) + **Cinzel** (mito) | Mamãe Virei Dev | mundo teatral pede várias vozes, mas cada uma com papel fixo e escrito |
| **Inter** + **JetBrains Mono**, 13–14px, raio 8 | PageCraft | ferramenta: a letra some para o conteúdo do usuário aparecer |

Regra geral: 2 famílias + 1 mono. Passar disso só se cada família tiver um papel
escrito (o Mamãe Virei Dev tem cinco, e cada uma tem lugar fixo).

Outros pares seguros fora dos casos: Fraunces + Inter Tight (editorial quente),
Space Grotesk + IBM Plex Sans (técnico), Instrument Serif + Geist (luxo calmo),
Archivo + Archivo Narrow (esporte, varejo).

Sirva a fonte localmente (`@fontsource`, `next/font/local`, `public/fonts`) com
`font-display: swap`. Fonte do Google por `<link>` atrasa o primeiro quadro.

## Escala

Razão 1,25 a partir do corpo. Com corpo 16px:

```
13 · 16 · 20 · 25 · 31 · 39 · 49 · 61 · 76
rótulo · corpo · t1 · t2 · t3 · t4 · t5 · t6 · t7
```

Com corpo 17px (público amplo, Mamãe Virei Dev):

```
11 · 14 · 17 · 21 · 27 · 33 · 42 · 52 · 65 · 81
```

Painel de trabalho denso pode usar corpo 15px (Central, Garimpo, Pega Oferta).
Tamanho fora da escala só para número gigante que precisa caber, com comentário.

## Medidas finas

| O quê | Valor |
|---|---|
| tracking de título | −0,022em (h2/h3), −0,032em (h1), −0,03em em display grande |
| tracking de rótulo em maiúsculas | +0,06em a +0,08em, 11–13px, peso 600–700 |
| entrelinha do corpo | 1,5 (fórmula: 1,1 + 0,4 × corpo ÷ tamanho) |
| entrelinha de título | 1,1 a 1,2; quanto maior a letra, menor |
| medida de leitura | 45 a 75 caracteres; 66ch é o alvo |
| quebra | `text-wrap: balance` em título, `text-wrap: pretty` em parágrafo |
| números | `font-variant-numeric: tabular-nums` sempre; coluna de número alinhada à direita |
| suavização | `-webkit-font-smoothing: antialiased; text-rendering: optimizeLegibility` |

## Título com ponto final

A moldura das telas usa título curto com ponto final ("Agenda.", "Conexões."). O
ponto pode vir na cor de ação. É pequeno e muda tudo: o título vira afirmação,
não etiqueta.

## Tamanho do título do hero (fórmula)

Não chute o tamanho. Calcule pelo espaço e pelo número de caracteres:

```
tamanho = (largura_disponível × linhas_máximas) ÷ (caracteres × 0,52 × 1,15)
```

0,52 é a largura média de um caractere em relação ao tamanho (ajuste para a fonte:
condensada ≈ 0,42, larga ≈ 0,58) e 1,15 é folga. Depois arredonde para baixo até
o degrau da escala.

Exemplo real ("Órbita CRM", 10 caracteres):

- celular 360px, área 328px, até 3 linhas: 328×3 ÷ (10×0,52×1,15) = 164px →
  limita no degrau 5 = **52px**.
- desktop, coluna 7/12 de 760px, até 2 linhas: 760×2 ÷ 5,98 = 254px → degrau 7
  = **81px**.

Em CSS: `font-size: clamp(52px, 6vw + 1rem, 81px)`.

## Proibidos

- Mais de 2 famílias sem papel escrito.
- Tamanho solto (13, 17, 22, 35px) que não está na escala.
- Texto de leitura abaixo de 15px. Rótulo abaixo de 12px.
- Itálico falso, negrito falso (peso que a fonte não tem).
- Título todo em maiúsculas com mais de 3 palavras.
- Texto justificado.
- Gradiente dentro de letra (exceto se o mundo pede, e uma vez só).
