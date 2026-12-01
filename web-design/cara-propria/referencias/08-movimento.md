# 08. Movimento

Movimento de IA: tudo entra com fade-up ao rolar, tudo pulsa, tudo tem hover que
cresce 105%. Movimento desenhado: pouco, rápido, com motivo.

## Antes de animar, responda

1. **Para que serve?** Orientar (de onde veio, para onde foi), confirmar (deu
   certo), ou dar vida a um momento raro (vitória, conquista). Se não for nenhum,
   não anima.
2. **Quantas vezes a pessoa vai ver?** Coisa vista 100 vezes por dia (menu, botão,
   troca de aba) anima pouco ou nada. Coisa rara pode ter mais.

## Durações e curvas dos casos

| O quê | Duração | Curva |
|---|---|---|
| hover, cor, borda de botão | 120ms | ease-out |
| hover de card clicável | 160ms | ease-out |
| entrada de item | 180ms, `translateY(4px) → 0` + opacidade | `cubic-bezier(.2,.8,.2,1)` |
| fundo de modal/gaveta | 200ms | ease-out |
| gaveta, expandir, acordeão | 260ms | `cubic-bezier(.22,1,.36,1)` |
| comemoração rara (vitória do chefe) | 420ms | ease-out |

Nada acima de 300ms em interface de trabalho, exceto momento raro.

## Regras

- Só `transform` e `opacity` (e `filter` com cuidado). Nunca animar `width`,
  `height`, `top`, `left`.
- Expandir altura: `grid-template-rows: 0fr → 1fr`.
- Entrada só onde orienta. O hero aparece no primeiro quadro, sem esperar animação.
- Nada pulsando sem parar. Nada de carrossel automático. Nada de cursor
  customizado. Parallax: uma camada, no máximo.
- Animação precisa ser interrompível (clicar de novo no meio inverte).
- Toda animação dentro de `@media (prefers-reduced-motion: no-preference)` ou
  desligada em `reduce`.
- No celular a gaveta lateral vira folha de baixo e o movimento troca de eixo.
- Feedback de pressão: `:active { transform: scale(.98) }`.
