---
name: evitar-template-generico
description: Auditoria e checklist para identificar e corrigir os sinais de "template genérico" em landings e sites (selo "rated" acima do título, três pessoas sorrindo no hero, gradiente azul/roxo, fileira de números sem fonte, cards de ícone iguais, logos falsos, banco de imagem clichê, texto de enchimento). Use antes de entregar qualquer site, ao revisar um layout de cliente ou de template comprado, ou quando disserem que algo "parece template", "parece genérico", "todo site é igual". Baseada em referências reais do que evitar (Zenith, Solarify, Oravo, Archevo, Vantaé, Formhaus, Barbershop, Nexora, Aerova).
---

# Evitar template genérico

Esta skill não é um estilo: é o **filtro final** para qualquer um dos estilos da pasta `estilos/`. Ela lista os sinais que fazem um site parecer intercambiável (troque o logo e a academia vira a barbearia) e diz como corrigir cada um.

**Anti-referências estudadas:** Zenith (advocacia), Solarify (energia solar), Oravo (dentista), Archevo (arquitetura), Vantaé (moda), Formhaus (academia), Barbershop, Nexora Paws (pet), Nexora Hire (vagas), Nexora (finanças), Aerova (voos).

## Como usar

1. Abra a página (screenshot ou código).
2. Passe pela lista abaixo e marque cada sinal encontrado.
3. Some os pontos. **0–3:** ok. **4–7:** genérico, corrija os de peso 2. **8+:** refaça a direção (escolha um dos estilos da pasta).
4. Entregue o relatório no formato do final.

## Os sinais (com peso e correção)

### Hero
| # | Sinal | Peso | Correção |
|---|---|---|---|
| 1 | Selo "★ Rated excellent 4.9/5" acima do título, sem fonte | 1 | Mostre a avaliação com fonte e volume ("4.9 no Google · 212 avaliações") e mova para perto do CTA |
| 2 | Três pessoas sorrindo para a câmera, recortadas | 2 | Foto real do cliente, da equipe trabalhando ou do resultado do serviço |
| 3 | Miniatura de vídeo com botão play "veja como funciona" no hero | 1 | Só se o vídeo existe e é bom; senão, remova |
| 4 | Título genérico que serve para qualquer empresa ("Soluções de qualidade para você") | 2 | Promessa que só esse cliente pode fazer (preço fixo, prazo, lugar, método) |
| 5 | CTA "Get Started" / "Saiba mais" | 1 | Verbo da ação real: "Agendar avaliação", "Pedir orçamento", "Reservar mesa" |

### Cor e tipo
| # | Sinal | Peso | Correção |
|---|---|---|---|
| 6 | Gradiente azul→roxo ou roxo como cor principal sem ser a marca | 2 | Paleta tirada do universo do cliente; um só acento |
| 7 | Mais de um acento competindo (amarelo + azul + verde) | 1 | Um acento, usado só em CTA e destaque |
| 8 | Fonte padrão sem decisão (Inter/Poppins/Montserrat em tudo) | 1 | Escolher família pelo estilo (veja as skills de estilo) |
| 9 | Título em dois tons (preto + cinza) em todas as seções | 1 | Usar no máximo 2 vezes na página |

### Estrutura
| # | Sinal | Peso | Correção |
|---|---|---|---|
| 10 | Fileira de 4 números redondos sem fonte ("14+ / 6 / 100% / 25.000+") | 2 | Só números reais com definição; ou trocar por prazo, processo ou caso |
| 11 | Grade de 3 ou 6 cards de ícone de linha + título + 2 linhas iguais | 2 | Lista com conteúdo de verdade, acordeão, tabela ou fotos do serviço |
| 12 | Etiqueta em pílula + título centralizado em toda seção | 1 | Variar: seções numeradas, títulos alinhados à esquerda, texto corrido |
| 13 | Faixa de logos "logoipsum" ou de marcas que não são clientes | 2 | Clientes reais com permissão, integrações, certificações (CRC, OAB) ou nada |
| 14 | Mesmo card (raio, sombra, padding) para tudo | 1 | Hierarquia: alguns blocos sem card, alguns em cor sólida, alguns só foto |
| 15 | Botão com seta dentro de círculo em todos os CTAs | 1 | Um padrão de botão principal e um secundário, sem enfeite repetido |

### Imagem
| # | Sinal | Peso | Correção |
|---|---|---|---|
| 16 | Clichê do ramo: martelo e balança (direito), aperto de mão (consultoria), calculadora e gráfico (contabilidade), capacete sorrindo (serviço), dente perfeito (dentista) | 2 | Foto do lugar, da equipe, do processo ou do detalhe do trabalho |
| 17 | Fotos de bancos diferentes, com luz e cor diferentes | 1 | Uma direção de arte: tratar todas com a mesma curva, temperatura e grão |
| 18 | Ilustração 3D brilhante genérica ou mockups flutuando sem função | 1 | Fragmentos reais do produto ou fotografia |

### Texto
| # | Sinal | Peso | Correção |
|---|---|---|---|
| 19 | Texto de enchimento (lorem, frases sem sentido, nomes de peixe como no Solarify) | 2 | Texto real, específico, revisado |
| 20 | Adjetivos vazios: "excelência", "qualidade", "inovação", "soluções", "experiência única" | 1 | Fatos: ano, endereço, equipe, prazo, o que está incluído, preço |
| 21 | Depoimentos sem nome completo, foto ou contexto | 1 | Nome, contexto ("cliente desde 2021", "MEI de design") e, se possível, fonte |
| 22 | Assinatura falsa em script, certificados decorativos, prêmios sem nome | 2 | Remover; mostrar só credenciais verificáveis |
| 23 | A mesma frase repetida em dois blocos (Zenith: "We provide robust legal protection…" ×3) | 2 | Cada bloco diz uma coisa diferente |

## O teste da troca

Cubra o logo. Se o site poderia ser de outro negócio do mesmo ramo, ou de outro ramo, **é genérico**. Pergunte:

- O que só esse cliente pode dizer? (lugar, história, método, preço, prazo, equipe)
- Que imagem só esse cliente tem?
- Que movimento ou detalhe conta algo sobre o negócio? (ex.: o número da temperatura em um spa, a palavra que se abre em um bar)

Pelo menos **uma resposta para cada pergunta** precisa estar visível na primeira dobra ou logo abaixo.

## Formato do relatório

```
## Auditoria anti-template: <nome da página>

Pontuação: X (0–3 ok · 4–7 genérico · 8+ refazer)

### Sinais encontrados
- [#10, peso 2] Fileira "14+ / 6 / 100% / 25.000+" sem fonte → trocar por ...
- ...

### Teste da troca
- Só esse cliente diz: ...
- Imagem própria: ...
- Detalhe que conta o negócio: ...

### Prioridade de correção
1. ...
2. ...
3. ...

Estilo sugerido (se 8+): estilo-...
```

## Combine com

Qualquer `estilo-*` desta pasta (é o passo final de todos), `hallmark audit` para o lint de padrões de IA e `tapa-de-ux` para a revisão de UX.
