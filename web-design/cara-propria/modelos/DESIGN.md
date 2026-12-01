---
name: <Nome do projeto>
colors:
  fundo: "#______"
  superficie: "#______"
  rebaixo: "#______"
  tinta: "#______"
  tinta-2: "#______"
  tinta-3: "#______"
  linha: "#______"
  linha-forte: "#______"
  acao: "#______"
  acao-texto: "#______"
  ok: "#______"
  alerta: "#______"
  erro: "#______"
  info: "#______"
  dark-fundo: "#______"
  dark-superficie: "#______"
  dark-tinta: "#______"
---

# Design System: <Nome>

Partes 1–5 descrevem **o que o código tem hoje** (de onde: `<arquivo de tokens>`,
`<pasta de componentes>`). A Parte 6 traz **as regras que valem daqui pra frente**:
onde o código diverge, a regra manda e a tela é ajustada quando for mexida. A
Parte 7 é a rotina de verificação obrigatória.

## 1. Atmosfera

<Material, luz, cor de ação, voz da letra. 4 a 6 linhas. Para quem é e em que
aparelho.>

Travas: <ex.: "sem vidro", "nada das cores do projeto X", "zero neon">.

Temas: <claro (padrão), escuro; como troca: `data-tema`, preferência do sistema>.

## 2. Cores e papéis

Use sempre o token, nunca o hex solto.

| Token | Claro | Escuro | Papel |
|---|---|---|---|
| `--fundo` | | | |
| `--superficie` | | | |
| `--rebaixo` | | | |
| `--tinta` / `-2` / `-3` | | | |
| `--linha` / `-forte` | | | |
| `--acao` (+ suave, texto) | | | |
| `--ok` / `--alerta` / `--erro` / `--info` | | | só estado |

<Cores de entidade (pessoas, agentes, seções), se houver: tabela com atributo,
símbolo, claro, escuro.>

## 3. Tipografia

- **<Família de título>** (`font-display`, peso, tracking): <onde>.
- **<Família de texto>** (`font-sans`): <onde>, corpo <15–17>px.
- **<Mono>** (opcional): <números? chaves?>.

Escala 1,25 a partir de <corpo>: <degraus>. Rótulo <12–13>px maiúsculo tracking
<+0,06em>. Números `tabular-nums`.

## 4. Componentes

- **Botão:** <tamanhos, raio, variantes, foco>.
- **Campo:** <altura, raio, borda, foco>.
- **Card / painel:** <raio, borda OU sombra, cabeçalho>. Nunca card dentro de card.
- **Selo / chip:** <...>.
- **Tabela:** <...>.
- **Gaveta / modal:** <...>.
- **Estado vazio:** <...>.

## 5. Layout

- Contêineres: <larguras>, margem lateral <16 → 40px>.
- Espaço: base 8px (<tokens>). 4px só dentro de componente pequeno.
- Grade 12, goteira <16–24>px, arranjos 8/4, 7/5, 4/8, 3/9.
- Raios: <por família>.
- Sombras: <alturas>.
- Movimento: <durações, curvas>, sempre com `prefers-reduced-motion`.

## 6. Regras daqui pra frente

### 6.1 Moldura igual em toda tela
Sobrelinha + título com ponto final + uma linha de subtítulo + controles à
direita (no celular descem).

### 6.2 Miolo diferente em cada tela
Cada tela tem uma estrutura dominante. Nunca a mesma forma repetida de tela em
tela. Antes de montar, nomeie a estrutura.

### 6.3 Números
Número grande `tabular-nums` + rótulo pequeno em maiúsculas; variação em chip
▲/▼; comparação em uma linha.

### 6.4 Cards
<borda OU sombra>. Um único bloco cheio na cor de ação por tela.

### 6.5 Imagem e ícones
Imagem real sempre que existir. Ícones só de <biblioteca>. Proibido emoji como
ícone.

### 6.6 Pouco texto
Nenhum parágrafo onde caiba um número, um gráfico ou um botão.

### 6.7 Acessibilidade e responsivo
AA (4,5:1 / 3:1) nos dois temas; leitura ≥ 15px; funciona a 360px sem rolagem
horizontal; toque ≥ 44px; `prefers-reduced-motion`.

### 6.8 Estrutura dominante de cada tela

| Tela | Estrutura dominante | Por quê |
|---|---|---|
| <Início> | <...> | <...> |
| <...> | <...> | <...> |

## 7. Rotina de verificação visual

Obrigatória em toda tarefa que mexe em tela. Só commitar depois de passar.

1. Varredura: `node <skill>/scripts/varredura.mjs .` sem ERRO.
2. Subir o app (`<comando>`) e abrir no navegador.
3. Entrar com usuário de teste do banco local (credencial fora do git).
4. Abrir a tela mexida em 360, 390 e 1440px, claro e escuro.
5. Rodar `scripts/medir-no-navegador.js` no console.
6. Comparar com as regras da Parte 6 e com a lista anti-IA.
7. Corrigir e repetir até não sobrar falha. Prints não vão para o repositório.
