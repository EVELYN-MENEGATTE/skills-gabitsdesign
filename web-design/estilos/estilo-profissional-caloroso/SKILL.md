---
name: estilo-profissional-caloroso
description: Direção visual "Profissional caloroso" para sites de empresas de serviço B2B e profissionais liberais, com uma cor de marca, um acento vivo (coral, lima), números em bento, seções numeradas e contato sempre à vista. Use para contabilidade, consultoria, gestora de investimentos, advogado, médico, dentista, clínica, RH, corretora ou qualquer serviço que precisa transmitir confiança sem ser frio; ou quando pedirem "tipo Noovotic/Ventrix/CPA firm/tally&pine", "corporativo moderno", "confiável mas com personalidade".
---

# Estilo: Profissional caloroso

Sério na estrutura, humano na cor e no texto. Mostra números, processo e pessoas reais, com uma paleta que foge do azul-corporativo e deixa claro como contratar.

**Referências estudadas:** Noovotic (consultoria), Ventrix (investimentos), CPA firm (contabilidade), tally&pine (contabilidade, "numbers, made human"), Adrian Kovač (médico), Healthcare centered on you.

## Quando usar / quando não

- **Use** para serviço que o cliente contrata por meses ou anos e escolhe por confiança: contador, consultor, médico, advogado.
- **Não use** para luxo/hospitalidade (veja `estilo-noturno-cinematografico`) nem para emergência (veja `estilo-servico-local-bold`).

## DNA

### Cor
Escolha **uma** das duas bases e mantenha um único acento.

```css
/* Base A: marrom quente + coral (Noovotic) */
:root {
  --base: #2b2522; --paper: #fbf4ef; --paper-2: #f2e6de;
  --ink: #2b2522; --muted: #7d726c; --line: rgba(43,37,34,.12);
  --accent: #f26a4b;
}
/* Base B: verde profundo + lima (Ventrix, CPA firm, tally&pine) */
:root {
  --base: #0f3b33; --paper: #faf6ec; --paper-2: #efe9da;
  --ink: #0f2a25; --muted: #5f6f69; --line: rgba(15,42,37,.12);
  --accent: #ddf99a;   /* em fundo escuro; em fundo claro use o verde como acento */
}
```

O acento aparece em: número de destaque, etiqueta, botão principal ou um card do bento. Nunca em fundos grandes.

### Tipografia
- **Títulos:** grotesca com personalidade e cantos suaves: *Bricolage Grotesque*, *Onest*, *Schibsted Grotesk*, *Instrument Sans* ou *General Sans* (Fontshare). Peso 500–600, tracking levemente negativo.
- **Labels:** monoespaçada em caixa alta: *JetBrains Mono*, *IBM Plex Mono* ou *Geist Mono*, de 11 a 12 px ("WE MOVE WHERE IT MATTERS", "TRUSTED BY 100+ FOUNDERS"). Pode ter fundo sólido, como marca-texto.
- **Texto:** a mesma sans dos títulos, de 15 a 17 px.
- Contadores de seção entre parênteses no acento: **(01)**, **(02)**.

### Imagem
- Pessoas reais trabalhando, em luz natural e com movimento (desfoque de multidão, mãos, escritório). Evite aperto de mão e pessoas sorrindo para a câmera.
- Fotos com cantos de 12–20 px. Cards pretos ou na cor base intercalando com cards de foto.

### Layout
- Linhas verticais da grade **visíveis** em algumas seções (1px, `--line`): dão o ar de relatório.
- **Bento de números:** 4 blocos (cor sólida / foto / branco / foto escura), cada um com ícone simples, número grande e legenda curta. Embaixo: card de avaliação com avatares "+15", depoimento longo, card "Desde 2018".
- **Widgets de contato no hero:** caixinhas "Enquiries: [Enviar e-mail] [Agendar ligação]" e "Siga-nos" no canto inferior.
- **Serviços em acordeão ou abas:** um aberto, com chips do que inclui; os outros em cinza. Ao trocar, a imagem ao lado troca junto.

## Seções típicas

1. **Hero:** título com promessa + subtítulo + 2 CTAs (consulta e telefone por extenso) + nota de avaliação com fonte ("★ 4.9 no Google · 200+ avaliações").
2. **Integrações/certificações** no lugar de logos de clientes: sistemas que usa (Conta Azul, Omie, NF-e, eSocial) ou conselhos (CRC, OAB, CRM).
3. **(01) Sobre:** frase grande + texto curto + bento com depoimento e foto.
4. **(02) Serviços:** acordeão "Escolha o que precisa. Adicione o resto quando quiser."
5. **(03) Valores/método:** lista em abas (Estratégia, Operação…) com imagem que troca.
6. **Números:** 4 colunas com filete do acento à esquerda e legenda que explica a métrica ("Retorno médio sobre capital empregado a.a.").
7. **Faixa de CTA:** bloco no acento "Seu projeto pode ser o próximo" + miniaturas de casos.
8. **(04) Casos/portfólio:** cards com contador "05/08".
9. **Contato + rodapé.**

## Movimento

| Efeito | Como fazer | Valores |
|---|---|---|
| Contadores | número sobe até o valor ao entrar na tela | 1.2 s, `easeOutExpo` |
| Bento em cascata | cards com `translateY(24px)` + `opacity` | 0.6 s, stagger de 70 ms |
| Abas que trocam imagem | crossfade + leve `scale 1.03→1` | 0.5 s |
| Acordeão | `grid-template-rows: 0fr→1fr` | 0.35 s |
| Imagem atravessando seções | card do hero sobrepõe a divisa, com parallax de 10–20% | scrub |
| Título com palavra-imagem | foto entre letras ("FOU[foto]NDERS") que se expande com scroll | scrub |

## Voz do texto

- Promessa concreta no hero: "Impostos, contabilidade e folha por uma mensalidade fixa."
- Explique o modelo de preço e o processo. Diga o prazo ("resposta em 1 dia útil").
- Números **com fonte e definição**. Se não houver número real, não invente: use prazo, processo ou depoimento com nome.

## Armadilhas

- Bento de números inventados ("99% de sucesso") denuncia template.
- Logos "logoipsum": prefira integrações reais ou nenhuma faixa.
- Azul-corporativo + ícones de linha genéricos jogam o estilo de volta ao genérico.
- Labels mono em tudo cansam. Use só em etiquetas e botões secundários.

## Checklist

- [ ] Promessa concreta e modelo de preço claros no hero
- [ ] Telefone/WhatsApp e agendamento visíveis no hero e no rodapé
- [ ] Números com definição e fonte, ou removidos
- [ ] Um acento, uma base
- [ ] Seções numeradas e coerentes
- [ ] Fotos de pessoas reais em situação de trabalho

## Combine com

`hallmark` ou `taste-skill` para construir, `tapa-de-ux` para revisar e `evitar-template-generico` antes de publicar.
