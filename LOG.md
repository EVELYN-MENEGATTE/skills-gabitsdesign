# LOG

## 2026-12-02 17:25 (America/Sao_Paulo) — Alecrim: publicado no portfólio da GabitsDesign com página "Por dentro"

**Pedido:** "Pagina por dentro e publica na main".
- Publicado no repositório GabitsDesign-Site (commit 9d28b5f, direto na `main`, autorizado): site em `portfolio/websites/alecrim/`, página `portfolio/websites/alecrim/por-dentro/` (11 tópicos do plano Plus, frasco 3D marcado como extra) e card no portfólio. Detalhes no `docs/LOG.md` daquele repositório.
- No ar: https://gabitsdesign.com.br/portfolio/websites/alecrim/ e https://gabitsdesign.com.br/portfolio/websites/alecrim/por-dentro/
- Nesta demo: `index.html` ganhou Open Graph e a proteção para recortes (links `#` e `scrollIntoView` rolam só a própria janela dentro de iframe).

**Arquivos alterados:** `web-design/estilos/demos/alecrim/index.html`, `LOG.md`.

## 2026-12-02 16:45 (America/Sao_Paulo) — Alecrim: kits voltam a ter foto; 3D só no sérum

**Pedido:** "Nos kits deixa foto mesmo e nao 3d, deixa 3d so nos ingredientes".
- Cards de rotina (Manhã, Noite, Pele reativa) voltaram às fotos (`img/rotina-manha.webp`, `rotina-noite.webp`, `rotina-reativa.webp`, série de frascos âmbar sobre linho, Polina Kovaleva/Pexels), com os textos alternativos originais.
- Testadas fotos novas do Unsplash para os kits; descartadas porque mostram rótulos de outras marcas.
- O 3D fica só na seção "O sérum por dentro", em que os ingredientes entram no frasco.
- Removidas do artifact e do repositório as 6 imagens `rotina-*-3d*.webp`; o script do estúdio 3D (`src3d/estudio-produtos.fonte.js`) fica guardado.
- `DESIGN.md`: descrição do card de rotina atualizada.
- Publicado: https://claude.ai/artifact/FHJRUTfUSdsktzfoS3SdHP.

**Arquivos alterados**
- Editados: `web-design/estilos/demos/alecrim/index.html`, `DESIGN.md`, `LOG.md`
- Removidos: `web-design/estilos/demos/alecrim/img/rotina-{manha,noite,reativa}-3d{,-800}.webp`
- Cópia de segurança (pasta de trabalho): `versoes/index-antes-fotos-kits.html`

## 2026-12-02 12:55 (America/Sao_Paulo) — Alecrim: animações do plano Plus e menos eyebrows

**Pedido:** "Animacao plus / Tira excesso de eyebrow".

**Eyebrows (rótulo acima do título)**
- Saíram de 7 seções: "Como trabalhamos / Colombo, PR", "Rotinas / De manhã…", "Ingredientes", "Avaliações", "Diário · um texto por mês…", "Entrega e pagamento", "Fazer pedido".
- Ficaram 3, onde dão informação: hero ("Cuidados para o rosto, feitos com plantas"), sérum (agora uma linha só: "Por dentro do sérum de calêndula · 30 ml") e quiz ("Não sabe qual escolher?").

**Animações do catálogo `ANIMACOES-PLUS.md` (Grão 27)** aplicadas no que a página tem:
- (2) Ingredientes, cartões de entrega e cartões de contato entram em sequência ao rolar; a gravura do ingrediente gira de leve ao entrar.
- (3) Fotos do diário e do pedido aparecem como cortina que sobe.
- (9) Botões afundam ao toque (`scale(.96)`); (10) ícone do WhatsApp gira no hover; (13) seta "→" anda no hover; (14) ramo do logo balança no hover.
- (11) Links de WhatsApp: check + "Abrindo o WhatsApp…" por 1,8 s, em sálvia-escuro (paleta do cliente).
- (15) Desktop: linha sálvia desliza sob o item do menu da seção visível.
- (16) Celular: topo sai ao descer e volta ao subir (continua sumindo a 85% do rodapé); (17) WhatsApp flutuante entra e sai com escala; (18) hover só com mouse.
- Já existiam: entrada do hero, manifesto que acende, frasco 3D (momento autoral), textos pelo horário (19/20).
- Fora: abas, mapa e tabela de horários (a página não tem).
- Só com `js` no `<html>`; sem JS e com movimento reduzido o conteúdo aparece direto (conferido).
- Verificação: sem rolagem lateral em 360/390/768/1024/1440 (em 768 o auditor aponta a foto em zoom dentro de moldura com `overflow:hidden`, não rola); sem erros; detector sem laços infinitos.
- `DESIGN.md`: seção Motion reescrita pelo catálogo Plus; regra de eyebrow atualizada.
- Publicado: https://claude.ai/artifact/FHJRUTfUSdsktzfoS3SdHP (versão 1796225876-9478).

**Arquivos alterados**
- Editados: `web-design/estilos/demos/alecrim/index.html`, `DESIGN.md`, `LOG.md`
- Cópia de segurança (pasta de trabalho): `versoes/index-antes-animacao-plus.html`

## 2026-12-02 12:45 (America/Sao_Paulo) — Alecrim: diagramação dos textos no celular e rodapé mais curto

**Pedido:** "Diagrama todos os textos na versão de celular. E o footer agora ficou muito longo."
- Revisão seção por seção em 390 e 360 px (capturas da página inteira).
- "Cada frasco feito à mão, aos poucos": no celular quebra em 3 linhas fechadas ("Cada [foto] frasco / feito à mão, / [foto] aos poucos."), cápsulas menores (60×34).
- Até 860 px: títulos com `text-wrap: balance`, parágrafos e itens com `pretty`; descrições dos números equilibradas; rótulo de seção com informação à direita alinhada à direita quando quebra; bloco "Prefere falar direto?" mais compacto.
- Rodapé no celular: 872 → 494 px (390) e 475 px (360). Saíram a linha de contatos e "Visitas no 1º sábado" (o bloco de contato fica logo acima), "Contato" saiu do menu do rodapé e "Entrega e dúvidas" virou "Entrega" (uma linha só); menos espaço no topo; gravura em 16:10. Até 400 px, a faixa "© 2026 Alecrim / Site feito por GabitsDesign" vira duas linhas centralizadas, sem quebrar no meio.
- Desktop sem mudança. Sem rolagem lateral e sem alvo de toque < 44 px em 360/390/768/1024/1440.
- Publicado: https://claude.ai/artifact/FHJRUTfUSdsktzfoS3SdHP.

**Arquivos alterados**
- Editados: `web-design/estilos/demos/alecrim/index.html`, `LOG.md`
- Cópia de segurança (pasta de trabalho): `versoes/index-antes-diagramacao.html`

## 2026-12-02 12:30 (America/Sao_Paulo) — Alecrim: rótulo 3D legível, botão sobre o sérum e Impeccable ajustes, etapas 5 a 9

**Pedido:** "Melhora a legibilidade do texto no rotulo e corrija o botao q aprece em cima do serum. Depois termine a impeccable ajustes". Como a pessoa pediu para terminar sem parar, nas etapas 4 e 5 foi seguida a opção recomendada: P1 e P2 da crítica, dados fictícios mantidos (já avisados nos créditos).

**Rótulo e botão (frasco 3D)**
- Rótulo redesenhado em 2048×1528: "Alecrim" 230 px, ingredientes 100 px peso 600 em tinta quase preta, texto só no miolo (parte de frente do frasco), sem tone mapping para não acinzentar. Rótulo maior (arco 2,0 rad, altura 1,5).
- O frasco gira até ficar de frente no fim, e nos últimos 14% da seção a câmera se aproxima do rótulo completo; o halo de fundo encolhe junto para não aparecer borda.
- Botão "Ver o sérum na rotina da manhã" caía em cima do frasco no celular: a área dos passos agora tem a altura do maior passo (medida em JS, também no resize e após as fontes).
- "Pular animação" ficava sobre a base do frasco no celular: o canvas termina 56 px antes do fim do palco.

**5. shape**
- Fotos de banco repetidas nos cards de rotina trocadas por fotos 3D dos próprios produtos (estúdio em Three.js renderizado em PNG e convertido em WebP 1200/800): frasco pump, conta-gotas e pote com rótulos Alecrim; fundo papel (Manhã), mata (Noite) e sálvia-névoa (Pele reativa).
- Cabeçalhos de seção variados: rótulo + informação à direita só em 3 seções; títulos em itálico só no hero, "Cada frasco…", sérum e pedido.
- Botões: "Ver os produtos" → "Ver as rotinas"; "Escolher esta" → "Escolher esta rotina"; menu "Envio e dúvidas" → "Entrega e dúvidas".
- Celular: WhatsApp flutuante some também em "Como trabalhamos", ingredientes, diário e dúvidas; título com cápsulas não quebra entre palavra e foto (`.nq`).
- Formulário: "Seu nome" e "Cidade" alinhados pela base.

**6. typeset** — 17 variáveis por papel em `:root` (`--t-meta` 13 px até `--t-display`), todos os `font-size` do CSS passam por elas; mínimo 13 px; `text-wrap: pretty` nos parágrafos.

**7. animate** — opções do quiz entram da direita ao trocar de pergunta; resumo do pedido acende em sálvia quando a rotina chega do quiz/card; botões com `scale(.98)` ao pressionar; card parado no hover (só a foto aproxima). Movimento reduzido deixa de zerar tudo: mantém cor, opacidade e borda (180 ms).

**8. delight** — o texto sob o formulário e a confirmação dizem quando a Marta responde, pelo horário de Colombo (seg a sex, 8h às 17h).

**9. overdrive** — a área escolhida é o frasco 3D (pedido da pessoa). Validado em 1440/768/390/360 px, com movimento reduzido (3D nem baixa) e com WebGL desligado (SVG de reserva).

**Verificação final**
- Sem rolagem lateral e sem alvo de toque < 44 px em 360/390/768/1024/1440.
- Quiz → "Escolher esta rotina" → formulário preenchido e resumo "Pele reativa · 2 produtos · R$ 172"; sem erros.
- Sem JS: quiz escondido, fotos dos cards presentes. Modo escuro: mantém a paleta clara.
- Detector: 48 → 20 achados. Os 14 de tamanho de fonte sumiram; restam 6 cores/2 raios pontuais, e os falsos positivos do briefing (creme, Fraunces), contraste em texto sobre fundo escuro/foto e padding em seções de fundo inteiro.
- `DESIGN.md` atualizado: cores e raios novos, tabela da escala tipográfica, regras de título, seções Motion e Delight, assinatura 3D.
- Publicado: https://claude.ai/artifact/FHJRUTfUSdsktzfoS3SdHP (versão 1796225213-e88b).

**Arquivos alterados**
- Criados: `web-design/estilos/demos/alecrim/img/rotina-{manha,noite,reativa}-3d{,-800}.webp`, `web-design/estilos/demos/alecrim/src3d/estudio-produtos.fonte.js`
- Editados: `web-design/estilos/demos/alecrim/index.html`, `DESIGN.md`, `js/frasco3d.js`, `src3d/frasco3d.fonte.js`, `LOG.md`
- Cópias de segurança (pasta de trabalho): `versoes/index-antes-shape.html`, `-typeset`, `-animate`, `-delight`

## 2026-12-02 12:10 (America/Sao_Paulo) — Alecrim: frasco do sérum em 3D (Three.js)

**Pedido:** "Quero substituir o serum feito em svg por outro, threejs vc consegue usar pra fazer ele?" → "Pode fazer".
- **Escopo:** 3D com WebGL fica fora de todos os planos (`ANIMACOES-PLANO-PRO.md`: "avaliado à parte"). Avisado antes; registrado no `PRODUCT.md` como adicional fora do plano Plus e nos créditos do rodapé.
- **O frasco** (Three.js 0.187, modelado em código):
  - vidro âmbar com transmissão, clearcoat e reflexo de estúdio (RoomEnvironment), conta-gotas com tampa canelada, bulbo de borracha e pipeta;
  - líquido cor de mel que sobe com a rolagem, balançando de leve enquanto sobe;
  - rótulo de papel curvo (textura em canvas, Fraunces + Hanken Grotesk) em que cada ingrediente aparece quando a gravura entra no frasco;
  - o frasco gira ~37° ao longo da seção, respira devagar e inclina seguindo o mouse (só com mouse);
  - luz de estúdio atrás (halo que termina exatamente na cor da seção) e sombra de contato.
- **As gravuras** continuam voando até a boca do frasco: a posição da boca na tela é calculada a cada quadro (`sec._boca`).
- **Desempenho:** um arquivo só (`js/frasco3d.js`, 545 KB, 140 KB com gzip), baixado só quando a seção está a 900 px da tela; renderiza só com a seção visível; densidade de pixels limitada a 1,5 no celular.
- **Reserva:** o SVG antigo continua no HTML e aparece com movimento reduzido, sem WebGL, se o contexto WebGL cair ou até o 3D ficar pronto (troca com fade).
- **Correções durante o teste:** o primeiro aviso do IntersectionObserver às vezes chegava como "fora da tela" e o 3D nunca começava; a visibilidade agora é medida direto (também na rolagem). O canvas cobria o fim do texto do passo no celular; os passos ficaram por cima (`z-index`).
- **Verificação:** capturas em 1440, 768 e 390 px em 3 pontos da rolagem; sem rolagem lateral em 360/390/768/1024/1440; com movimento reduzido o 3D nem é baixado; sem erros no console.
- Publicado: https://claude.ai/artifact/FHJRUTfUSdsktzfoS3SdHP (versão 1796224210-074d).

**Arquivos alterados**
- Criados: `web-design/estilos/demos/alecrim/js/frasco3d.js` (pacote), `web-design/estilos/demos/alecrim/src3d/frasco3d.fonte.js` (fonte legível)
- Editados: `web-design/estilos/demos/alecrim/index.html`, `web-design/estilos/demos/alecrim/PRODUCT.md`, `LOG.md`
- Cópia de segurança (pasta de trabalho): `versoes/index-antes-3d.html`

## 2026-12-02 11:55 (America/Sao_Paulo) — Alecrim: Impeccable ajustes, etapa 4 (critique)

**O que foi feito** (só avaliação, nada editado no site)
- Capturas em 1440 e 390 px de todas as seções, quiz respondido, formulário enviado vazio (mensagem "Falta preencher…" conferida).
- Detector `impeccable detect --json`: 48 achados. Reais: 14 tamanhos de fonte fora da escala, 10 cores e 5 raios fora do DESIGN.md, 6 títulos com a mesma fórmula em itálico. Falsos positivos: fundo creme e Fraunces (briefing), contraste do hero (texto sobre foto), padding em seções de fundo inteiro.
- Nota Nielsen: 26/36 (72%, Bom), H7 n/a. 0 P0, 2 P1 (fotos de frasco sem rótulo repetidas; prova social inventada), 4 P2, P3 menores.
- Rodada sem sub-agentes (marcada como DEGRADED no relatório).
- Parado para aprovação, como pede a skill.

**Arquivos alterados**
- Criado: `web-design/estilos/demos/alecrim/.impeccable/critique/2026-12-02T14-51-09Z__index-html.md`
- Editado: `LOG.md`

## 2026-12-02 11:50 (America/Sao_Paulo) — Alecrim: Impeccable ajustes, etapas 1 a 3 (init, document, adapt)

**Pedido:** "Impeccable ajustes" (roteiro de 9 etapas). Cópia de segurança antes: `versoes/index-antes-impeccable.html` e `versoes/index-antes-adapt.html` (na pasta de trabalho).

**1. init** — criado `PRODUCT.md`: propósito (vender sérum, sabonete e hidratante pelo WhatsApp), público, objetivos, tom, restrições do plano Plus. Marcado como [não confirmado]: preços, endereço, telefone, avaliações (4,8 / 126), fotos de banco, prazos de envio.

**2. document** — criado `DESIGN.md` (tokens no frontmatter: 11 cores, 5 papéis de tipografia Fraunces + Hanken Grotesk, raios, componentes; 8 seções incluindo o componente assinatura "O sérum por dentro") e o apoio `.impeccable/design.json` (schemaVersion 2).

**3. adapt** — auditoria em 360, 390, 768, 1024 e 1440 px (script `adapt.py`: rolagem lateral + áreas de toque < 44 px):
- Classe `sem-js` no `<html>`, trocada por `js` no carregamento. Sem JavaScript: quiz escondido, botão "Menu" escondido e "Fazer pedido" visível no topo.
- Áreas de toque de 44 px no celular: links do rodapé, botão (i) dos créditos, "Pular animação", "Site feito por GabitsDesign".
- Carrosséis do celular: cartões de rotina `min(86%,380px)` e avaliações `min(84%,360px)` (o próximo aparece na borda).
- Dúvidas frequentes em 1 coluna até 1100 px (no tablet as perguntas ficavam espremidas).
- Verificado: sem rolagem lateral em nenhum tamanho; movimento reduzido mostra o sérum como lista estática; sem JS e modo escuro conferidos em captura.
- Publicado: https://claude.ai/artifact/FHJRUTfUSdsktzfoS3SdHP (versão 1796222914-e3e1).

**Arquivos alterados**
- Criados: `web-design/estilos/demos/alecrim/PRODUCT.md`, `DESIGN.md`, `.impeccable/design.json`
- Editados: `web-design/estilos/demos/alecrim/index.html`, `LOG.md`

## 2026-12-02 13:00 (America/Sao_Paulo) — Alecrim: barra do topo some no rodapé

**Pedido:** "Oculte nav bar ao chegar em 85% do footer".
- A barra fixa do topo desliza para cima e some quando 85% do rodapé já entrou na tela; volta ao rolar para cima. Não some com o menu do celular aberto. Sem animação para quem usa "reduzir movimento".
- Verificação (390 e 1440 px): visível com 50% e 80% do rodapé, oculta com 86% e 100%, visível de novo no topo; sem erros.
- Publicado: https://claude.ai/artifact/FHJRUTfUSdsktzfoS3SdHP.

## 2026-12-02 12:55 (America/Sao_Paulo) — Alecrim: informações do rodapé mais baixas

**Pedido:** "Pode abaixar mais as infos".
- Mais espaço acima da marca (88–136 px) e a gravura sobe por baixo das informações (60–130 px no computador, 64 px no celular), ocupando o céu vazio do desenho. As informações ficam mais perto das araucárias sem encostar nelas, e o rodapé não fica mais comprido.
- Verificação: 390 e 1440 px; créditos e selo seguem visíveis na base da gravura.
- Publicado: https://claude.ai/artifact/FHJRUTfUSdsktzfoS3SdHP.

## 2026-12-02 12:50 (America/Sao_Paulo) — Alecrim: rodapé centralizado

**Pedido:** "Infos centralizado no footer em pilha sem alongar muito".
- As colunas viraram uma pilha centralizada e curta: marca, frase, botão "Falar no WhatsApp", uma linha de contato (telefone, e-mail, Instagram, horário), uma linha do sítio (endereço e visitas) e uma linha de links (Rotinas, Ingredientes, Diário, Envio e dúvidas, Contato). No computador os itens são separados por ponto; no celular só por espaço, para não sobrar ponto no começo da linha quando quebra.
- Créditos e selo continuam por cima da gravura.
- Verificação: 390 e 1440 px sem rolagem lateral e sem erros.
- Publicado: https://claude.ai/artifact/FHJRUTfUSdsktzfoS3SdHP.

## 2026-12-02 12:45 (America/Sao_Paulo) — Alecrim: rodapé reorganizado

**Pedido:** "No footer as infos que estão embaixo da foto podem ficar em cima dela sem atrapalhar e alinha melhor as outras infos, tira o rolar pra cima, e add botão de contato".
- A linha "© 2026 Alecrim (i)" e o selo "Site feito por GabitsDesign" agora ficam por cima da gravura, na base, sobre um degradê suave da cor do papel, para ler sem esconder o desenho. No celular cabem numa linha só.
- "Voltar ao topo" removido.
- Informações alinhadas numa grade: marca + frase + botão à esquerda, depois três colunas com o mesmo título pequeno e a mesma lista (O sítio, Loja, Contato). No celular: marca e botão em cima, O sítio e Loja lado a lado, Contato embaixo.
- Botão "Falar no WhatsApp" no rodapé.
- Correção: a gravura passava por cima do botão e das últimas linhas no desktop; agora as informações ficam acima dela.
- O balão de créditos (ícone i) continua funcionando sobre a gravura.
- Verificação: 390 e 1440 px sem rolagem lateral e sem erros.
- Publicado: https://claude.ai/artifact/FHJRUTfUSdsktzfoS3SdHP.

## 2026-12-02 12:30 (America/Sao_Paulo) — Alecrim: entrega simples, créditos no ícone, pular animação e contato

**Pedidos:** simplificar "Como chega até você"; tirar do rodapé os textos de créditos e pôr um ícone de informação discreto que explica tudo; opção de pular a animação do sérum; faltou informação de contato.
- **Como chega até você:** os 4 blocos com título e parágrafo viraram 4 cartões de uma linha com ícone: "Correios para todo o Brasil / Chega em 2 a 8 dias úteis. Pedidos até 14h saem hoje.", "Frete grátis acima de R$ 250", "Pix ou cartão / até 3x sem juros", "Ou busque no sítio / 1º sábado do mês, 9h às 13h".
- **Rodapé:** sumiram as linhas de créditos. Ao lado do "© 2026 Alecrim" fica um ícone (i) que abre um balão "Sobre este site": projeto fictício, o que foi inventado, autores das fotos e das gravuras. Fecha no ×, no Esc ou clicando fora; o foco volta para o ícone. O selo "Site feito por GabitsDesign" continua.
- **Pular animação:** botão "Pular animação ↓" no canto de baixo da cena do frasco (com "Role para encher o frasco ↓" do outro lado); leva direto para as rotinas. No celular o frasco subiu um pouco para os dois não encostarem nele.
- **Contato:** novo bloco "Prefere falar direto?" no fim da seção de pedido, com WhatsApp (41) 99876-5432, e-mail contato@alecrim.example, Instagram @alecrim.sitio e horário de atendimento (seg a sex 8h–17h, sáb 8h–12h). Coluna "Contato" no rodapé com os mesmos dados e link "Contato" no menu do topo e no menu do celular. (Contatos fictícios, como nos outros sites do portfólio.)
- Verificação: 360, 390 e 1440 px sem rolagem lateral e sem erros; balão de créditos e botão de pular testados.
- Publicado: https://claude.ai/artifact/FHJRUTfUSdsktzfoS3SdHP.

## 2026-12-02 12:15 (America/Sao_Paulo) — Alecrim: avaliações realistas e fotos mais rápidas

**Pedidos:** "Coloca mais avaliações realistas, troca a que tem" e "depois vê por que as fotos demoram a carregar".
**Avaliações:** o depoimento único (bloco escuro) virou a seção "O que dizem as clientes" em fundo bege: média 4,8 com estrelas e "126 avaliações, enviadas pelo WhatsApp", e 6 cartões com estrelas, texto em tom de mensagem real, nome com idade, cidade, rotina e há quanto tempo usa, e mês. Duas notas 4 com crítica concreta (frete para Recife, hidratante leve no inverno) e uma com ressalva (cheiro forte nos primeiros dias), para não parecer propaganda. No celular, carrossel de deslizar. Rodapé agora diz que marca, avaliações e dados são inventados.
**Por que as fotos demoravam (medido com rede limitada a 1,6 Mbps e 150 ms):**
1. No celular a foto do topo era trocada por CSS (`content:url`): o navegador baixava primeiro a foto do computador (101 KB) e só depois a do celular. → `<picture>` com fonte própria para o celular e pré-carregamento.
2. A foto do topo não tinha prioridade e competia com as cápsulas da seção seguinte. → `preload` + `fetchpriority="high"`; cápsulas com `loading="lazy"`.
3. Fotos maiores que o necessário. → topo em 1280/1600/2000 px por `srcset` (29/46/79 KB), topo do celular 600 px (38 KB), ingredientes 137→49 KB, diário 132→60 KB, gravura do rodapé 1600 px (77 KB) com a de 2560 só em telas grandes.
4. Efeito de desfoque que se desfazia ao rolar (e no topo) parecia foto carregando. → removido.
- Resultado (maior elemento visível): celular 2,6 s → 0,9 s; computador 2,6 s → 1,2 s.
**Arquivos:** `index.html` e `img/` (hero-1280, hero-1600, hero-cel-colheita-600, canteiro-1600 novos; hero, ingredientes, diario-flor recomprimidos).
**Publicado:** https://claude.ai/artifact/FHJRUTfUSdsktzfoS3SdHP.

## 2026-12-02 12:00 (America/Sao_Paulo) — Alecrim: cards de rotina novos e fim dos menus recolhíveis

**Pedido:** "Na parte de rotinas os cards podem melhorar e diminui a quantidade de menus recolhíveis, dá um jeito".
- Cards de rotina: fundo claro com borda e cantos arredondados; foto 4:3 com etiqueta de quando usar (ícone de sol "De manhã", lua "À noite", folha "Pele sensível"); cada produto vira um passo numerado com o verbo em cima (Lavar, Tratar, Hidratar, Limpar, Nutrir, Acalmar), nome, tamanho e preço; total grande ("Os três juntos R$ 242") e botão cheio "Escolher esta rotina" sempre alinhado embaixo. Indicação do quiz: borda verde e selo "Indicada para você" no canto da foto.
- No celular os cards viram um carrossel de deslizar (86% da largura, com encaixe), com "Deslize para ver as outras rotinas →" e contador "1 de 3"; o quiz leva o carrossel até a rotina indicada.
- Menus recolhíveis: eram 11 (6 ingredientes + 5 perguntas), agora são 0. Ingredientes viraram uma grade aberta de 6 itens com a gravura de cada planta (nova gravura da manteiga de karité), origem, uma frase e "Vai em:"; perguntas comuns ficam abertas em duas colunas.
- Verificação: 390 e 1440 px sem rolagem lateral e sem erros; quiz → carrossel até "Pele reativa" testado.
- Publicado: https://claude.ai/artifact/FHJRUTfUSdsktzfoS3SdHP.

## 2026-12-02 11:50 (America/Sao_Paulo) — Alecrim: momento de assinatura "O sérum por dentro"

**Pedido:** "Eu abro o site e não vejo nada demais, vejo só um site igual outros criados por IA, sem personalidade".
**Ideia:** transformar a promessa da marca ("no máximo cinco ingredientes, nenhum que você não saiba pronunciar") numa cena que só a Alecrim teria, como a vela do Brasa Lenta.
**O que foi feito:**
- Nova seção logo depois de "Como trabalhamos", em fundo verde-mata: o frasco âmbar do Sérum de calêndula (SVG desenhado à mão, com conta-gotas, rótulo da casa e reflexo) fica fixo na tela enquanto a pessoa rola. As cinco plantas em gravura (girassol, calêndula, camomila, alecrim e aloe, geradas em código no mesmo traço do rodapé) cercam o frasco; a da vez fica clara e entra pela boca do frasco, o líquido dourado sobe um quinto com uma ondinha, o nome aparece escrito no rótulo e o texto ao lado conta de onde ela vem. No fim: "Só isso dentro do frasco." e botão para o sérum na rotina da manhã.
- Só transform/opacity e um atributo do SVG por quadro, rAF apenas com a seção na tela (≈60 fps em 390 e 1440 px no teste). Com "reduzir movimento" ou sem JavaScript, vira uma lista normal dos cinco ingredientes com o frasco ao lado.
- O WhatsApp flutuante some durante a cena. Acordeão de ingredientes ajustado para dizer que alecrim, camomila, girassol e aloe também vão no sérum.
- Scripts guardados: `demos/alecrim/gerar-gravuras-plantas.py` e `montar-secao-frasco.py`.
**Publicado:** https://claude.ai/artifact/FHJRUTfUSdsktzfoS3SdHP.

## 2026-12-02 11:35 (America/Sao_Paulo) — Alecrim: texto mais simples e menos comercial

**Pedido:** "Deixe o texto mais acessível pra leitores burros e menos comercial".
**Critério:** frases curtas, uma ideia por frase, palavras do dia a dia (sem "formular", "rotina de dez passos", "reativa" sem explicação), nada de urgência ou escassez para vender.
**Mudanças principais:**
- Topo: "Cuidados para o rosto, feitos com plantas" + "Fazemos produtos simples para lavar, tratar e hidratar o rosto. Cada um tem no máximo cinco ingredientes. As plantas vêm do nosso sítio, em Colombo (PR)." Botões "Ver os produtos" e "Me ajude a escolher".
- Saíram do topo os gatilhos de venda: "Pedidos até 14h saem hoje", "Frete grátis acima de R$ 250" e "174 de 300 frascos ainda no sítio". Ficaram "Entregamos em todo o Brasil" e "Você também pode buscar no sítio"; o cartão do lote só explica que cada frasco tem o número do lote. O prazo de envio continua, como informação, em "Entrega e pagamento".
- Rotinas: "Três rotinas simples. Cada uma tem dois ou três produtos."; "3 produtos / 2 produtos" no lugar de "passos"; "os três juntos / os dois juntos" no lugar de "a rotina"; botão "Escolher esta"; frase de uso começando por quando usar ("Para usar de manhã…").
- Quiz, ingredientes, entrega, perguntas comuns e pedido reescritos com frases curtas ("Vai no sérum da manhã", "Você não paga nada aqui").
- Títulos: "O que vai nos produtos", "Notícias do sítio", "Como chega até você", "Faça o pedido pelo WhatsApp", "Perguntas comuns".
- Correção: o script quebrava quando o prazo de envio saiu do topo; agora só preenche onde o texto existe.
**Verificação:** 390 e 1440 px sem rolagem lateral e sem erros; quiz, "Escolher esta", resumo do pedido e menu testados.
**Publicado:** https://claude.ai/artifact/FHJRUTfUSdsktzfoS3SdHP.

## 2026-12-02 11:25 (America/Sao_Paulo) — Alecrim: revisão de copy (teste dos 5 segundos)

**Pedido:** "Faz uma revisão da copy como profissional e se pergunta se o cliente entende sobre o que é a empresa em 5 segundos".
**Diagnóstico:** em 5 s não dava para saber que é uma marca de cosméticos que vende online. "Pele, calmamente cuidada" serve para clínica de estética; o texto falava de ingredientes e frascos, mas não de produto, público nem de como comprar; no celular a foto (mãos colhendo alecrim) não mostra produto; "Montar minha rotina" não diz o que acontece.
**Mudanças:**
- Linha acima do título: "Cosméticos naturais para pele sensível" (categoria + público).
- Texto do topo: "Limpeza, sérum e hidratante com até cinco ingredientes, feitos com plantas do nosso sítio em Colombo, PR. Peça pelo WhatsApp e receba em todo o Brasil." (o quê, origem, como comprar, onde entrega).
- Botões do topo: "Ver rotinas e preços" + "Qual rotina é a minha?"; botão do cabeçalho e do menu: "Fazer pedido".
- Rotinas: título "Três rotinas prontas. Escolha uma e pronto."; uma frase de para quem é cada rotina; tamanho de cada produto (ml/g); botão "Pedir esta rotina".
- "Antes de pedir": "Do sítio até a sua casa" (antes "sua pia").
- Pedido: título "Peça pelo WhatsApp. A Marta confirma." e texto que explica o passo a passo (mensagem escrita, Marta confirma a rotina, manda frete e link de pagamento); botão "Enviar pedido pelo WhatsApp".
- Mantidos: título "Pele, calmamente cuidada." (briefing), promessa dos cinco ingredientes, depoimento, diário.
**Verificação:** 360, 390 e 1440 px, topo cabe na primeira tela do celular.
**Publicado:** https://claude.ai/artifact/FHJRUTfUSdsktzfoS3SdHP.

## 2026-12-02 11:15 (America/Sao_Paulo) — Alecrim: hero do celular e rodapé de volta ao primeiro jeito

**Pedidos:** "Ainda não arrumou a hero mobile, tira print e vê" e "Eu gostei do primeiro footer, por que tirou".
- Hero no celular (até 860 px): a palavra "cuidada." ficava metade sobre o papel e metade sobre a foto, e os botões só apareciam depois de rolar. Agora a foto das mãos colhendo alecrim (Ahmet Koç, `img/hero-cel-colheita.webp`, 900×1500) ocupa a primeira tela inteira, com degradê escuro embaixo e título, texto, botões e prazo de envio em creme por cima, como na Soma e na Cecília Naves. Desktop sem mudança.
- Rodapé: a faixa escura "Site feito por GabitsDesign" que tinha entrado depois da gravura saiu; o selo foi para a linha clara sobre a gravura, e o rodapé volta a terminar no canteiro, como na primeira versão. No celular a gravura ficou maior (quadrada, centrada na casa e nas araucárias) e sobe por trás do fim do texto, no céu vazio. O WhatsApp flutuante também some no rodapé.
- Testado em 360, 390, 430 e 1440 px sem rolagem lateral e sem erros.
- Publicado: https://claude.ai/artifact/FHJRUTfUSdsktzfoS3SdHP.

## 2026-12-02 11:05 (America/Sao_Paulo) — Alecrim no nível dos Plus/Pro do portfólio

**Pedido:** "Veja todos os sites plano plus e pro que tenho e veja o nível do que entrego. Isso tá muito abaixo".
**Comparação** (Playwright, 1440 e 390 px): Brasa Lenta, Alva Neri, Grão 27, Soma, Cecília Naves, Marina Azevedo, Objeto em Cena (Plus); Átrio, Ateliê Vértice, Nória, ORVEN (Pro). Padrão comum que faltava na Alecrim: logo/símbolo, menu de tela cheia e WhatsApp flutuante no celular, hero de tela cheia com informação viva e cartão flutuante, componente interativo de verdade (quiz da Soma, abas da Alva, cardápio do Grão), bloco de informação prática (horários, endereço, pagamento, dúvidas) e o selo "Site feito por GabitsDesign".
**O que entrou (escopo Plus, 9 seções):**
- Logo: ramo de alecrim em SVG + "Alecrim / cosmética botânica"; favicon próprio (`img/favicon.svg`).
- Cabeçalho fixo; no celular, botão "Menu" com tela cheia verde-mata (Esc, foco preso, volta o foco).
- Hero desktop em tela cheia com a foto, título sobre a parede clara, linha de informação (prazo de envio calculado no horário de Brasília, frete grátis acima de R$ 250, retirada no sítio) e cartão flutuante "Lote 14 · 174 de 300 frascos". Celular: título em cima e foto de ponta a ponta encostando na última linha.
- Quiz "Não sabe qual escolher?" (3 perguntas) que indica a rotina, destaca o card com "Indicada para você" e preenche o formulário.
- Nova seção "Antes de pedir": envio, frete, pagamento, retirada e 5 dúvidas frequentes em acordeão.
- Formulário com resumo vivo da rotina (passos, preço, frete), campos marcados quando faltam, mensagem do WhatsApp montada.
- WhatsApp flutuante no celular (some no topo e no formulário); faixa "Site feito por GabitsDesign" com link para o WhatsApp da GabitsDesign.
- Saiu a faixa rolante. Correção de bug: imagens com `width/height` ignoravam o `aspect-ratio` (agora `height:auto`).
**Verificação:** 390 e 1440 px sem rolagem lateral e sem erros; testados menu (abre, Esc, link fecha), quiz → rotina → formulário, validação, link do WhatsApp e botão flutuante.
**Publicado:** https://claude.ai/artifact/FHJRUTfUSdsktzfoS3SdHP (versão 1796220198-52ff). O canvas do Claude Design ficou na versão anterior.
**Arquivos:** `web-design/estilos/demos/alecrim/index.html`, `img/favicon.svg`, `LOG.md`.

## 2026-12-02 11:05 (America/Sao_Paulo) — Alecrim: hero do celular refeito

**Pedido:** "Hero mobile pessima".
- Antes: primeira tela do celular só com texto (rótulo em caixa alta, título, parágrafo e dois botões); a foto ficava abaixo da dobra.
- Agora (até 860 px): título maior logo no topo, foto de ponta a ponta logo abaixo, com a última linha do título ("cuidada.") encostando na parede clara da foto; parágrafo e botões depois da foto. O rótulo em caixa alta sai no celular.
- Foto do celular recortada de novo (`img/hero-cel.webp`, 900×1250) com mais parede em cima e os frascos inteiros embaixo.
- Desktop sem mudança. Testado em 360, 390 e 430 px sem rolagem lateral.
- Publicado: página (versão 1796218600-6e42) e canvas (versão 1796218601-fa49, nova foto enviada como asset).

## 2026-12-02 11:00 (America/Sao_Paulo) — Alecrim: volta à versão editorial e correção do celular

**Pedido:** "Ficou pior kkkk volta pro antigo e corrija todo mobile".
- A versão "rótulo honesto" foi descartada (guardada em `demos/alecrim/versao-rotulo-descartada.html`); voltou a versão editorial anterior, com a gravura do rodapé no fundo creme original.
- Correções no celular (página e canvas do Claude Design):
  - fotos sem desfoque animado no celular (pesava na rolagem);
  - números (5 / 300 / 6 meses) em linhas compactas, número ao lado do texto, sem quebrar "6 meses";
  - fotos das rotinas em 3:2 com o produto enquadrado (antes 4:5 ocupando a tela);
  - foto dos ingredientes mais baixa (16:10);
  - acordeão: origem embaixo do nome e o +/− separado à direita (antes o sinal quebrava junto da origem);
  - diário: primeiro artigo grande, os outros dois em linha com miniatura;
  - formulário: nome e cidade em uma coluna (o texto de exemplo era cortado);
  - botões do topo com largura total; título com cápsulas e parágrafo alinhados à esquerda; links do rodapé com área de toque maior;
  - foto do topo em 4:5 com os frascos enquadrados.
- Verificação: Playwright em 320, 360, 390, 414, 600, 768, 1024 e 1440 px sem rolagem lateral e sem erros.
- Publicado: página https://claude.ai/artifact/FHJRUTfUSdsktzfoS3SdHP (versão 1796218432-9d3a) e canvas https://claude.ai/artifact/2RDAwfghNd8Y6HFxwBnGiQ (versão 1796218434-ff7a).
- Arquivos: `demos/alecrim/index.html`, `Main.dc.html`, `versao-rotulo-descartada.html`, `LOG.md`.

## 2026-12-02 10:50 (America/Sao_Paulo) — Alecrim sem cara de IA (anti-slop-site + impeccable)

**Pedido:** "Usa as skills q uso sempre e tira cara de slop disso".
**Diagnóstico** (`references/vicios.md` + `impeccable detect`): Fraunces com palavra em itálico colorida em todo título, fundo creme, rótulo em caixa alta acima do hero, numeração (01)…(05), faixa rolante, linha de números (5 / 300 / 6 meses), três cards iguais nas rotinas e no diário, avatar com inicial no depoimento, desfoque animado em todas as fotos, mesmo espaçamento em toda seção, botões em pílula, texto cinza sem contraste no bloco bege.
**Conceito novo:** "rótulo de farmácia de manipulação, não revista de beleza". Referência fora da web: o rótulo do próprio frasco.
**O que mudou**
- Fontes: Familjen Grotesk nos títulos, Source Serif 4 no texto, Courier Prime só dentro do rótulo. Sem itálico decorativo.
- Cores do linho e do vidro das fotos: papel #ecebe5, tinta #1e1f1b, verde-alecrim #3d5238 só no que se clica, âmbar #7a4216 só no rótulo. Gravura do rodapé reexportada no fundo novo.
- Cantos retos e bordas de 1,5 px; nada de pílula (só as cápsulas de foto no título).
- Hero: título enorme à esquerda, texto e botões à direita, foto sangrando de borda a borda com etiqueta datilografada do lote.
- Momento da página: o rótulo do bálsamo com a porcentagem de cada ingrediente (46/30/14/8/2), lote 127/300 e validade; as barras enchem uma vez quando aparece (única animação; desliga com "reduzir movimento").
- Rotinas viraram lista de preços em linhas (foto | passos numerados | total e botão); diário com um artigo grande e dois em lista; depoimento sem avatar.
- Removidos: faixa rolante, linha de números, eyebrows, numeração, desfoques, entrada palavra a palavra.
**Verificação:** Playwright em 360, 390, 768, 1024 e 1440 px sem rolagem lateral e sem erros de script.
**Publicação:** https://claude.ai/artifact/FHJRUTfUSdsktzfoS3SdHP (versão 1796218244-1c7d). O canvas do Claude Design ainda tem a versão anterior.
**Arquivos:** `web-design/estilos/demos/alecrim/index.html`, `LOG.md`.

## 2026-12-02 10:30 (America/Sao_Paulo) — Alecrim publicada como página (artefato)

**Pedido:** "Manda em artefato".
- Versão HTML estática (sem o editor do Design), com JS puro para acordeão, "Quero esta" e formulário do WhatsApp: https://claude.ai/artifact/FHJRUTfUSdsktzfoS3SdHP (fotos como arquivos próprios em `img/`).
- Testado com Playwright em 390 e 1440 px: sem rolagem lateral, sem erros, acordeão, aviso do formulário e "Quero esta" funcionando.
- Corrigido no celular (página e canvas): o texto do rodapé ficava por cima da gravura; agora as informações vão em 2 colunas e a gravura do canteiro vem logo abaixo, maior, sem sobreposição. Telefone não quebra mais no meio.
- Arquivos: `web-design/estilos/demos/alecrim/index.html` (novo), `Main.dc.html` (atualizado), `LOG.md`.

## 2026-12-02 10:40 (America/Sao_Paulo) — Demo 2: Alecrim (estilo-editorial-claro)

**Pedido:** "Gera proximo site com a proxima skill" → tema 2 do TEMAS.md, Alecrim (cosmética botânica, Colombo/PR).

**O que foi feito**
- Canvas no Claude Design: https://claude.ai/artifact/2RDAwfghNd8Y6HFxwBnGiQ (slug 0b7a7d73-a643-4cb9-93e7-f7f97d3faaa5), página fluida 1440 × ~7500.
- 9 blocos, já no escopo do plano Plus: nav, hero ("Pele, calmamente cuidada."), (01) Por que Alecrim com fotos em cápsula no título e parágrafo que acende com a rolagem, (02) três rotinas com preço total, (03) seis ingredientes em acordeão com origem, faixa rolante, depoimento único no bloco escuro, (04) diário, (05) formulário que monta a mensagem do WhatsApp, rodapé longo com toile sálvia.
- Fotos reais com licença livre (ver `estilos/demos/alecrim/FOTOS.md`): série única de Polina Kovaleva (Pexels) para todos os produtos, para manter uma só direção de arte; alecrim e mãos do Unsplash.
- Ilustração do rodapé gerada em código (`gerar-canteiro-toile.py`): canteiro de alecrim, araucárias, casa do sítio e cerca, uma cor sobre papel, exportada em WebP 2560 px (222 KB).
- Contraste: texto de apoio em #6b6359 (5,2:1 no papel) em vez de #7a7268 (4,17:1), que ficou só no título em dois tons.
- Movimento: título palavra a palavra, desfoque → nitidez na hero e nas fotos (scroll-driven, com queda segura), parágrafo que acende, faixa rolante; tudo desligado com "reduzir movimento". Sem `vh`.

**Arquivos:** `web-design/estilos/demos/alecrim/` (Main.dc.html, gerar-canteiro-toile.py, FOTOS.md), `LOG.md`.

## 2026-11-19 10:30 (America/Sao_Paulo) — criação do repo e da pasta web-design

**O que foi feito**
- Criado o repositório `skills-gabitsdesign` com a pasta `web-design/`.
- Baixadas as 10 skills da lista "10 skills that kill AI slop" a partir dos repositórios oficiais (clone raso do branch padrão) e copiadas sem alterações:
  - `anti-ui-slop` ← uizze/uizze @ fc401e9 (uizze.com redireciona em loop; a skill oficial fica no GitHub da UIZZE)
  - `impeccable` ← pbakaus/impeccable @ b49177d (versão `.claude/skills/impeccable`, v4.10.0)
  - `taste-skill` ← Leonxlnx/taste-skill @ f6b7657 (tasteskill 2.5.1, nome interno `design-taste-frontend`)
  - `emil-design-eng` ← emilkowalski/skills @ 64eb3de (só a skill principal; o repo tem outras 19 de animação)
  - `web-design-guidelines` ← vercel-labs/agent-skills @ 1a2c79d
  - `frontend-design` ← anthropics/skills @ e4bb5d9
  - `hallmark` ← Nutlope/hallmark @ 04977e1 (v2.0.0)
  - `make-interfaces-feel-better` ← jakubkrehel/make-interfaces-feel-better @ 6d9f2f1
  - `ui-ux-pro-max` ← nextlevelbuilder/ui-ux-pro-max-skill @ 2de1134
  - `stageshow` ← benjitaylor/skills @ 299140f (v1.1.1)
- Onde a pasta da skill não trazia licença, copiada a licença do repo original como `LICENSE.upstream`.
- Criada `web-design/_loaders/` com 7 SKILL.md carregadores (anti-ui-slop, design-taste-frontend, emil-design-eng, hallmark, make-interfaces-feel-better, ui-ux-pro-max, stageshow). Cada um baixa a skill completa do GitHub para `/tmp/skills/<nome>` e segue o original. Testados: os 7 baixaram com sucesso.
- Instalação no Claude (claude.ai): propostas as 7 skills que ainda não existiam na conta. Já instaladas antes e não duplicadas: impeccable, frontend-design, web-design-guidelines.

**Arquivos criados**
- `README.md`, `LOG.md`
- `web-design/README.md` (tabela com fonte, commit e licença)
- `web-design/<10 pastas de skill>/**` (2.365 arquivos no total, ~57 MB; maior pasta: taste-skill, 40 MB)
- `web-design/_loaders/<7 pastas>/SKILL.md`

## 2026-11-19 10:22 (America/Sao_Paulo) — adicionada a skill tapa-de-ux

**O que foi feito**
- Adicionada `web-design/tapa-de-ux/` ← othiagopinheiro/tapa-de-ux @ 555bd87, versão em português (`plugins/tapa-de-ux/skills/tapa-de-ux`). 70 verificações de UX em 10 assuntos, cada uma com fonte. Licença CC-BY-4.0 (atribuição a Thiago Pinheiro).
- Não incluída a versão em inglês (`tapa-de-ux-en`): o próprio autor recomenda instalar uma língua só, para a revisão não aparecer duplicada.
- Instalação no Claude: enviado o ZIP oficial do autor (`dist/tapa-de-ux.zip`) para upload direto em Customize → Skills, com todas as regras embutidas (sem precisar baixar do GitHub na hora do uso).

**Arquivos alterados**
- Criados: `web-design/tapa-de-ux/SKILL.md`, `web-design/tapa-de-ux/LICENSE.txt`, `web-design/tapa-de-ux/regras/*.md` (10 arquivos)
- Editados: `web-design/README.md` (nova linha na tabela, contagem 10 → 11), `README.md` (contagem), `LOG.md`

## 2026-11-19 10:24 (America/Sao_Paulo) — publicação no GitHub

**O que foi feito**
- Enviado o repositório local para `github.com/EVELYN-MENEGATTE/skills-gabitsdesign` (branch `main`, privado), com os commits 116478b e 196a597.
- A partir de agora, os loaders do Claude usam este repo como espelho quando o GitHub original falhar.

**Arquivos alterados**
- Editado: `LOG.md` (esta entrada)

## 2026-11-19 10:31 (America/Sao_Paulo) — guia de uso das skills

**O que foi feito**
- Criado `web-design/GUIA.md`: para que serve cada uma das 11 skills e quando usar, organizado no fluxo direção → criar → polir → revisar, com tabela-resumo por tipo de trabalho (landing de cliente, site de marca, app/dashboard, componente animado, mockup) e como chamar cada skill.
- Definidas as principais por etapa: UI UX Pro Max (direção), Hallmark (sites e landings), Impeccable (apps e dashboards), Make Interfaces Feel Better (polimento), Tapa de UX (revisão). Frontend Design fica como reserva.
- Adicionado link para o guia nos READMEs.

**Arquivos alterados**
- Criado: `web-design/GUIA.md`
- Editados: `web-design/README.md` (link para o guia), `README.md` (link para o guia), `LOG.md`

## 2026-11-30 19:30 (America/Sao_Paulo) — skills de estilo visual (pasta estilos/)

**O que foi feito**
- Estudadas ~45 landings de referência enviadas pela Evelyn: prints de posts da Pentaclay no X e 2 gravações de tela analisadas com ffprobe/ffmpeg (grades de 9 e 6 sites rolando; extraídos frames, velocidade de scroll e animações).
- As referências foram agrupadas em 7 estilos + 1 grupo de anti-referência, e criada uma skill para cada um em `web-design/estilos/`:
  - `estilo-noturno-cinematografico` (EMBER, Marlo's, Nocturne, Harlow & Vane, Tepida, Zero)
  - `estilo-editorial-claro` (maison olive, Aurelle, Rooted in community, Meet Thalia, Build something worth paying for, Fernwell, Harvey, High-growth machine)
  - `estilo-suico-tipografico` (Ansel Architects, Justine Mahoney, Zynqehouse)
  - `estilo-profissional-caloroso` (Noovotic, Ventrix, CPA firm, tally&pine, Adrian Kovač, Healthcare centered on you)
  - `estilo-servico-local-bold` (Plumbing done right, POWER DONE RIGHT, Sawlpv)
  - `estilo-produto-em-fragmentos` (Roava, Reelux, Chekkit, Bring your projects)
  - `estilo-saas-escuro` (Zero, Nexora escuro, Vizually, Avora)
  - `evitar-template-generico` — auditoria com 23 sinais pesados + teste da troca (anti-referências: Zenith, Solarify, Oravo, Archevo, Vantaé, Formhaus, Barbershop, Nexora, Aerova)
- Cada SKILL.md traz: quando usar/não usar, referências, paleta em CSS, fontes gratuitas, imagem, layout, seções típicas, tabela de movimento com valores, voz do texto, armadilhas, checklist e com quais skills combinar.
- Não foram incluídas imagens das referências no repo (sites de terceiros; as skills descrevem padrões).

**Arquivos alterados**
- Criados: `web-design/estilos/README.md`, `web-design/estilos/<8 pastas>/SKILL.md`
- Editados: `web-design/GUIA.md` (linhas "Estilos" na etapa Direção e "Evitar template genérico" na etapa Revisar), `web-design/README.md` (menção à pasta estilos), `README.md` (link para estilos), `LOG.md`

## 2026-11-30 19:35 (America/Sao_Paulo) — guia dos estilos por segmento

**O que foi feito**
- Criado `web-design/estilos/GUIA.md`, com:
  - decisão em 3 perguntas (urgência? app/software? o que o cliente vende?);
  - um capítulo por estilo: o que é, sensação, referências, tabela "ideal para / funciona com adaptação / evite" e sinal de que é o estilo certo;
  - índice rápido segmento → estilo principal e alternativa (36 segmentos, incluindo Átrio, Aura, GabitsDesign e Vitrine FanPop);
  - regras gerais (um estilo por site, conteúdo dá a personalidade, sempre terminar com evitar-template-generico).
- Link para o guia adicionado no README da pasta.

**Arquivos alterados**
- Criado: `web-design/estilos/GUIA.md`
- Editados: `web-design/estilos/README.md`, `LOG.md`

## 2026-11-30 19:45 (America/Sao_Paulo) — skill long-footer

**O que foi feito**
- Estudados 8 rodapés de referência: Meridian (gravura sépia de trem), Offline (Macintosh no morro, 3D), QED (montanhas em nanquim com grade tracejada), Linger (poltrona de margaridas à noite), Vellmont Partners (torre P&B nas nuvens), Phosphor (pixel art de CRT), Kenzan (kanji + samurai em sumi-e, links em grade de células), Hashi (ponte em toile violeta).
- Criada a skill `long-footer` em `web-design/componentes/`: anatomia, 3 layouts (horizonte, objeto-herói, metade/metade), regras de texto (frase-metáfora, colunas no tema), catálogo de 8 estilos de ilustração com paleta e prompt de geração, ideias para Átrio, Aura e GabitsDesign, HTML/CSS base com máscara e `mix-blend-mode`, extras por estilo, movimento, acessibilidade, performance e checklist.
- Nova pasta `web-design/componentes/` com README.

**Arquivos alterados**
- Criados: `web-design/componentes/README.md`, `web-design/componentes/long-footer/SKILL.md`
- Editados: `web-design/README.md`, `README.md`, `LOG.md`

## 2026-11-30 19:55 (America/Sao_Paulo) — estilo-hud-tecnico e refinar-secao

**O que foi feito**
- Criada `web-design/estilos/estilo-hud-tecnico`, a partir de 7 referências (aeroespacial "Engineering Air Superiority", chip "engineered intelligence", Vector, Atomic Sleep/Aura6, Iris, usinagem CNC "Built to print with zero deviation", Quorum). Traz duas bases de cor (escura e clara de laboratório) + acento elétrico, 3 caminhos tipográficos, o "kit HUD" (callouts, cantos de enquadramento, miras, faixas de status, painel de dados, cursores nomeados), seções, movimento, voz, armadilhas e checklist.
- Criada `web-design/processos/refinar-secao`, generalizada a partir de um vídeo de redesign de carrossel em 9 etapas. As etapas: limpar, texto, tipografia, imagem, cor, controles, layout, micro-interação e efeito de assinatura (opcional). Inclui regras de trabalho (uma camada por vez, um commit por etapa), tabela de efeitos de assinatura por tipo de seção, receita de carrossel cilíndrico 3D (CSS+JS), adaptação para hero, serviços, preços, depoimentos, FAQ, rodapé e formulário, e o formato do relatório.
- Atualizados: o guia de estilos (pergunta de decisão, capítulo 8 HUD técnico, linhas no índice de segmentos, menção ao refinar-secao) e as contagens nos READMEs.
- Análise do vídeo feita com ffprobe/ffmpeg (360x270, 22,6 s, sem cortes; chips de etapa acendendo a cada ~1 s).

**Arquivos alterados**
- Criados: `web-design/estilos/estilo-hud-tecnico/SKILL.md`, `web-design/processos/README.md`, `web-design/processos/refinar-secao/SKILL.md`
- Editados: `web-design/estilos/README.md`, `web-design/estilos/GUIA.md`, `web-design/README.md`, `README.md`, `LOG.md`

## 2026-11-30 20:05 (America/Sao_Paulo) — temas fictícios para testar as skills

**O que foi feito**
- Criado `web-design/estilos/TEMAS.md`, com uma marca fictícia para cada skill de site:
  - Brasa Lenta (bar, noturno cinematográfico)
  - Alecrim (cosmética botânica, editorial claro)
  - Vão Arquitetura (suíço tipográfico)
  - Prumo (gestão financeira de clínicas, profissional caloroso)
  - Volt Já (eletricistas 24h, serviço local bold)
  - Feirinha (app de feira orgânica, produto em fragmentos)
  - Lastro (conciliação com IA, SaaS escuro)
  - Torno Zero (usinagem CNC, HUD técnico)
  - Ponte (gateway de Pix, long-footer)
- Cada tema traz: conceito, público, promessa, paleta em hex, fontes, hero (título, subtítulo, CTAs), seções com textos, efeito de assinatura e rodapé.
- Incluídos dois exercícios: Agulha Fina (seção de serviços genérica de um estúdio de tatuagem, com o resultado esperado em cada uma das 9 etapas do `refinar-secao`) e Sorriso Perfeito (página odontológica com 12+ sinais de template para auditar com o `evitar-template-generico`).
- Link no README da pasta estilos.

**Arquivos alterados**
- Criado: `web-design/estilos/TEMAS.md`
- Editados: `web-design/estilos/README.md`, `LOG.md`

## 2026-11-30 19:41 (America/Sao_Paulo) — primeiro site de teste: Brasa Lenta

**O que foi feito**
- Gerada a landing da marca fictícia Brasa Lenta (tema 1 de `web-design/estilos/TEMAS.md`), seguindo a skill `estilo-noturno-cinematografico`. Publicada como canvas de Design no Claude: https://claude.ai/artifact/F9PJhQnM5gvUh7fZncFUNr (privado).
- Seções:
  - hero com brilho de vela animado e grão;
  - manifesto em dois tons;
  - palavra que se abre com o scroll ("Brasa ← → Lenta" revelando o balcão, com CSS scroll-driven animation);
  - assinaturas (3 drinks);
  - casarão em vinho com polaroids rotacionadas;
  - marquee;
  - agenda centralizada em serifada com destaque no hover;
  - reserva com endereço e horário;
  - rodapé com "Brasa" gigante e foco de luz.
- Fontes: Instrument Serif + IBM Plex Sans. Paleta da skill (#120d0b, #1c1410, #3d1216, #efe6da, #c2643a).
- Fotos e vídeo ficaram como placeholders atmosféricos rotulados ([ FOTO: … ]), sem imagens de terceiros.
- Todos os movimentos são desligados com `prefers-reduced-motion`.

**Arquivos** (no artifact, não no repo)
- `project/canvas.json`, `project/Main.dc.html`
- Editado no repo: `LOG.md`

## 2026-11-30 19:45 (America/Sao_Paulo) — imagens na Brasa Lenta

**O que foi feito**
- Como o ambiente não acessa bancos de imagem, as 9 imagens foram geradas em código (Python + numpy + PIL), todas com a mesma luz de vela, bokeh, grão e vinheta, como pede a direção de arte única da skill:
  - hero: salão com garrafas contra a luz e vela em primeiro plano;
  - balcão de madeira com prateleira e reflexos;
  - 3 drinks: Negroni, Fitzgerald e Old Fashioned;
  - 4 polaroids: escada de 1912, vitrola, mesa 7 na janela e bonde passando.
- Na primeira versão os drinks pareciam ícone. Foram ajustados: copos maiores, líquido em degradê, gelo translúcido, menos bokeh. As polaroids ganharam desfoque para parecer foto.
- Imagens enviadas como assets WebP (50–185 KB cada) e colocadas no lugar dos espaços marcados. O hero ganhou uma camada de escurecimento para manter o contraste do texto. O rótulo de vídeo foi removido.
- Todas as imagens com texto alternativo; a do hero é decorativa (`alt=""`).
- O gerador ficou salvo no repo para reaproveitar ou ajustar: `web-design/estilos/demos/brasa-lenta/gerar-imagens.py` (uso: `python3 gerar-imagens.py <pasta-de-saída>`).

**Arquivos alterados**
- No artifact: `project/Main.dc.html` + 9 assets
- No repo: criado `web-design/estilos/demos/brasa-lenta/gerar-imagens.py`; editado `LOG.md`

## 2026-11-30 19:47 (America/Sao_Paulo) — refinar-secao aplicado na Brasa Lenta (Assinaturas da casa)

**O que foi feito**
- Primeiro uso real da skill `refinar-secao`, na seção de drinks da Brasa Lenta. Trabalho da seção: fazer a pessoa querer provar e reservar.
- Um commit por etapa, cada um com o snapshot da seção em `web-design/estilos/demos/brasa-lenta/refinar-assinaturas/etapa-N.html`. O script `etapas.py` refaz todas as etapas a partir do original.
  1. **Limpar:** saiu o subtítulo que repetia o manifesto ("a carta troca a cada estação") e as frases de efeito nas descrições. Também saiu "O drink que dá nome à casa", que era falso: a casa se chama Brasa Lenta.
  2. **Texto:** "Assinaturas da casa" → "Os três de *sempre*"; ingredientes como lista de fatos com "·"; novo CTA "Reservar para provar".
  3. **Tipografia:** itálico decorativo saiu dos nomes dos drinks (fica só no título); preço com números tabulares; ingredientes como rótulo pequeno em caixa alta.
  4. **Imagem:** a foto virou o card, com nome, preço e ingredientes sobre a imagem e escurecimento na base.
  5. **Cor:** filete de 3 px no topo de cada card com a cor do drink (Negroni #b8322a, Caju #d9862e, Rapadura #8a4a22); acento brasa só no CTA, com alvo de 44 px.
  6. **Controles:** pulada. São 3 itens fixos, sem carrossel e sem setas.
  7. **Layout:** título menor, contêiner de 1320 para 1440 px, card do meio descendo até 96 px para dar ritmo editorial.
  8. **Micro-interação:** foto aproxima 4% no hover em 350 ms (CSS `.bl-card` no helmet; desligada com `prefers-reduced-motion`).
  9. **Efeito de assinatura:** não feito (opcional). A página já tem o seu: a palavra que se abre.
- Versão final publicada no canvas da Brasa Lenta.

**Arquivos alterados**
- No artifact: `project/Main.dc.html`
- No repo: `web-design/estilos/demos/brasa-lenta/refinar-assinaturas/etapas.py`, `etapa-0.html` … `etapa-8.html` (9 commits), `LOG.md`

## 2026-11-30 19:50 (America/Sao_Paulo) — polish (Impeccable) na Brasa Lenta

**O que foi feito**
- Pedido: `/impeccable-ajustes`. O comando não existe na sessão; foi interpretado como `/impeccable polish` na landing Brasa Lenta, usando a cópia da skill Impeccable deste repo (`web-design/impeccable`).
- `impeccable context` sem PRODUCT.md/DESIGN.md: refino estreito, o visual atual (skill `estilo-noturno-cinematografico`) é a autoridade.
- `impeccable detect` sinalizou:
  - itálico serifado em títulos, fonte Instrument Serif e marquee: mantidos, porque fazem parte do brief/estilo;
  - entrelinha apertada no manifesto: ajustada;
  - padding "colado" em seções de tela cheia: falso positivo;
  - eyebrow acima de título: corrigido.
- `impeccable shot` em 1440×900 e 390×844, com uma cópia de preview do .dc.html renderizada localmente com as imagens.
- Contraste conferido (mínimo 4,65:1; botão brasa 4,76:1).
- Correções:
  1. a entrada do hero parte de um estado já visível (opacidade .25 → 1, 0,9 s, ease-out exponencial), para o nome não sumir se a animação não rodar;
  2. seleção de texto e foco de teclado no tom brasa (`::selection`, `a:focus-visible`);
  3. saíram os eyebrows "A casa" e "O casarão"; "A semana na casa" virou o título da agenda;
  4. preço sem quebra de linha (o "R$ 46" do Old Fashioned quebrava em duas);
  5. legendas das polaroids em tamanho fluido (15–20 px) para caber no celular;
  6. entrelinha do manifesto de 1,18 para 1,24.

**Arquivos alterados**
- No artifact: `project/Main.dc.html`
- No repo: `LOG.md`

## 2026-11-30 19:55 (America/Sao_Paulo) — critique (Impeccable) + correções na Brasa Lenta

**O que foi feito**
- Pedido de usar fotos reais da internet: não foi possível. O ambiente bloqueia bancos de imagem e o canvas não carrega imagens hospedadas fora dele. Pedido à usuária: anexar fotos do Unsplash/Pexels/Wikimedia, com termos de busca sugeridos.
- `/impeccable critique` rodado em modo reduzido (single-context, sem subagentes). Nota 17/24 (71%, "Bom"), com as heurísticas 5, 7, 9 e 10 como n/a.
  - Problemas P1: reserva sem saída; imagens geradas com cara de ilustração.
  - Problemas P2: agenda sem informação; reserva longe do polegar no celular.
  - Problemas P3: marquee sem pausa, link falso do Instagram, palavra que se abre estourando em 390 px.
- O snapshot foi salvo em `web-design/estilos/demos/brasa-lenta/critica/`.
- A usuária escolheu começar pela barra fixa no celular e resolver os 5 itens. Correções publicadas:
  1. **Barra fixa no celular** (≤760 px) com "Reservar mesa" e WhatsApp, alvos de 48 px; o rodapé ganha espaço no fim para não ficar coberto.
  2. **Reserva de verdade**: formulário com noite, data (mínimo hoje), horário, pessoas, nome e WhatsApp, com labels.
     - Se faltar algo, mensagem dizendo o que falta e foco no primeiro campo vazio.
     - Ao enviar, confirmação com resumo ("Jazz de Sexta, 12/12 às 21h, 2 pessoas"), prazo de resposta e "Fazer outro pedido".
     - Botão "Prefiro o WhatsApp" e bloco para grupos acima de 6.
     - Artboard marcado como interativo.
  3. **Agenda informativa**: horário, atração e couvert em cada noite. Tocar numa noite já preenche a noite no formulário de reserva.
  4. **Detalhes**:
     - faixa rolante com botão de pausa (44 px, com rótulo) e pausa no hover;
     - "Brasa Lenta" cabe em 390 px;
     - legenda do balcão mais legível;
     - itálico tirado de "Guarde a sua mesa";
     - Instagram falso trocado por "Como chegar" (Google Maps);
     - aviso de venda proibida para menores de 18 anos.
  5. **Fotos reais**: pendente, aguardando os arquivos.
- O link do WhatsApp usa `wa.me/?text=…`, sem número (abre a escolha de contato). Trocar pelo número real quando houver.

**Arquivos alterados**
- No artifact: `project/Main.dc.html`, `project/canvas.json` (altura 7300, `is_interactive`)
- No repo: `web-design/estilos/demos/brasa-lenta/critica/2026-11-30T22-50-08Z__main-dc-html.md`, `LOG.md`

## 2026-11-30 20:03 (America/Sao_Paulo) — fechamento dos ajustes Impeccable na Brasa Lenta

**O que foi feito**
- Pedido: "aplique e termine o impeccable ajustes". Nenhuma foto real foi anexada, então as imagens geradas continuam; a troca fica pendente.
- Verificação no render (shot 1440×900 e 390×844, com o formulário em estado de erro) do que entrou depois da crítica: agenda informativa, formulário de reserva, mensagem de erro, rodapé e barra fixa no celular.
- Defeitos encontrados e corrigidos:
  1. no celular, a barra fixa cobria e duplicava o botão "Reservar mesa" do hero. Agora o botão do hero some até 760 px e a barra assume a ação;
  2. o botão de pausa da faixa rolante ganhou uma sombra lateral na cor do fundo, para o texto que passa por baixo não colar nele.
- O snapshot da crítica não foi fechado: o P1 das fotos reais continua aberto.

**Arquivos alterados**
- No artifact: `project/Main.dc.html`
- No repo: `LOG.md`

## 2026-11-30 20:05 (America/Sao_Paulo) — correções de mobile na Brasa Lenta

**O que foi feito**
- Relato da usuária: "o site no mobile não funciona bem". Render conferido em 390×844 e 360×740.
- Causas encontradas e corrigidas:
  1. **Alturas em `vh`** no hero (100vh) e no balcão (92vh). No canvas de Design, o `vh` é medido pela moldura do artboard, não pela tela do celular, e as seções podiam ficar enormes ou desproporcionais. Trocadas por `clamp()` em px: hero de 620 a 920 px, balcão de 560 a 860 px.
  2. **Palavra que se abre no celular**: as palavras saíam da tela e a imagem ficava estreita. Até 760 px a seção vira coluna: imagem em 4:5 na largura toda, "Brasa *Lenta*" abaixo e legenda em fluxo normal, sem animação lateral.
  3. **Menu em 3 linhas no celular**: o botão "Reservar mesa" do menu some até 760 px, porque a barra fixa já faz esse papel. O menu fica em 2 linhas (logo + links).
- Conferido: o hero cabe na primeira tela do celular, a seção do balcão aparece inteira e o desktop continua igual.
- Regra aprendida para a skill: em canvas de Design, nada de `vh` em seção; usar px/`clamp()`.

**Arquivos alterados**
- No artifact: `project/Main.dc.html`
- No repo: `LOG.md`

## 2026-12-01 11:47 (America/Sao_Paulo) — fotos reais na Brasa Lenta

**O que foi feito**
- Os sites de imagem (Unsplash etc.) seguem bloqueados no ambiente, mas o GitHub é liberado. Foram clonados 15 repositórios públicos de sites de bar e catalogadas 164 imagens em folhas de contato.
- Só foram usadas fotos com origem e licença declaradas:
  - template **cru-lite** (mikesmithdesign): README/LICENSE declaram que as fotos são do Unsplash e do Pexels;
  - site **Flicker** (rudra-xi): créditos declarados para Pexels e Pixabay;
  - um arquivo com ID do Pexels no nome: `pexels-rachel-claire-5865312` (Rachel Claire).
- Fotos sem origem declarada, ou de bares reais, foram descartadas.
- Escolha:
  - hero: balcão de garrafas (Rachel Claire, Pexels);
  - balcão: adega com prateleiras (cru-lite);
  - drinks (Flicker): vermelho na taça com fumaça para o Negroni, laranja sendo finalizado para o Fitzgerald, âmbar com casca de laranja para o Old Fashioned;
  - polaroids (cru-lite): martinis na bandeja, taças, brinde e garrafas no gelo.
- Tratamento igual em todas (Python/PIL): recorte por espaço, aquecimento âmbar, curva S suave, vinheta e grão leve, WebP de 40 a 330 KB.
- Ajustes:
  - foto do salão em arco descartada, porque tinha letreiro em inglês ("Real food. Real people.");
  - "15 PLN" escrito a giz recortado da foto das garrafas;
  - as legendas das polaroids passaram a descrever as fotos (sem escada, vitrola nem bonde, que não tinham foto com licença clara);
  - alts reescritos;
  - camada escura do hero aliviada, porque a foto real já é escura.
- Crédito no rodapé: "Fotos: Rachel Claire (Pexels) e acervos livres do Unsplash, Pexels e Pixabay, tratadas pela GabitsDesign."
- Para cliente real: trocar por fotos próprias do lugar.

**Arquivos alterados**
- No artifact: `project/Main.dc.html` + 9 assets novos
- No repo: `LOG.md`

## 2026-12-01 11:53 (America/Sao_Paulo) — hero e manifesto "uau" na Brasa Lenta

**O que foi feito**
- Pedido: as duas primeiras seções precisam surpreender, principalmente no celular. Conceito: **"acenda o bar"**.
- **Hero:**
  - Abertura cinematográfica: tudo escuro, uma chama aparece em 0,5 s e a luz se espalha em 1,9 s (ease-out cúbico) revelando a foto do bar.
  - A **vela segue o dedo/mouse**: `onPointerMove`/`onPointerDown` + laço `requestAnimationFrame` com suavização (lerp .09), escrevendo `--x/--y/--r` no estilo da seção. A camada de escuridão é um `radial-gradient` com o "furo" de luz nesse ponto, mais um brilho âmbar em `screen`.
  - A luz tremula como vela (raio oscila 2–3%). Sem toque por 2,6 s, ela passeia sozinha pela cena.
  - `touch-action: pan-y` mantém a rolagem vertical no celular.
  - Chama em CSS no ponto da luz; 18 brasas subindo com tempos e desvios variados.
  - "Brasa Lenta" acende letra a letra (cinza → laranja-brasa com brilho → creme), "Lenta" em itálico na segunda linha do celular.
  - Dica "Toque ou arraste para acender o bar" (ou "Mova o mouse…"), que some no primeiro toque.
- **Manifesto:** cada palavra acende com a rolagem (cinza → brasa com brilho → creme) via `view-timeline` (scroll-driven animations), com faixas escalonadas por palavra e 7 brasas no fundo. Sem suporte, o texto aparece pronto.
- Com movimento reduzido, a luz abre inteira, sem tremor, chama ou brasas.
- Render conferido em 390×844 e 1440×900 com estado simulado da luz.

**Arquivos alterados**
- No artifact: `project/Main.dc.html` (CSS do hero e do manifesto, markup e lógica no `DCLogic`)
- No repo: `LOG.md`

## 2026-12-01 11:56 (America/Sao_Paulo) — performance do hero no celular (Brasa Lenta)

**O que foi feito**
- Relato: "no celular fica travado". Causa provável: a cada quadro o código redesenhava camadas de tela cheia:
  - `radial-gradient` com variáveis CSS mudando, o que também recalculava o estilo de todos os filhos da seção;
  - camada em `mix-blend-mode: screen`;
  - filtro SVG `feTurbulence`;
  - 25 brasas com `box-shadow`;
  - `text-shadow` animado em letras de 236 px.
- Reescrito para mexer só em `transform` e `opacity` (composição na GPU):
  - a escuridão virou uma camada pronta com o dobro do tamanho do hero e o "furo" de luz no centro, movida por `translate3d`;
  - brilho âmbar e chama ficam num grupo "lamp", também movido por `translate3d`; o tremor da vela é animação CSS de escala;
  - a abertura no escuro virou uma capa preta que some (opacidade) enquanto o brilho cresce (escala), sem gradiente animado;
  - granulado SVG e blend removidos do hero; brasas reduzidas a 14 no total, com fundo em degradê em vez de `box-shadow`, e `will-change`;
  - letras e palavras do manifesto animam só a cor (sem `text-shadow`).
- Laço do `requestAnimationFrame`:
  - lê o tamanho do hero uma vez por quadro e escreve só 2 transforms;
  - pula a escrita quando a luz está parada;
  - pausa quando o hero sai da tela (IntersectionObserver).
- O toque usa o tamanho guardado do último quadro, sem forçar layout a cada movimento do dedo.

**Arquivos alterados**
- No artifact: `project/Main.dc.html`
- No repo: `LOG.md`

## 2026-12-01 12:00 (America/Sao_Paulo) — barra de navegação no celular (Brasa Lenta)

**O que foi feito**
- Antes, no celular, o topo mostrava "Brasa Lenta" e uma linha solta de links pequenos (Carta · O casarão · Agenda).
- Agora (até 760 px): uma linha só, com "Brasa Lenta" à esquerda e o botão "Menu ☰" à direita (44 px, fundo translúcido, `aria-expanded`/`aria-controls`). No desktop a navegação continua igual.
- "Menu" abre uma tela cheia (`role="dialog"`, `aria-modal`):
  - fundo noturno com brilho brasa no canto;
  - links grandes em serifada, alternando romano e itálico, com subtítulo à direita (Carta · Os três de sempre; O casarão · 1912, Santa Teresa; Agenda · Quinta a domingo; **Reservar** em laranja-brasa · Resposta em até 2 h);
  - entrada em cascata de 70 ms;
  - endereço e horário no rodapé do menu, mais o botão do WhatsApp;
  - "Fechar ✕" no topo.
- Tocar num link fecha o menu e rola até a seção.
- Render conferido em 390×844, com o menu fechado e aberto.

**Arquivos alterados**
- No artifact: `project/Main.dc.html`
- No repo: `LOG.md`

## 2026-12-01 19:01 (America/Sao_Paulo) — adicionada a skill cara-propria

**O que foi feito**
- Adicionada `web-design/cara-propria/` ← matheusmongarde/cara-propria @ abb197f (Matheus Mongarde, licença MIT), copiada sem alterações (exceto o `.gitignore` do repo original, que não faz parte da skill).
- O que a skill faz: método em 8 passos, em português, para tirar a cara de IA de qualquer interface: ficha de 5 linhas, escolha de um "mundo" (material, luz, uma cor de ação, fontes), tokens (escala 1,25, base de 8px, grade de 12), moldura fixa e uma estrutura dominante por tela, medição no navegador (360/390/1440 px, claro e escuro), lista anti-IA e um `DESIGN.md` deixado no projeto.
- Conteúdo: `SKILL.md`, 11 referências (`referencias/`), 6 casos reais (`casos/`), modelos (`modelos/DESIGN.md`, `tokens.css`, `composicao.md`), 2 scripts Node sem dependências (`scripts/varredura.mjs`, `scripts/medir-no-navegador.js`) e 15 prints (`prints/`). 42 arquivos, ~5,4 MB.
- Criado o carregador `web-design/_loaders/cara-propria/SKILL.md`: baixa a skill completa do GitHub para `/tmp/skills/cara-propria` e segue o original; espelho de reserva neste repo. Inclui aviso para não copiar a identidade dos casos em projetos de cliente.
- `web-design/README.md`: nova linha na tabela (fonte, commit, licença) e contagem 11 → 12.
- `README.md`: contagem 11 → 12.
- `web-design/GUIA.md`: Cara Própria adicionada na etapa "2. Criar", para identidade própria do zero ou quando o projeto precisa de um `DESIGN.md`.
- Instalação no Claude (claude.ai): proposta a skill pelo carregador.

**Arquivos alterados**
- Criados: `web-design/cara-propria/**` (42 arquivos), `web-design/_loaders/cara-propria/SKILL.md`
- Editados: `README.md`, `web-design/README.md`, `web-design/GUIA.md`, `LOG.md`
