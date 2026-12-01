# 10. Anti-IA: a lista completa

Cada item é sintoma de que ninguém decidiu. Troque pelo que está ao lado.
Ordem: o que mais denuncia primeiro.

## Os dez que mais denunciam

| # | Sintoma | No lugar |
|---|---|---|
| 1 | Gradiente roxo-azul, glow neon, blob desfocado de fundo | os neutros do mundo + uma cor de ação suja/terrosa |
| 2 | Três cards iguais lado a lado (ícone colorido, título, duas linhas) | a estrutura dominante certa (`05-composicao.md`) |
| 3 | Inter/system em tudo, título sem tracking, tamanhos soltos | par com papel escrito, escala 1,25, tracking −0,02 a −0,03em |
| 4 | Todas as seções com o mesmo padding | ritmo 1×/2×/3× |
| 5 | Fundo branco puro + cinzas Tailwind padrão | neutros puxados 2–4% para o material |
| 6 | Emoji como ícone | uma biblioteca de ícone, traço uniforme, ou nada |
| 7 | Glassmorphism / `backdrop-filter` em tudo | material do mundo; vidro só se o mundo pede, e uma vez |
| 8 | Faixa de 4 KPIs + gráfico + tabela em toda tela | moldura igual, miolo diferente |
| 9 | Hero com três parágrafos e dois botões iguais | uma frase, uma linha de apoio, um CTA |
| 10 | "Eleve seu negócio", "solução completa", "revolucionário" | o resultado concreto, com número |

## Estrutura

| Sintoma | No lugar |
|---|---|
| Passo 1-2-3 em fila de ícones | escada diagonal, linha do tempo vertical, pilha sobreposta |
| Tudo encostado à esquerda, um bloco embaixo do outro | eixo escolhido por capítulo, arranjos 7/5 e 8/4 |
| Seção de "benefícios" e outra de "vantagens" | uma seção, com função escrita |
| Faixa "+500 clientes / +10 anos / +98%" | o número mais forte, gigante, com contexto |
| Logos de "empresas que confiam" inventadas | prova real ou demonstração |
| Depoimento sem nome nem fonte | avaliação real com nome e fonte, ou nada |
| Rodapé com 40 links em 5 colunas | rodapé como último capítulo, com a forma do mundo |
| Linha cinza entre seções, fundo alternando branco/cinza | costura (sobreposição, elemento que atravessa, forma, rima) |
| Cabeçalho de 90px com CTA dentro do hambúrguer | 56–64px, CTA fora do menu |
| Card dentro de card | um nível só |
| Carrossel automático | grade ou pilha estática |
| Grade de cards quadrados como solução para tudo | lista é lista, tabela é tabela, prontuário é prontuário |
| Página de painel = sidebar + header + grid de cards | moldura + estrutura dominante com porquê |
| Modal para tudo | edição no lugar, gaveta lateral, expansão inline |

## Visual

| Sintoma | No lugar |
|---|---|
| Sombra pesada + borda colorida no mesmo card | sombra macia **ou** borda fina |
| Sombra `rgba(0,0,0,.25)` cinza morto | sombra na cor da tinta, alfa baixo, duas camadas |
| Borda esquerda colorida grossa como destaque | peso tipográfico ou bloco cheio único |
| Ícone colorido em quadradinho colorido em cada card | chip neutro ou nada |
| Raio 24px em tudo, inclusive botão pequeno | um raio por família, raio aninhado correto |
| Arco-íris de status saturado (`#3b82f6`, `#ef4444`, `#22c55e`) | tons sujos do sistema; estado só para estado |
| Texto cinza-claro sobre branco | 4,5:1 mínimo |
| Gradiente no texto do título | cor sólida; ponto final na cor de ação |
| Foto de banco sorrindo para a câmera | foto real, print real, arte própria |
| Ilustração 3D isométrica genérica | arte do mundo ou efeito com código |
| Escuro = claro invertido com `#000` | escuro com tokens próprios, superfícies em degraus |
| Pílula "Novo!" / "Beta" piscando | selo de estado quieto |

## Copy

| Sintoma | No lugar |
|---|---|
| "Bem-vindo ao nosso site" | a frase do hero |
| "Saiba mais", "Clique aqui", "Enviar" | o que acontece ao clicar |
| "Qualidade e excelência", "Compromisso com você" | a prova que justificaria a frase |
| "Nós somos uma empresa que…" | o que o cliente ganha |
| "Nenhum dado encontrado" | o que vai aparecer ali e como fazer aparecer |
| "Desbloqueie", "potencialize", "alavanque", "jornada" | verbo concreto |
| Travessão longo em toda frase, listas de três adjetivos | frase curta, uma ideia |
| Urgência falsa (contador que reinicia) | prazo real ou nenhum |
| Dois parágrafos de subtítulo | uma linha |

## Movimento

| Sintoma | No lugar |
|---|---|
| Tudo com fade-up ao rolar | só onde orienta; hero no primeiro quadro |
| Hover que cresce 105% em todo card | sobe 1px + sombra alta, 160ms |
| Elemento pulsando sem parar | confirmação única |
| `transition: all 0.3s` | propriedades específicas, 120–260ms |
| Parallax em várias camadas | uma camada ou imagem estática |
| Cursor customizado | o do sistema |
| Animação sem `prefers-reduced-motion` | sempre com |

## Código que denuncia

| Sintoma | No lugar |
|---|---|
| Hex solto no componente | token |
| `dark:` espalhado por componente | tokens redefinidos no tema |
| `px` arbitrário (`p-[13px]`, `text-[22px]`) | degrau da escala |
| `z-index: 9999` | escala de camadas (10, 20, 30, 40, 50) |
| `!important` para ganhar briga de estilo | especificidade certa ou camada (`@layer`) |
| Div clicável sem `button` | elemento semântico |
| Imagem sem `alt`, `width`, `height` | os três |
