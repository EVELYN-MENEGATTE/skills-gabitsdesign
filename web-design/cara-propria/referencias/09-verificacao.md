# 09. Verificação

Código que "parece certo" não é tela certa. Toda tarefa que mexe em tela termina
aqui. Só diga que acabou depois de passar.

## Rotina

1. **Varredura estática:**
   `node <pasta-da-skill>/scripts/varredura.mjs <pasta-do-projeto>`
   Corrija tudo marcado como ERRO. AVISO precisa de porquê ou de conserto.
2. **Subir o app** no modo de desenvolvimento e abrir num navegador de verdade
   (extensão do Chrome, Playwright, Puppeteer, o navegador embutido do agente).
   Se precisar de login, use um usuário de teste do banco local. Nunca crie
   usuário de teste em produção. Credencial fica num arquivo fora do git.
3. **Abrir a tela em 360px, 390px e 1440px**, e no tema escuro se a tela usa cor.
4. **Medir:** cole `scripts/medir-no-navegador.js` no console (ou rode pela
   ferramenta de JavaScript do navegador). Ele devolve JSON com:
   - rolagem horizontal e o elemento que causa;
   - texto abaixo de 15px que não é rótulo;
   - alvo de toque abaixo de 44px;
   - contraste abaixo de 4,5:1 (texto normal) ou 3:1 (grande);
   - imagem sem largura/altura;
   - quantas famílias de fonte estão renderizando;
   - quantos blocos usam a cor de ação como fundo.
5. **Olhar o print** com `10-anti-ia.md` do lado, item por item. E conferir com o
   DESIGN.md do projeto: moldura, estrutura dominante, números e chips, cards,
   imagem/ícone/emoji, excesso de texto, acessibilidade, identidade das entidades.
6. **Corrigir e repetir** 3 a 5 até não sobrar falha.
7. Prints da conferência são de trabalho: não vão para o repositório.

## Checklist rápido do print

- [ ] Dá para dizer o mundo do produto olhando só o print, sem ler nada?
- [ ] Existe exatamente um peso 1 e um bloco cheio na cor de ação?
- [ ] A estrutura dominante é diferente da tela anterior?
- [ ] Os espaços variam (1×, 2×, 3×) ou está tudo igual?
- [ ] Alguma seção poderia trocar de lugar com outra sem ninguém notar? (se sim, ela não tem função)
- [ ] A ação principal aparece na primeira dobra a 360×640?
- [ ] O escuro parece desenhado ou parece o claro invertido?
- [ ] Tem algum parágrafo onde caberia um número, um gráfico ou um botão?

## Se não deu para abrir navegador

Diga exatamente isso: "não consegui abrir no navegador, a verificação visual não
foi feita". Nunca escreva "testado" sem ter visto a tela.

## Pontuação (opcional, para página de venda)

| Item | Peso |
|---|---|
| Mundo reconhecível no print | 15 |
| Hierarquia: um peso 1, um bloco cheio | 15 |
| Estrutura dominante própria / capítulos com função | 15 |
| Tokens respeitados (varredura sem ERRO) | 10 |
| Tipografia (escala, tracking, medida) | 10 |
| Acessibilidade (contraste, toque, foco, 360px) | 15 |
| Imagem real / sem emoji / ícone uniforme | 10 |
| Movimento com motivo e reduzido | 5 |
| Copy concreta (sem frase de IA) | 5 |

Abaixo de 90: volta para o passo que falhou.
