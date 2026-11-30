# estilos

9 skills de **direção visual**, criadas pela GabitsDesign a partir do estudo de cerca de 45 landings de referência (posts da Pentaclay no X e gravações de tela). São 8 estilos e 1 filtro anti-template.

**Para testar:** [TEMAS.md](TEMAS.md) tem uma marca fictícia completa para cada skill de site (Brasa Lenta, Alecrim, Vão Arquitetura, Prumo, Volt Já, Feirinha, Lastro, Torno Zero, Ponte) e dois exercícios (refinar-secao e evitar-template-generico).

**Para escolher qual usar, leia o [GUIA.md](GUIA.md)** (o que é cada estilo, para qual segmento serve e um índice segmento → estilo).

Cada pasta tem um `SKILL.md` com: quando usar e quando não usar, referências estudadas, paleta em CSS, tipografia (fontes gratuitas), direção de imagem, layout, seções típicas, movimento (com valores), voz do texto, armadilhas e checklist.

| Skill | Em uma linha | Referências | Bom para |
|---|---|---|---|
| [`estilo-noturno-cinematografico`](estilo-noturno-cinematografico/SKILL.md) | Escuro e quente, serifada fina, foto/vídeo em tela cheia, movimento lento | EMBER, Marlo's, Nocturne, Harlow & Vane, Tepida, Zero | Bar, restaurante, hotel, spa, luxo |
| [`estilo-editorial-claro`](estilo-editorial-claro/SKILL.md) | Creme, serifada com itálico, uma direção de arte, ritmo de revista | maison olive, Aurelle, Rooted in community, Meet Thalia, Build something worth paying for, Fernwell, Harvey, High-growth machine | Lavanderia premium, skincare, terapeuta, advocacia, viagem boutique |
| [`estilo-suico-tipografico`](estilo-suico-tipografico/SKILL.md) | Grotesca gigante, grade rígida, seções numeradas, tabelas | Ansel Architects, Justine Mahoney, Zynqehouse | Arquitetura, fotógrafo, moda, portfólio, site da GabitsDesign |
| [`estilo-profissional-caloroso`](estilo-profissional-caloroso/SKILL.md) | Uma cor de marca + um acento, bento de números, (01), contato à vista | Noovotic, Ventrix, CPA firm, tally&pine, Adrian Kovač, Healthcare centered on you | Contabilidade (Átrio), consultoria, saúde, jurídico |
| [`estilo-servico-local-bold`](estilo-servico-local-bold/SKILL.md) | Escuro + laranja/amarelo, condensada em caixa alta, telefone no hero | Plumbing done right, POWER DONE RIGHT, Sawlpv | Eletricista, encanador, reformas, emergência |
| [`estilo-produto-em-fragmentos`](estilo-produto-em-fragmentos/SKILL.md) | Claro e amigável, app mostrado em pedaços de UI, imagens no título | Roava, Reelux, Chekkit, Bring your projects | Apps, plataformas, Vitrine FanPop |
| [`estilo-saas-escuro`](estilo-saas-escuro/SKILL.md) | Preto, produto em vidro, preço com coluna em destaque | Zero, Nexora (escuro), Vizually, Avora | Só software (estilo saturado) |
| [`estilo-hud-tecnico`](estilo-hud-tecnico/SKILL.md) | Interface de instrumento: mono, [colchetes], //rótulos, callouts sobre a imagem, miras, 1 acento elétrico | aeroespacial, chip, Vector, Atomic Sleep, Iris, usinagem CNC, Quorum | IA aplicada, deep tech, hardware, biotech, indústria |
| [`evitar-template-generico`](evitar-template-generico/SKILL.md) | Auditoria com 23 sinais de template, pesos e correções | Zenith, Solarify, Oravo, Archevo, Vantaé, Formhaus, Barbershop, Nexora, Aerova | Filtro final de qualquer site |

## Como usar no fluxo

1. **Direção:** escolha **um** `estilo-*` pelo ramo e pela personalidade do cliente (tabela acima).
2. **Criar:** construa com `hallmark` (ou `taste-skill` / `impeccable`) seguindo o DNA do estilo.
3. **Polir:** `make-interfaces-feel-better`.
4. **Revisar:** `evitar-template-generico` + `tapa-de-ux`.

Não misture dois estilos na mesma página. Se o cliente pede "algo entre os dois", escolha um como base e pegue só um elemento do outro.

## Instalar

- **Claude Code:** copie a pasta para `~/.claude/skills/<nome>/` (ou `.claude/skills/` do projeto).
- **claude.ai:** cada skill é um único `SKILL.md`, então pode ser enviada direto em Customize → Skills (zipe a pasta).
- **Codex / Cursor / outros:** copie para a pasta de skills do agente.

As referências citadas são sites de terceiros, usados apenas como estudo. As skills descrevem padrões; não copie layouts, textos ou imagens desses sites.
