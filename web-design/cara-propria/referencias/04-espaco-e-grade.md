# 04. Espaço e grade

## Base de 8px

Todo espaçamento é múltiplo de 8:

```
8 · 16 · 24 · 32 · 40 · 48 · 64 · 80 · 96 · 128
--e-1   --e-2  --e-3  --e-4  --e-5  --e-6  --e-8  --e-10 --e-12 --e-16
```

4px (`--e-meio`) só dentro de componente pequeno: ícone + texto, chip, badge.
Espaço de 12, 20, 28 é sinal de que ninguém decidiu.

## Ritmo

- Dentro de um bloco: 16–24px.
- Entre blocos do mesmo assunto: 24–32px (1×).
- Entre assuntos diferentes: 2× (48–64px).
- Na virada da página (problema → solução, prova → chamada): 3× (96–128px).
- Entre seções de landing: 64 a 128px, 2 a 3× o espaço interno.

Todas as seções com `py-20` é a cara de IA mais fácil de ver de longe.

## Grade de 12

12 divide em 2, 3, 4 e 6. Goteira 16–24px.

- Arranjos com tensão: **8/4, 7/5, 4/8, 3/9**. Um lado manda, o outro apoia.
- 6/6 só quando os dois lados valem o mesmo (comparação, antes/depois).
- 4/4/4 (três colunas iguais) é o card triplo da IA. Evite como padrão.
- Todo bloco ocupa um número inteiro de colunas. Nada solto fora da grade.
- No celular: pilha, com a ação antes da imagem.

## Contêineres

- Site: 64rem (1024px) para texto e 72–80rem para composição larga.
- Painel: 72rem.
- Margem lateral que cresce: 16 → 24 → 32 → 40px.
- Leitura longa: 66ch no meio, mesmo com a página larga.

## Container queries

Em painel com barra lateral, a janela mente: a área de conteúdo é menor. Faça o
bloco mudar de arranjo pela própria largura:

```css
.conteudo { container: conteudo / inline-size; }
.bloco    { container-type: inline-size; }
@container (min-width: 720px) { .bloco .linha { grid-template-columns: 8fr 4fr; } }
```

Assim nada desalinha quando a pessoa abre a barra lateral.

## Raios

Um valor por família, e só:

| Objeto | Raio |
|---|---|
| botão, campo, chip | 10–12px |
| card | 12–18px |
| card de destaque | 16–20px |
| pílula, avatar | 999px |
| ferramenta densa (editor) | 8px |

Raio aninhado: o de dentro = o de fora − o espaço entre eles. Card 16px com
padding 8px → filho 8px. Raio igual dentro e fora parece inchado.

## Sombra

Sombra é altura, não enfeite. Duas a três alturas no sistema:

```css
--sombra:       0 1px 2px rgba(24,22,20,.04), 0 6px 20px -10px rgba(24,22,20,.09);
--sombra-alta:  0 8px 28px -8px rgba(24,22,20,.14);
--sombra-gaveta: -24px 0 64px -24px rgba(18,21,19,.28);
```

Cor da sombra = tinta do mundo com alfa baixo. Nunca `rgba(0,0,0,.25)` cinza
morto. Nunca sombra pesada + borda colorida no mesmo card.

## Textura de fundo (opcional, uma)

Uma textura sutil tira o chapado sem virar enfeite:

```css
/* Pega Oferta: listra diagonal de 1px a cada 11px, 2,6% */
background-image: repeating-linear-gradient(135deg, var(--listra-fundo) 0 1px, transparent 1px 11px);
/* Garimpo: hachura em área vazia */
--hachura: rgba(15,20,25,.075);
```

Central usa ilustração (céu no alto, cidade embaixo) a 20% de opacidade, desfoque
de 2px e máscara em degradê. Uma textura por produto.
