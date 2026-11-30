---
name: estilo-saas-escuro
description: Direção visual "SaaS escuro / gradiente" para landings de software, com fundo preto, superfícies em cinza, produto em janela de vidro ou print do dashboard, tabela de planos com coluna em destaque e gradiente ou brilho pontual. Use para SaaS, ferramenta de IA, plataforma B2B, dashboard financeiro, ferramenta para devs ou agência digital que vende tecnologia; ou quando pedirem "tipo Zero/Nexora/Vizually/Avora", "landing dark de software". Inclui como fugir do clichê desse estilo.
---

# Estilo: SaaS escuro / gradiente

O estilo mais usado em software hoje, e por isso o mais fácil de parecer genérico. Funciona quando tem **uma direção de arte própria** (o Zero usa paisagem enevoada e serifada) e fica genérico quando é só preto + roxo + dashboard.

**Referências estudadas:** Zero (pesquisa com IA, a melhor versão), Nexora (gestão de equipe, escuro), Vizually (analytics, laranja), Avora (agência).

## Quando usar / quando não

- **Use** só quando o cliente vende software e o público é técnico ou de negócios digitais.
- **Não use** para serviço presencial, saúde, contabilidade de pequeno negócio ou qualquer público que associa escuro a "complicado".

## DNA

### Cor

```css
:root {
  --bg: #0a0a0a;
  --surface: #141414;
  --surface-2: #1c1c1c;
  --border: rgba(255,255,255,.08);
  --ink: #ededed;
  --muted: #8a8a8a;
  --accent: none;       /* ideal: sem acento, como no Zero; a cor vem da fotografia */
  /* se precisar de acento, escolha UM: laranja #ff5b2e (Vizually), lima #c9f26b, vermelho #ff4d3d (Avora) */
  --glow: radial-gradient(60% 60% at 50% 40%, rgba(180,160,120,.18), transparent 70%);
}
```

Proibido: o gradiente roxo→azul padrão, a menos que seja a cor de marca real.

### Tipografia
- **Caminho diferenciado (Zero):** serifada de texto nos títulos (*Instrument Serif*, *Newsreader*, *Fraunces*) + sans pequena (*Geist*, *Inter Tight*) no corpo. Tira a cara de SaaS na hora.
- **Caminho clássico:** grotesca única (*Geist*, *Onest*, *Satoshi*), títulos de 48 a 72 px, peso 500.
- Labels e badges pequenos em pílula com borda `--border`.

### Imagem
- **Uma direção fotográfica** dá alma: paisagem, textura, retrato P&B. A mesma em hero, features, blog e depoimentos.
- **Produto em janela de vidro** (`backdrop-filter: blur(20px)`, borda clara, sombra profunda) sobre a foto, em vez de print plano.
- Quando precisar do print completo, coloque em perspectiva leve dentro de um frame.

### Layout
- Hero centralizado: título em 2 linhas + subtítulo + 1 CTA claro (pílula branca) + logos em cinza na base.
- Features em **cards grandes alternados** (imagem à esquerda / texto à direita e vice-versa), dentro de contêiner com borda sutil.
- **Depoimentos em bento:** mistura card de foto, de logo e de citação, com "+" para expandir.
- **Preço:** 3 planos; o do meio com brilho difuso atrás e botão branco; os outros com botão cinza. Toggle mensal/anual.
- **Tabela comparativa** com a coluna do plano recomendado como painel elevado de cima a baixo.
- Abas por público ("Enterprise · Marketing · Liderança · Produto & TI") trocando a demonstração.

## Seções típicas

1. Hero + logos de clientes
2. Feature 1, 2, 3 (cards alternados com UI em vidro)
3. Depoimentos em bento
4. Preço + tabela comparativa
5. Imagem oval com vinheta (respiro) + parágrafo grande que acende com scroll
6. Abas por público com demonstração
7. Blog (cards com tipografia sobre a foto: "24M", "REPORT #127")
8. CTA final + rodapé com **assinatura gigante** e foco de luz

## Movimento

| Efeito | Como fazer | Valores |
|---|---|---|
| Janela de vidro entrando | `translateY(30px)` + `opacity` + `blur 8px→0` | 0.9 s |
| Cursor demonstrando o produto | cursor SVG animado clicando em chips ("Search", "Extract") | loop de 6–8 s |
| Brilho do plano destacado | gradiente radial seguindo o mouse dentro do card | `pointermove` com lerp |
| Parágrafo que acende | palavra a palavra do cinza para o branco | scrub |
| Assinatura do rodapé | foco de luz (radial) se move devagar atrás do nome | 8–12 s, infinito |
| Abas | crossfade da demonstração | 0.4 s |

## Voz do texto

- Benefício concreto no título ("Gerencie seu processo de vendas com clareza e controle"), com a lista do que faz no subtítulo.
- Planos com nome e "para quem é": "Para times começando", "Para times que já pesquisam todo dia".
- Evite "revolucione", "potencialize", "o futuro de".

## Armadilhas (o motivo deste estilo estar saturado)

- Preto + roxo + glow + dashboard + "Get Started": é o template mais comum da internet.
- Logos inventados e números sem fonte.
- Texto cinza sobre preto com contraste abaixo de 4.5:1.
- Glassmorphism em tudo: use em 1 ou 2 elementos.

## Checklist

- [ ] Existe uma direção de arte própria (foto, textura, ilustração) além do preto
- [ ] No máximo um acento de cor, ou nenhum
- [ ] Produto mostrado de forma real (vidro ou print), não ilustração genérica
- [ ] Coluna recomendada clara no preço e na tabela
- [ ] Contraste AA nos textos secundários

## Combine com

`stageshow` (UI do produto), `impeccable` ou `hallmark` (construção), `web-design-guidelines` (revisão técnica) e `evitar-template-generico` no final, obrigatório neste estilo.
