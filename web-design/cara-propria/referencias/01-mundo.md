# 01. O mundo

O mundo é a decisão que a IA nunca toma sozinha. Sem ele, cada escolha (cor,
fonte, sombra, raio) vira a média da internet. Com ele, toda escolha tem uma
resposta: "combina com o material?".

## As quatro linhas

```
Material:  do que a interface é feita
Luz:       sombra macia OU borda de 1px; vidro/glow só se o material pede
Ação:      a única cor que chama clique, e onde ela pode aparecer
Voz:       família de título + família de texto, e por que combinam com o material
```

## Os cinco mundos dos casos

| Projeto | Material | Luz | Ação | Voz |
|---|---|---|---|---|
| Central (painel de negócio local) | papel mineral morno `#F5F4F1`, folhas brancas por cima | sombra macia de duas camadas, sem borda | muda por nicho: latão/terra na barbearia, laranja no pet, rosé na estética, azul sem nicho | Bricolage Grotesque 800 nos títulos (grotesca larga, com personalidade) + Source Sans 3 no texto |
| Mamãe Virei Dev (ranking de projetos) | mármore, papel rasgado, céu de afresco, pintura a óleo | luz dourada de fim de tarde; nada de vidro escuro | azul céu `#1677d4` | Montserrat + Roboto; Newsreader (serifa editorial), Oswald (placar de estádio), Cinzel (mito) em papéis fixos |
| Garimpo (prospecção 24/7) | papel neutro frio, tinta quase preta, seco | borda de 1px separa; sem sombra decorativa, sem gradiente, sem vidro | grafite `#1b1f26` (a ação é a tinta); azul só para foco e informação | Bricolage (título) + Instrument Sans (texto) + IBM Plex Mono (números e chaves) |
| Pega Oferta (caçador de oferta) | off-white quente `#f7f5f0` com listra diagonal de 1px a 2,6% | card elevado sem borda dura, sombra editorial | grafite na ação, terracota `#b45309` como marca (zero neon) | mesma dupla do Garimpo, mas número na família humanista com `tabular-nums` (nunca mono) |
| PageCraft (editor visual) | mesa de ferramenta neutra `#f4f4f2`, painéis brancos | borda fina, sombra só no que flutua (pop-over) | azul `#2563eb`, porque a página do usuário é que tem que brilhar | Inter + JetBrains Mono, raio 8px: ferramenta some para o conteúdo aparecer |

Repare: Garimpo e Pega Oferta usam a **mesma dupla de fontes** e mesmo assim não
se parecem. Material (frio e seco contra quente e listrado), luz (borda contra
sombra) e o jeito de mostrar número (mono contra humanista) bastam.

## Como achar o mundo de um projeto novo

1. **Do nicho, tire um objeto físico.** Barbearia: couro, latão, navalha. Pet:
   ração, coleira, pegada. Advocacia: papel timbrado, carimbo. Ranking de devs:
   olimpo, pódio, mármore. O objeto vira material.
2. **Do público, tire a luz.** Gente com pressa no celular: plano, alto contraste,
   sombra mínima. Público que compra com calma: mais profundidade, mais ar.
3. **Da ação, tire a cor.** Uma cor que não aparece em mais nada. Se o nicho já tem
   cor dona (verde de dinheiro, vermelho de urgência), prefira o tom sujo dela:
   terracota em vez de laranja neon, musgo em vez de verde limão.
4. **Do material, tire a letra.** Mármore pede serifa clássica no título. Painel
   de trabalho pede grotesca legível. Ferramenta pede neutra que some.

## Metáfora vira estrutura, não enfeite

O mundo não é só textura de fundo. No Mamãe Virei Dev, a página do projeto é "o
salão do projeto no Olimpo": o logo senta num trono, os números são gravados num
friso de pedra, as conquistas sobem em pedestais (o melhor no meio, mais alto), os
emblemas ficam numa estante com os que faltam apagados. Cada peça da metáfora
responde uma pergunta do visitante. Se a peça não responde pergunta nenhuma, sai.

## Travas que vale escrever

- "Nada de vidro escuro ou cara de IA" (Mamãe Virei Dev).
- "Identidade própria; nada de cores nem composição do projeto X" (Garimpo).
- "Sem sombra decorativa, sem gradiente, sem vidro: borda de 1px separa" (Garimpo).
- "Cor de acento: terracota fosco super discreto, zero neon" (Pega Oferta).

Escreva as suas no `decisions.md` ou no DESIGN.md. Trava escrita não deriva.
