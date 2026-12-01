# 02. Cor

## Cor por papel

Nomeie a cor pelo que ela faz, não pelo que ela é. `--azul-500` não diz onde usar;
`--acao` diz. Os nomes abaixo vêm do Garimpo e do Pega Oferta e cobrem qualquer
interface:

| Papel | Token | O que é |
|---|---|---|
| fundo | `--fundo` | a mesa, atrás de tudo |
| superfície | `--superficie` | folha, card, painel |
| rebaixo | `--rebaixo` | campo, trilho, área afundada, fundo de chip de ícone |
| tinta 1 | `--tinta` | texto principal (quase preto, nunca `#000`) |
| tinta 2 | `--tinta-2` | texto de apoio |
| tinta 3 | `--tinta-3` | rótulo, metadado, placeholder (confira contraste!) |
| linha | `--linha` | divisória, borda de card |
| linha forte | `--linha-forte` | borda de campo, hover de card |
| ação | `--acao` / `--acao-forte` / `--acao-suave` / `--acao-texto` | botão primário, item ativo, link |
| estados | `--ok`, `--alerta`, `--erro`, `--info` + `-suave` de cada | só para estado. Nunca para decorar |
| foco | `--foco` | anel de foco |
| sombra | `--sombra`, `--sombra-alta`, `--sombra-gaveta` | uma por altura |

No Tailwind 4, exponha por `@theme inline { --color-fundo: var(--fundo); ... }`
e use `bg-fundo`, `text-tinta-2`. Hex solto no componente é reprovação.

## Os neutros carregam o mundo

O que dá personalidade não é a cor de ação, são os neutros:

- Central: `#F5F4F1` mineral morno, tinta `#1A1A1A`, aço `#6B6B6B`, borda `#D8D6D0`.
- Garimpo: `#f5f6f8` neutro frio, tinta `#0f1419`, linha `#e3e6eb`.
- Pega Oferta: `#f7f5f0` quente, tinta `#181614`, linha como `rgba(24,22,20,.08)`.
- PageCraft: `#f4f4f2` quase cinza puro, tinta `#1b1a18`.

Branco puro de fundo + cinza Tailwind padrão (`#f9fafb`, `#6b7280`) é a assinatura
número um de IA. Puxe os neutros para o lado do material (morno, frio, verde,
areia) em 2 a 4%.

## Uma cor de ação. Uma.

- Aparece em: botão primário, item ativo do menu, link, sobrelinha, ponto final do
  título, **um** bloco cheio por tela.
- Não aparece em: ícone decorativo, borda de card, fundo de seção inteira,
  gradiente.
- A ação pode ser a própria tinta (Garimpo e Pega Oferta: botão grafite). Fica
  elegante e libera a cor de marca para ser marca.
- Cor que muda por contexto é permitido e forte: a Central reescreve `--accent` por
  `data-nicho` (barbearia `#A3401B`, pet `#B45309`, estética `#9E3F5C`).

Derivados sem inventar hex novo:

```css
--acao-suave: color-mix(in srgb, var(--acao) 8%, transparent);
--acao-hover: color-mix(in srgb, var(--acao) 86%, black);
```

## Cor de identidade fixa (pessoas, agentes, seções)

Quando várias entidades precisam de cor própria (os chefes de IA da Central, as
seções do menu do Pega Oferta), use um atributo e uma variável:

```css
[data-chefe="rastro"] { --chefe: #0B6B63; }
[data-chefe="pauta"]  { --chefe: #9B2C6B; }
.chefe-marca { color: var(--chefe); background: color-mix(in srgb, var(--chefe) 9%, var(--superficie)); }
```

Regras: a cor e o símbolo de cada entidade são os mesmos em todo lugar (painel,
e-mail, notificação, site). Escuro tem tabela própria, mais clara (Rastro claro
`#0B6B63`, escuro `#5CCFC2`). Tons terrosos e sujos, nunca o arco-íris saturado
padrão (`#3b82f6`, `#ef4444`, `#22c55e` lado a lado é IA).

## Escuro

- Redefina os mesmos tokens. Nunca `dark:bg-gray-900` espalhado.
- Fundo escuro não é `#000`: `#0d0f12` (Garimpo), `#121110` quente (Pega Oferta),
  `#0D0D0D` (Central).
- Superfície um degrau acima do fundo (`#15181d`), rebaixo outro (`#1b1f25`).
- Estados ficam mais claros e mais pastéis (`#15803d` → `#4ade80`) e o suave vira
  transparência sobre escuro (`rgba(74,222,128,.14)`).
- Sombra no escuro quase não aparece: troque por linha interna
  `0 1px 0 rgba(255,255,255,.02) inset` e sombra alta mais densa.
- Foto escurece: `--foto-filtro: brightness(.78) saturate(.85)`.
- Três seletores para respeitar o sistema e a escolha da pessoa:

```css
@media (prefers-color-scheme: dark) { :root:not([data-tema="claro"]) { /* escuro */ } }
:root[data-tema="escuro"] { /* escuro */ }
```

## Contraste

- Texto de leitura 4,5:1. Elemento grande e ícone 3:1. Público idoso: 7:1.
- `--tinta-3` é onde quebra. Teste no claro e no escuro.
- Texto sobre foto: véu na cor do mundo (não preto a 50%) por trás só da área do
  texto.
