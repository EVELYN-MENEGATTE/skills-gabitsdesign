---
name: estilo-suico-tipografico
description: Direção visual "Suíço / tipográfico" para sites, com grotesca enorme, grade rígida, seções numeradas, tabelas e fichas técnicas. Use para escritório de arquitetura, estúdio de design, fotógrafo, portfólio, marca de moda, galeria, editora, o site da própria GabitsDesign ou quando pedirem "estilo suíço", "tipográfico", "minimalista com tipo gigante", "tipo Ansel Architects/Justine Mahoney/Zynqehouse".
---

# Estilo: Suíço / tipográfico

A tipografia é a imagem. Grade visível, números, tabelas, poucas cores. O site parece um catálogo de exposição ou um relatório de estúdio: preciso, confiante, sem enfeite.

**Referências estudadas:** Ansel Architects, Justine Mahoney (fotógrafa), Zynqehouse (moda).

## Quando usar / quando não

- **Use** quando o trabalho do cliente é visual e fala por si (projetos, fotos, coleções) e o site precisa organizar, não decorar.
- **Não use** para público leigo que precisa de acolhimento (saúde, contabilidade para MEI). Ali, veja `estilo-profissional-caloroso`.

## DNA

### Cor
Duas cores e um sinal.

```css
:root {
  --bg: #f2f1ec;      /* ou #ffffff */
  --ink: #0e0e0e;
  --muted: #6b6b66;
  --line: #0e0e0e;    /* linhas finas pretas, 1px */
  --signal: #e4322b;  /* ponto vermelho: item ativo, status, ® */
}
```

Variação de marca: troque o sinal por amarelo-limão (`#f5ee2c`) sobre foto, como em Justine Mahoney, ou use branco puro sobre foto, como em Zynqehouse.

### Tipografia
- **Uma família grotesca** em 2 ou 3 pesos: *Schibsted Grotesk*, *Host Grotesk*, *Archivo*, *Inter Tight* ou *Neue Montreal* (paga). Para condensada de moda: *Big Shoulders Display*, *Antonio* ou *Anton*.
- **Hero:** nome em 14–22 vw, `letter-spacing: -0.04em`, `line-height: .85`, encostado na base ou na margem.
- **Títulos de seção:** 48–80 px, peso 400–500, tracking negativo.
- **Labels pequenos:** 11–13 px, caixa alta ou entre parênteses: "( PORTRAIT )", "01", "Studio".
- Números tabulares (`font-variant-numeric: tabular-nums`) em tabelas e anos.

### Imagem
- Fotos de alta qualidade, sem moldura nem sombra; cantos retos ou raio mínimo (0–4 px).
- **Texto atrás e na frente da foto** (Zynqehouse): palavra vazada (`-webkit-text-stroke`) atrás do modelo recortado e nome sólido na frente.
- Legendas técnicas embaixo: nome · lugar · ano.

### Layout
- **Grade de 12 colunas visível na lógica**: tudo alinha. Linhas horizontais de 1px separando seções.
- **Seções numeradas:** "01 Studio ——— Conheça a equipe", com o número à esquerda, o título no meio e o link à direita, na mesma linha.
- **Ficha técnica:** 3 ou 4 colunas pequenas com rótulo e valor ("Cidade / Rotterdam", "Equipe / 20", "Fundado / 2009").
- **Tabela de projetos** no lugar de cards: Projeto · Lugar · Tipo · Ano, com ponto vermelho no item em destaque e foto que aparece no hover.
- Navegação espalhada em 4 colunas pequenas no topo, com hora local ("Rio de Janeiro (09:21)").

## Seções típicas

1. **Hero:** foto em tela cheia + nome gigante (com ® se fizer sentido) + linha de categorias "( Residencial ) ( Interiores ) ( Comercial )".
2. **01 Estúdio:** frase grande alinhada à esquerda ("Um estúdio de arquitetura no Maashaven.") + 2 parágrafos estreitos e muito específicos + ficha técnica.
3. **02 Projetos:** tabela com hover revelando imagem, ou grade assimétrica com legenda técnica.
4. **03 Serviços:** lista com nome grande à esquerda, itens em lista pontuada, "A partir de R$ X" e nuvem de chips à direita.
5. **Números/bento** (opcional): poucos números reais, em blocos retos.
6. **Contato:** e-mail em tipo grande, endereço, horário.
7. **Rodapé:** nome gigante cortado pela borda inferior.

## Movimento

| Efeito | Como fazer | Valores |
|---|---|---|
| Nome do hero subindo | letras ou linha `translateY(100%)→0` com máscara | 1.0 s, 30 ms por letra |
| Hover na tabela | foto segue o cursor (`transform` com lerp) e linha inverte a cor | 0.2 s |
| Texto que escurece com scroll | palavras de `--muted` para `--ink` | scrub |
| Contador de hora local | atualiza a cada minuto | — |
| Linhas se desenhando | `scaleX(0→1)` com `transform-origin: left` | 0.8 s ao entrar na tela |

Movimento seco e rápido, sem elasticidade.

## Voz do texto

- Fatos: "Nosso escritório é um antigo armazém de grãos na margem sul do Maas. Vinte de nós trabalham numa mesma sala."
- Frases declarativas curtas. Sem ponto de exclamação.
- Títulos que dizem o que é: "Projetos selecionados", "Estúdio", "Contato".

## Armadilhas

- Grade solta: um elemento fora do alinhamento estraga tudo. Confira margens com overlay de grade.
- Tipo gigante sem quebra no mobile: use `clamp()` e teste em 360 px.
- Minimalismo vazio: sem fotos boas e texto específico, vira página em branco.
- Não misture com sombras, gradientes ou ícones decorativos.

## Checklist

- [ ] Uma família tipográfica; tracking negativo nos tamanhos grandes
- [ ] Todas as seções numeradas e alinhadas na mesma grade
- [ ] Ficha técnica ou tabela com dados reais
- [ ] Um único sinal de cor
- [ ] Nome gigante legível e sem estourar no mobile

## Combine com

`hallmark` para construir, `make-interfaces-feel-better` para alinhamento óptico e números tabulares, `evitar-template-generico` no final.
