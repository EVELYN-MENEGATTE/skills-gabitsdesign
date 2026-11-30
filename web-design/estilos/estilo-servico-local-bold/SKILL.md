---
name: estilo-servico-local-bold
description: Direção visual "Serviço local bold" para sites de prestadores de serviço com atendimento rápido, com fundo escuro, laranja ou amarelo de segurança, títulos condensados em caixa alta, telefone e orçamento no hero. Use para eletricista, encanador, chaveiro, desentupidora, ar-condicionado, guincho, dedetização, reformas, energia solar, oficina, assistência técnica ou serviço de emergência; ou quando pedirem "tipo Plumbing done right/POWER, DONE RIGHT/Sawlpv", "site que converte ligação", "visual forte para serviço".
---

# Estilo: Serviço local bold

O objetivo é **uma ligação ou um WhatsApp em menos de 10 segundos**. Visual forte, contraste alto, títulos curtos que soam como promessa de quem resolve.

**Referências estudadas:** Plumbing, done right (Fernway); POWER, DONE RIGHT. (eletricista com faixa laranja "Outage? We're 40 minutes away."); Sawlpv (eletricista com formulário no hero).

## Quando usar / quando não

- **Use** quando o cliente precisa ser chamado agora ou pedir orçamento rápido, e a área de atendimento é local.
- **Não use** para serviço de relacionamento longo e consultivo (veja `estilo-profissional-caloroso`) nem para marca de luxo.

## DNA

### Cor
Fundo escuro + cor de segurança. O amarelo ou laranja tem que ter função: urgência, CTA, status.

```css
:root {
  --bg: #0e1216;        /* azul-noite quase preto */
  --bg-2: #151b21;
  --paper: #f3f1ec;     /* seções claras alternadas */
  --ink-dark: #f3f1ec;  /* texto sobre escuro */
  --ink: #0e1216;       /* texto sobre claro */
  --muted: #8b939b;
  --safety: #ff5a1f;    /* laranja; alternativa: amarelo #f5c518 */
  --ok: #3ecf8e;        /* "disponível agora" */
}
```

### Tipografia
- **Títulos:** grotesca condensada pesada em caixa alta: *Archivo* (Condensed ExtraBold/Black), *Barlow Condensed* 800, *Anton* ou *Oswald* 700. Quebra de linha a cada palavra-chave: "POWER, / DONE / RIGHT."
- **Texto:** *Barlow*, *Archivo* ou *Inter Tight* de 16 a 18 px (o público lê no celular, às vezes com pressa).
- **Telefone em destaque**, com números tabulares, grande e clicável (`tel:`).

### Imagem
- Profissional real trabalhando, com luz dramática e fundo escuro. Se possível, a equipe do próprio cliente com uniforme.
- Antes/depois, veículo identificado, ferramenta em close.
- Evite banco de imagem de "técnico sorrindo com capacete".

### Layout
- **Hero com conversão imediata:** título + subtítulo + botões "Ligar agora" e "Pedir orçamento" + **ou** formulário curto (nome, telefone, serviço) no próprio hero (Sawlpv).
- **Faixa de urgência** na cor de segurança: "Falta de luz? Chegamos em 40 minutos." com o número ao lado.
- **Barra fixa no mobile** com Ligar e WhatsApp sempre visíveis.
- Chips de serviço no hero ("Fiação", "Quadro de luz", "Tomadas", "Carregador de carro elétrico").
- Bloco de **verificação de área**: "Atende no meu bairro?" com campo de CEP.

## Seções típicas

1. **Hero escuro** com título condensado, foto do profissional, CTAs e prova rápida ("★ 4.8 no Google · 320 avaliações · Licenciado e com seguro").
2. **Faixa de urgência** laranja/amarela.
3. **Serviços:** grade de 6 com nome, uma linha e "a partir de R$". Um card em destaque (o carro-chefe).
4. **Orçamento rápido:** calculadora ou formulário de 3 campos ("Orçamento de carregador EV em 30 segundos").
5. **Garantias:** 3 ou 4 compromissos concretos ("Preço fechado antes de começar", "Garantia de 12 meses", "Limpamos tudo ao sair").
6. **Avaliações reais** com fonte (Google), data e bairro.
7. **Área de atendimento:** mapa simples ou lista de bairros.
8. **Contato:** "Água onde não deveria? (21) 9XXXX-XXXX" grande + horário (24h?).

## Movimento

Pouco e funcional:

| Efeito | Como fazer | Valores |
|---|---|---|
| Título por linha | linhas condensadas subindo com máscara | 0.6 s, 80 ms entre linhas |
| Pulso no "disponível agora" | ponto verde com `box-shadow` pulsando | 2 s, infinito |
| Contador do orçamento | valor animando quando o usuário muda as opções | 0.4 s |
| Barra fixa no mobile | aparece depois de 30% de scroll do hero | 0.25 s |

Nada que atrase o clique no telefone.

## Voz do texto

- Direto, sem rodeio: "Encanamento, bem feito." / "Vazamento? Chegamos em 40 minutos."
- Diga **preço ou faixa de preço**, prazo de chegada, garantia e área.
- Use a linguagem do cliente: "chuveiro queimou", "disjuntor caindo", não "soluções elétricas residenciais".

## Armadilhas

- Amarelo + preto + capacete de banco de imagem = genérico instantâneo (Sawlpv beira isso). Diferencie com foto própria e texto específico.
- Formulário longo no hero mata conversão. Máximo 3 campos.
- Telefone escondido no menu: erro grave.
- Velocidade: esse público está no 4G. Imagens em AVIF/WebP, sem vídeo pesado.

## Checklist

- [ ] Ligar/WhatsApp visível no hero e fixo no mobile
- [ ] Prazo de atendimento, garantia e faixa de preço declarados
- [ ] Avaliações com fonte real
- [ ] Área de atendimento clara
- [ ] Página carrega rápido no 4G (LCP < 2.5 s)
- [ ] Fotos do próprio cliente sempre que possível

## Combine com

`hallmark` para construir e `tapa-de-ux` para revisar (foco em formulário e conversão), `evitar-template-generico` no final.
