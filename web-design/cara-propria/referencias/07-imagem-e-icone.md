# 07. Imagem e ícone

## Ordem de preferência

1. **Imagem real:** foto do cliente, print real do produto, miniatura real do post,
   foto do serviço, retrato do profissional.
2. **Arte própria do mundo:** pintura, ilustração ou mascote feito para o projeto
   (o afresco do Mamãe Virei Dev, o céu e a cidade da Central, o mascote do Garimpo).
3. **Efeito desenhado com código:** forma, textura, gráfico, recorte, hachura.
4. **Nada.** Espaço vazio bem usado é melhor que foto de banco.

Nunca: foto de banco com gente sorrindo para a câmera, mão apertando mão, notebook
com gráfico genérico, ilustração 3D isométrica de bonequinho, blob desfocado.

## Tratamento de foto

Foto de origens diferentes fica com cara de colagem. Um filtro por tema iguala:

```css
--foto-filtro: brightness(1.16) saturate(.85) contrast(.94);   /* claro */
--foto-filtro: brightness(.78)  saturate(.85) contrast(1.02);  /* escuro */
img.foto { filter: var(--foto-filtro); }
```

Sempre `width` e `height` (ou `aspect-ratio`) na tag para não pular layout.
`loading="lazy"` abaixo da dobra, `fetchpriority="high"` na imagem do hero.
AVIF/WebP com versão de celular.

## Imagem de fundo em camadas (Central)

Uma ilustração fonte vira dois recortes por tema: o céu preso no topo da área de
conteúdo (some para baixo) e a cidade presa no rodapé (some para cima). As duas
com a mesma opacidade (20%), desfoque de 2px e máscara em degradê espelhada.
O conteúdo fica legível e a tela ganha lugar.

## Prompt de imagem (quando a arte vai ser gerada)

Escreva o prompt com: estilo e técnica, luz, paleta em hex, composição com a área
calma onde o texto entra, objeto do nicho, proporção, e "sem texto, sem logotipos".

Exemplo real (capa de projeto do Mamãe Virei Dev, 1200×630):

> Pintura a óleo no estilo de afrescos gregos clássicos, luz de fim de tarde
> dourada, céu azul com nuvens volumosas cor creme, terraço de mármore com
> balaustrada e trepadeiras com flores rosadas. No centro-direita, [objeto que
> representa o produto] apoiado sobre um pedestal de mármore. Metade esquerda
> calma, com céu aberto (é onde entra o texto). Paleta: azul #1677d4, creme
> #f3e7cc, dourado #d4b264. Proporção 1200x630, sem texto, sem logotipos.

## Ícone

- **Uma biblioteca só** (Lucide é o padrão dos casos), traço uniforme (1,5 a 2),
  tamanho 16/20/24.
- Ícone acompanha texto; ícone sozinho precisa de `aria-label` e tooltip.
- Exceção permitida: símbolo próprio de uma entidade (o símbolo de cada chefe da
  Central), desenhado uma vez e reaproveitado igual em todo lugar.
- **Emoji como ícone: nunca.** Nem em botão, título, item de menu ou estado vazio.
- Ícone colorido dentro de quadradinho colorido em cada card: IA. Use o chip de
  ícone neutro (rebaixo + anel interno) ou nada.

## Logo e marca

- Símbolo em SVG, viewBox quadrado, funciona a 16px.
- Versão clara e escura.
- Mascote (se tiver) tem regras escritas: cores, poses permitidas, onde aparece.
