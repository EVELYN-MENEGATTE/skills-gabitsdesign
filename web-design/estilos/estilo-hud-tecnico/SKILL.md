---
name: estilo-hud-tecnico
description: Direção visual "HUD técnico" para sites, com estética de interface de instrumento: fonte mono ou matricial, menus entre colchetes, rótulos com //, anotações com linha-guia sobre a imagem, miras, cantos de enquadramento, grade técnica, meio-tom/ASCII e um acento elétrico. Use para IA aplicada, deep tech, hardware, chips, aeroespacial, defesa, robótica, visão computacional, biotech, healthtech, indústria, usinagem, cibersegurança ou laboratório; ou quando pedirem "estilo HUD", "futurista técnico", "cara de painel de controle", "tipo Iris/Vector/Quorum/Atomic Sleep".
---

# Estilo: HUD técnico

O site parece a tela de um instrumento de precisão: o produto aparece **sendo analisado**, com medições, status e anotações em volta. Transmite rigor, tecnologia de ponta e controle.

**Referências estudadas:**
- **Aeroespacial:** "Engineering Air Superiority", avião em nuvem de pontos com callouts de especificação.
- **Chip:** "engineered intelligence", cinza-claro, fonte geométrica modular, molduras de painel, meio-tom.
- **Vector:** detecção de pose, foto P&B granulada com esqueleto laranja e ASCII.
- **Atomic Sleep / Aura6:** "Your body's nightly firmware update", DNA em vidro roxo, caixas tracejadas de status.
- **Iris:** "See what others [miss].", olho em escaneamento, faixas de status, selo com código de barras.
- **Usinagem CNC:** "Built to print with zero deviation", peça desfocada, miras, marcadores [01]–[08], mostrador circular, certificações.
- **Quorum:** "Your team, and the agents that work with them", moldura com brilho rosa, cursores nomeados de pessoas e agentes.

## Quando usar / quando não

- **Use** quando o produto é técnico e **mensurável** (precisão, velocidade, acurácia, tolerância) e o comprador valoriza rigor.
- **Não use** para serviço local, varejo, gastronomia, bem-estar "suave", infantil ou qualquer marca que precise parecer acolhedora. Também não use só "porque é bonito": sem dados reais, vira fantasia gamer.

## DNA

### Cor
Duas bases possíveis e **um acento elétrico**.

```css
/* Base escura (aeroespacial, Vector, Atomic Sleep, Quorum) */
:root {
  --bg: #0a0a0b; --surface: #121214; --line: rgba(255,255,255,.12);
  --ink: #e9e9e6; --muted: #8b8b86;
  --accent: #ff5a1f; /* laranja; alternativas: vermelho #ff2a1f, roxo #8b5cf6, rosa #f472b6, azul #2f5bff */
}
/* Base clara "laboratório" (chip, Iris, CNC) */
:root {
  --bg: #e9e9e7; --surface: #f4f4f2; --line: rgba(0,0,0,.18);
  --ink: #161616; --muted: #6d6d69;
  --accent: #ff2a1f;
}
```

O acento marca: o CTA principal, as anotações, a palavra-chave do título e os status ativos.

### Tipografia
- **Mono como voz principal:** *JetBrains Mono*, *IBM Plex Mono*, *Geist Mono*, *Space Mono* ou *Departure Mono* nos menus, rótulos, botões, anotações e números.
- **Título:** escolha um caminho.
  - Matricial/pontos: *Doto*, *Workbench* ou *DotGothic16*, com "Engineering Air Superiority".
  - Geométrica modular: *Michroma*, *Orbitron* (com moderação) ou *Syncopate*, com "engineered intelligence" em duas cores.
  - Grotesca limpa + mono: *Manrope*, *Geist* ou *Space Grotesk* no título e mono no resto (Iris, Atomic Sleep, CNC). É o caminho mais seguro.
- **Sintaxe de código:** menu `[Product] [Docs]` ou `//Home`; rótulos `//ADVANCED AEROSPACE SYSTEMS`, `AURA6 // NIGHT PROTOCOL`; palavra-chave entre colchetes no título: "Not just **[data.]**".

### Imagem
O produto ou o sujeito aparece **sob análise**:
- **Nuvem de pontos / partículas** com gradiente quente-frio (avião).
- **Foto P&B granulada** com esqueleto de detecção, caixas e IDs (`TRACK_ID: #04821`, `KEYPOINTS: 17/17`).
- **Objeto 3D em vidro** colorido no acento (DNA).
- **Close de olho ou rosto** com textura de scan e faixas de status.
- **Peça industrial desfocada** com especificações por cima.
- **Desenho técnico/isométrico** em traço fino como textura de fundo.
- Texturas: meio-tom (halftone), ASCII (`X=+:`), pixels quadrados, ruído, scanlines.

### Elementos de interface (o "kit HUD")
- **Callout com linha-guia:** caixinha mono com borda fina ligada por uma linha em cotovelo a um ponto da imagem ("MACH 2.4 · Maximum Velocity", "CORTISOL DOWN").
- **Cantos de enquadramento:** botões e cards com só os 4 cantos desenhados ┌ ┐ └ ┘.
- **Miras** (+) espalhadas, marcadores `[01]…[08]`, régua com marcações, mostrador circular com texto em volta.
- **Caixas tracejadas** de status ("REGEN RUNNING", "DATA LOCKED", "RENDER_04 · SCAN COMPLETE").
- **Faixas de status** de ponta a ponta: `>>>> RETINAL SCAN · ACTIVE → BIOMARKER DEPTH · 0.34MM <<<<`.
- **Painel de dados** tipo etiqueta técnica: selo, código de barras, "EST. 1993", "99.5% ACC".
- **Texto vertical** nas margens: "FULL TRACEABILITY", "5-DAY LEAD TIME".
- **Grade técnica** de fundo (quadriculado ou colunas finas) e molduras de painel.
- **Cursores nomeados** (Quorum) quando o produto é colaborativo: "Theo", "Planner-agent".

### Layout
- Hero dividido: texto e CTAs à esquerda, sujeito analisado à direita, ou texto central dentro de uma moldura (chip, Quorum).
- Linha de **números em blocos** no rodapé do hero (12 / 40+ / 5,000+ / 24/7), ou passos numerados grandes (1 //INITIATE, 2 //PROTOCOL RUNS, 3 //WAKE OPTIMIZED).
- Faixa de logos ou **certificações reais** (ISO 9001, AS9100D, SOC 2) no lugar de "trusted by".

## Seções típicas
1. **Hero:** rótulo `//`, título, subtítulo técnico, 2 CTAs com cantos (ação concreta: "Upload CAD →", "Request quote", "See it live"), imagem analisada com 3 a 5 callouts.
2. **Prova:** certificações, fábricas, clientes reais e números com unidade.
3. **Como funciona:** 3 passos numerados em mono, cada um com estado ("Firmware applied. Body updated.").
4. **Especificações:** tabela técnica (parâmetro · valor · unidade · tolerância).
5. **Demonstração:** vídeo ou interação mostrando o sistema detectando, calculando ou gerando.
6. **Casos/aplicações:** cards com moldura de painel e ID.
7. **CTA + rodapé:** faixa de status final, contato técnico (engenharia, vendas) e docs.

## Movimento

| Efeito | Como fazer | Valores |
|---|---|---|
| Texto "digitando" / decodificando | caracteres aleatórios que se resolvem no texto final | 20–40 ms por caractere, até 1 s |
| Callouts aparecendo | linha-guia desenhando (`stroke-dashoffset`) e depois a caixa | 0.4 s + 0.3 s, stagger de 150 ms |
| Varredura (scan) | faixa de luz ou linha percorrendo a imagem | 2–3 s, `linear`, em loop |
| Faixa de status | marquee contínuo | 25–40 s por volta |
| Números de telemetria | valores oscilando levemente perto do real | a cada 1–2 s |
| Cursores nomeados | se movem em trajetórias suaves e param | 3–6 s |
| Cantos do botão no hover | os 4 cantos se afastam 4 px | 0.2 s |

Movimento preciso, linear ou `cubic-bezier(.2,0,0,1)`. Sem bounce. Desligue loops com `prefers-reduced-motion`.

## Voz do texto
- Técnica e verificável: "Every part is machined to your drawing, inspected on CMM, and shipped in as little as 5 days."
- Unidades e números reais: ±0.005 mm, 112 ms, 99.5%, 5-day lead time.
- Metáfora de sistema, se combinar com a marca: "Your body's nightly firmware update".
- Rótulos e status em caixa alta mono, curtos.

## Armadilhas
- **Dados de enfeite:** callouts com números inventados destroem a credibilidade. Cada anotação deve ser verdade sobre o produto.
- **Excesso de kit:** mira + barcode + ASCII + scan + grade + cursor na mesma tela vira fantasia sci-fi. Escolha 3 ou 4 elementos.
- **Mono em parágrafo longo** cansa. Use sans no corpo de texto.
- **Contraste:** cinza mono pequeno sobre preto costuma falhar AA.
- **Fontes "futuristas"** (Orbitron, Audiowide) em excesso ficam datadas. Prefira grotesca + mono.

## Checklist
- [ ] Toda anotação, número e status é real
- [ ] Um acento elétrico, só nos pontos de ação e dado
- [ ] No máximo 3 ou 4 elementos do kit HUD por tela
- [ ] Mono em rótulos e UI; sans no texto corrido
- [ ] CTA com verbo técnico concreto
- [ ] Contraste AA e animações desligáveis

## Combine com
`stageshow` (interfaces e painéis com cara de real), `hallmark` ou `impeccable` (construção), `refinar-secao` (para limpar cada bloco) e `evitar-template-generico` no final.
