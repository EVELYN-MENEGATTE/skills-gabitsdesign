---
name: estilo-produto-em-fragmentos
description: Direção visual "Produto em fragmentos" para landings de apps, plataformas e serviços digitais, com fundo claro e amigável, o produto mostrado em pedaços soltos de interface (balão de chat, card, barra de progresso, roteiro), imagens dentro do título e detalhes "vivos". Use para app, startup, marketplace, ferramenta com IA, agência digital de conteúdo, plataforma de agendamento ou viagem; ou quando pedirem "tipo Roava/Reelux/Chekkit", "landing de app que não pareça SaaS genérico", "mostrar o produto sem print de tela".
---

# Estilo: Produto em fragmentos

Em vez de um print de dashboard inteiro, o site mostra **os momentos** do produto: uma pergunta no chat, um card de resultado, uma barra quase cheia. A pessoa entende o que o app faz sem ler manual. O tom é leve, claro e humano.

**Referências estudadas:** Roava (viagens com IA), Reelux (vídeos curtos), Chekkit (CRM), "Bring your projects, tasks and team together".

## Quando usar / quando não

- **Use** para produto digital com uma tarefa central fácil de mostrar em 3 ou 4 momentos.
- **Não use** para serviço presencial sem app (veja `estilo-profissional-caloroso`) nem para software técnico em que o comprador precisa ver a tela inteira (aí, combine com print real no `estilo-saas-escuro`).

## DNA

### Cor
Branco ou off-white, um azul ou cor de marca saturada, um navy profundo e um acento quente pequeno.

```css
:root {
  --bg: #ffffff;
  --bg-soft: #eff4fb;   /* rodapé e seções suaves */
  --ink: #0b1220;
  --muted: #5d6676;
  --brand: #2f6fe4;     /* cor da marca: troque pela do cliente */
  --navy: #0d1b33;      /* cards sólidos e botões escuros */
  --warm: #f0643c;      /* check, status "pronto", detalhe */
  --card: #ffffff;
  --shadow: 0 20px 40px -20px rgba(13,27,51,.25);
}
```

Variações: lavanda suave com roxo (Reelux) ou foto de natureza como fundo do produto (Chekkit).

### Tipografia
- **Uma grotesca larga e simpática:** *Familjen Grotesk*, *Bricolage Grotesque*, *Onest*, *Funnel Display*, ou *General Sans*/*Satoshi* (Fontshare). Títulos de 56 a 96 px, peso 500–600, tracking de -0.03em.
- Texto de 16 a 18 px na mesma família, cinza `--muted`.
- Itens de interface (chips, cards) em 13 a 15 px, como num app real.

### Imagem
- Fotos de pessoas **usando o resultado** (viajando, gravando, trabalhando), não olhando para a câmera.
- **Fragmentos de UI** por cima das fotos: balão de chat, card de roteiro, toast "Voo reservado ✓", barra de progresso "Quase pronto". Brancos, com raio de 20–28 px e sombra suave.
- **Imagem dentro do título:** foto em cápsula no meio da frase ("Every [foto] journey, planned [foto] around you"). Ícones pequenos também podem entrar no texto ("short-form [ícone] videos").
- Um objeto 3D ou foto recortada no hero pode funcionar (Roava: janela de avião com mala), se for feito com cuidado.

### Layout
- Hero centralizado, título curto, 2 CTAs (sólido + vidro).
- Seção numerada discreta "(01) Por que [marca]" com prova à direita ("50 mil viajantes em 120 países").
- **Colagem assimétrica:** foto grande no centro com etiqueta ("Santorini · 7 dias"), foto pequena à esquerda, cápsula vertical à direita, número grande alinhado.
- **Fileira de 3 cards altos:** um sólido navy com texto e CTA; um com foto e chat por cima; um na cor da marca com rota tracejada e card de resultado.
- Números em 4 colunas separadas por linhas **tracejadas** com pontinhos nas pontas.

## Seções típicas

1. **Hero:** título + subtítulo + CTAs + imagem-símbolo.
2. **(01) Por quê:** título com imagens inline + colagem + números.
3. **Como funciona:** os 3 cards de fragmentos (pedir → a IA/serviço monta → resultado organizado).
4. **Carrossel de exemplos reais:** vídeos verticais com player (Reelux) ou destinos.
5. **Depoimento único e grande** com avatares para trocar; nome + contexto de uso.
6. **CTA em bloco colorido** grande ("Where to next?") com fragmentos flutuando: "Voo reservado", "Kyoto em outubro · quase pronto".
7. **Rodapé suave:** "Diga oi" + e-mail, **detalhes vivos** ("Planejando agora: Kyoto em outubro" · "Agora: Lisboa, 11:02"), newsletter, botões redondos sobrepostos de redes, nome gigante desbotado ao fundo.

## Movimento

| Efeito | Como fazer | Valores |
|---|---|---|
| Fragmentos entrando | `translateY(16px) scale(.96)` → normal, com leve rotação | 0.5 s, `cubic-bezier(.34,1.3,.64,1)` (pequeno overshoot), stagger de 120 ms |
| Chat "digitando" | 3 pontos e depois a mensagem aparece | 1.2 s antes da resposta |
| Rota tracejada | `stroke-dashoffset` do path SVG até 0, com avião seguindo (`offset-path`) | 2 s ao entrar na tela |
| Barra de progresso | `scaleX` até 85% | 1.2 s |
| Ícones de redes flutuando no hero | `translateY` senoidal ±6 px | 4–6 s, infinito, desencontrado |
| Imagem inline no título | cápsula expande a largura de 0 até o tamanho final | 0.7 s depois do texto |

Pode ser um pouco mais lúdico que os outros estilos, mas sem confete nem bounce exagerado.

## Voz do texto

- Fala como gente: "Diga como você gosta de viajar. Rotas, estadias e os pequenos momentos, resolvidos."
- Depoimentos com detalhe concreto: "Pedi manhãs lentas e comida boa. Nunca abri uma planilha."
- Nomes nos fragmentos (Ama, Kyoto, 09:00 Fushimi Inari) deixam tudo crível.

## Armadilhas

- Fragmentos demais viram bagunça: no máximo 2 por bloco.
- Card de UI que não existe no produto real é propaganda enganosa. Use telas ou estados reais, só recortados.
- Gradiente lavanda com ícones flutuando (Reelux) já está ficando batido; só use se a marca pedir.
- Detalhes "vivos" (hora, cidade, "planejando agora") precisam ser verdadeiros ou claramente ilustrativos.

## Checklist

- [ ] O produto é entendido pelos fragmentos, sem ler parágrafo
- [ ] Fragmentos baseados em telas reais
- [ ] Um depoimento forte em vez de vários fracos
- [ ] Imagens inline no título com texto alternativo (ou `aria-hidden` se forem decorativas)
- [ ] Animações desligadas com `prefers-reduced-motion`

## Combine com

`stageshow` para montar os fragmentos de UI com cara de real, `hallmark` para a página, `tapa-de-ux` para revisar e `evitar-template-generico` no final.
