# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users
Pessoas de 30 a 55 anos com pele sensível, cansadas de rotinas de muitos passos, que querem poucos produtos e saber exatamente o que vai neles. Chegam pelo celular, quase sempre por indicação ou rede social, e decidem com calma. **[não confirmado — público do briefing fictício em `web-design/estilos/TEMAS.md`]**

## Product Purpose
Landing page da Alecrim, marca de cosmética botânica feita em lotes de 300 frascos num sítio em Colombo (PR). O site precisa fazer a pessoa entender em segundos o que a marca vende (produtos simples para lavar, tratar e hidratar o rosto), escolher uma das três rotinas e mandar o pedido pelo WhatsApp. Sucesso = pedido iniciado no WhatsApp com rotina, tipo de pele e nome preenchidos.

É também uma demo do portfólio da GabitsDesign no plano **Site Plus** (uma página, até 10 seções, formulário que monta a mensagem do WhatsApp).

## Positioning
"Cinco ingredientes, no máximo. Nenhum que você não saiba pronunciar." A marca mostra o que vai em cada produto e de onde vem cada planta (sítio próprio, cidade vizinha, cooperativa). A Marta, que formula, responde cada pedido e indica a menor rotina que resolve. **[não confirmado — marca fictícia]**

## Operating Context
- Venda sem carrinho: o pedido é uma mensagem no WhatsApp; frete e pagamento combinados na conversa.
- Envio pelos Correios para todo o Brasil; retirada no sítio no 1º sábado do mês.
- Três rotinas: Manhã (3 produtos, R$ 242), Noite (2, R$ 190), Pele reativa (2, R$ 172). **[não confirmado — preços fictícios]**

## Capabilities and Constraints
- HTML/CSS/JS estático, sem framework, publicado como artefato do Claude e depois no portfólio (Cloudflare Pages).
- Escopo do plano Plus (ver `PLANOS.md` do GabitsDesign-Site): uma página, até 10 seções, formulário que gera mensagem do WhatsApp; animações avançadas de rolagem permitidas.
- Sem backend: nada é salvo, nenhum pagamento no site.

## Brand Commitments
- Nome Alecrim, frase do rodapé "Feito devagar, no tempo da planta.", título "Pele, calmamente cuidada." (briefing).
- Paleta e fontes do briefing do estilo editorial claro: papel `#f4f0e8`, sálvia `#5e6b4e`, mata `#1d2a24`; Fraunces + Hanken Grotesk.
- Gravuras em traço único sálvia (plantas, frasco, canteiro com araucárias) desenhadas para o site.
- Texto simples, frases curtas, sem tom comercial (pedido da Evelyn em 2026-12-02).

## Evidence on Hand
- Fotos com licença livre: série de Polina Kovaleva (Pexels), Ahmet Koç, Babette Landmesser e Corina Rainer (Unsplash). Créditos no ícone (i) do rodapé.
- **Fictício e marcado como tal:** a marca, a Marta, as 6 avaliações e a média 4,8/126, preços, endereço (Estrada do Capivari, km 4), WhatsApp (41) 99876-5432, e-mail `contato@alecrim.example`, Instagram. Não usar como prova real.

## Product Principles
1. Dizer o que é, para quem e como comprar antes de qualquer efeito.
2. Mostrar ingredientes e origem em vez de adjetivos.
3. Menos passos: a página indica a menor rotina, não empurra produto.
4. Pedido em uma mensagem: nada de cadastro ou carrinho.

## Accessibility & Inclusion
- Texto AA em todo o site; áreas de toque ≥ 44 px no celular.
- Movimento reduzido respeitado (a cena do frasco vira lista estática).
- Leitura simples, para quem lê pouco (pedido da Evelyn).

## Adicional fora do plano

- Frasco em 3D (Three.js/WebGL) na seção "O sérum por dentro", pedido em 2026-12-02. Pelo `ANIMACOES-PLANO-PRO.md`, 3D com WebGL não faz parte de nenhum plano: é avaliado à parte. No portfólio, a Alecrim deve ser apresentada como Plus com esse adicional. O frasco em SVG continua como reserva (movimento reduzido, sem WebGL, perda de contexto).
