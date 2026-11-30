---
name: estilo-noturno-cinematografico
description: Direção visual "Noturno cinematográfico" para sites e landings, com fundo escuro e quente, serifada fina, foto ou vídeo em tela cheia e movimento lento. Use para bar, restaurante, hotel, spa, vinho, joalheria, perfumaria, evento noturno, escritório de luxo ou versão premium de serviço; ou quando pedirem "estilo noturno", "cinematográfico", "dark luxuoso", "tipo EMBER/Nocturne/Tepida/Zero".
---

# Estilo: Noturno cinematográfico

O site funciona como a entrada de um lugar à noite: escuro, quente, com pouca informação por tela e a foto fazendo o trabalho. A sensação é de "entrar", não de "ler".

**Referências estudadas:** EMBER, Marlo's, Nocturne (bar), Harlow & Vane, Tepida (termas), Zero (SaaS escuro com fotografia de paisagem).

## Quando usar / quando não

- **Use** quando a experiência física é o produto (bebida, comida, estadia, ritual, objeto de luxo) ou quando o cliente quer parecer exclusivo.
- **Não use** para serviço de urgência, e-commerce de catálogo grande ou público que precisa de informação rápida (horário de clínica, preço de plano). Nesses casos, use `estilo-profissional-caloroso` ou `estilo-servico-local-bold`.

## DNA

### Cor
Fundo quase preto puxado para o marrom ou vinho, nunca `#000` puro. Um único acento, usado em menos de 5% da tela.

```css
:root {
  --bg: #120d0b;        /* fundo */
  --bg-2: #1c1410;      /* blocos alternados */
  --wine: #3d1216;      /* seção de destaque (opcional) */
  --ink: #efe6da;       /* texto principal, creme */
  --muted: #9c8f80;     /* texto secundário */
  --line: rgba(239,230,218,.12);
  --accent: #c2643a;    /* brasa: só em CTA, ponto ativo, detalhe */
}
```

Variações: vinho (`#4a1418` + creme), verde-garrafa (`#0f1f1a` + dourado `#b08d57`), ou frio como o Zero (`#0b0b0b` + paisagem dessaturada, sem acento).

### Tipografia
- **Display:** serifada de alto contraste, fina ou regular, nunca bold. Opções gratuitas: *Instrument Serif*, *Cormorant Garamond*, *Fraunces* (opsz alto, peso 300). Use itálico para a frase de clima ("Come in / from the cold").
- **Texto:** sans neutra e pequena: *Geist*, *IBM Plex Sans* ou *Hanken Grotesk*, de 14 a 16 px, `letter-spacing` levemente positivo em labels.
- **Escala:** o nome da marca pode ir a 18–22 vw. Títulos de seção ficam entre 40 e 64 px, sem negrito.
- Labels em caixa alta com tracking de 0.12em: "RESERVAS", "AFTER HOURS".

### Imagem
- **Uma direção de arte só:** mesma luz (âmbar baixo, vela, neon quente ou névoa), mesmo grão. Todas as fotos parecem da mesma noite.
- Vídeo de fundo curto em loop (água, fumaça, chama, copo sendo servido), escurecido com overlay de 40–60%.
- Fotos podem ter **grão** (`filter` + PNG de ruído a 6–10% de opacidade) e **vinheta**.

### Layout
- Hero em tela cheia, texto mínimo (marca + uma frase + um CTA discreto).
- Muito respiro vertical (120–200 px entre seções). Poucas colunas.
- Alterne o fundo das seções (`--bg` / `--bg-2` / `--wine`) em vez de usar cards com borda.
- Feche com a **assinatura gigante** do nome no rodapé.

## Seções típicas (ordem sugerida)

1. **Hero:** vídeo ou foto em tela cheia, nome da marca enorme ou frase em itálico, CTA "Reservar" pequeno no canto.
2. **Manifesto:** um parágrafo grande (32–44 px) que acende do cinza para o creme com a rolagem.
3. **Assinaturas:** pratos, drinks, quartos ou tratamentos em grade de fotos com legenda curta. Sem preço gritando; se houver, fica pequeno.
4. **Atmosfera:** fotos tipo polaroid espalhadas e levemente rotacionadas, com frase curta ("Every corner is lit like a last scene").
5. **Programação/agenda:** lista centralizada em serifada, um item por linha, destacando um por vez no hover.
6. **Faixa rolante** (marquee) com palavras do universo: "After hours · Cocktails · Vinyl".
7. **Reserva/contato:** formulário curto ou link do sistema de reservas, endereço, horário.
8. **Rodapé:** nome gigante (15–25 vw) em serifada, com foco de luz radial atrás.

## Movimento (o que faz o estilo)

| Efeito | Como fazer | Valores |
|---|---|---|
| Fade com zoom-out no hero | `opacity 0→1`, `scale 1.08→1` | 1.6–2.4 s, `cubic-bezier(.2,.7,.2,1)` |
| Texto subindo por linha | cada linha com `overflow:hidden`, `translateY(100%)→0` | 0.9 s, 80–120 ms entre linhas |
| **Palavra que se abre** | nome partido em 2 spans; com scroll, metades vão para `translateX(∓30vw)` e revelam a foto do meio | ligado ao scroll (ScrollTrigger `scrub`) |
| **Número fixo que muda** | número grande `position: sticky`; troca o valor (90° → 45° → 08°) por seção e faz crossfade da foto | troca em 0.5 s |
| Polaroids caindo | `rotate(±6deg)`, `translateY(-40px)→0`, `opacity` | stagger de 120 ms |
| Parágrafo que acende | cor por palavra de `--muted` para `--ink` conforme o scroll | ligado ao scroll |
| Círculos pulsando | 2–3 círculos concêntricos com `scale 1→1.15` e `opacity` | 3–4 s, infinito, `ease-in-out` |

Tudo lento. Nada de bounce, nada abaixo de 0.6 s em entradas grandes. Respeite `prefers-reduced-motion` (desligue scrub e loops).

## Voz do texto

- Frases curtas, sensoriais, em segunda pessoa: "Entre. Fique até fechar." / "A última mesa é sempre a melhor."
- Sem jargão de marketing ("experiência única", "ambiente diferenciado").
- Informação prática (endereço, horário, reserva) fica clara e sem poesia.

## Armadilhas

- Escuro demais: texto `--muted` abaixo de 4.5:1 de contraste. Confira.
- Vídeo pesado: use no máximo 3–5 MB, `poster`, `preload="metadata"` e versão estática no mobile.
- Seção com altura em `vh` (hero 100vh, "palavra que se abre" em 92vh) quebra dentro de canvas/iframe e varia com a barra do navegador no celular. Prefira `clamp()` em px (ex.: hero `clamp(620px, 48vw + 200px, 920px)`) e, até 760 px, transforme efeitos laterais (palavra que se abre) em coluna sem animação.
- Misturar fotos de bancos diferentes quebra a atmosfera. Se não houver foto própria, trate todas igual (mesma curva, grão, temperatura).
- Serifada bold em tudo vira "convite de casamento". Mantenha peso fino.

## Checklist antes de entregar

- [ ] Todas as fotos parecem da mesma noite (luz, cor, grão)
- [ ] Um só acento, usado só no essencial
- [ ] Hero com no máximo marca + 1 frase + 1 CTA
- [ ] Pelo menos um movimento "de assinatura" ligado ao negócio (palavra que se abre, número que muda)
- [ ] Endereço, horário e reserva achados em menos de 5 s
- [ ] Contraste AA no texto secundário e `prefers-reduced-motion` respeitado

## Combine com

Construção: `hallmark`. Polimento: `make-interfaces-feel-better`. Revisão: `tapa-de-ux`. Antes de entregar, rode `evitar-template-generico`.
