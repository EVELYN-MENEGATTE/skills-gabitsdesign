---
name: cara-propria
description: "/cara-propria: tira a cara de IA de qualquer interface. Obriga a escolher um mundo (material, luz, uma cor de ação, fontes), escreve tokens, fixa a moldura e dá a cada tela uma estrutura dominante; mede no navegador (360, 390, 1440px, claro e escuro), passa a lista anti-IA e deixa um DESIGN.md. Use com /cara-propria, ou ao pedir site, landing, painel, dashboard, app, tela, componente, sistema de design ou DESIGN.md, ou quando algo estiver com cara de IA, genérico ou template."
---

# Cara Própria (Matheus Mongarde)

Esta skill carrega a versão completa de **cara-propria** direto do GitHub (matheusmongarde/cara-propria), com o SKILL.md original e todos os arquivos de apoio (referências, casos, modelos e scripts de medição).

## Passo 1: baixar (uma vez por sessão)

```bash
D=/tmp/skills/cara-propria
if [ ! -f "$D/SKILL.md" ]; then
  rm -rf "$D" && mkdir -p /tmp/skills
  GIT_LFS_SKIP_SMUDGE=1 git clone -q --depth 1 https://github.com/matheusmongarde/cara-propria "$D"
fi
ls "$D"
```

Se o GitHub público falhar, use o espelho privado: repositório `EVELYN-MENEGATTE/skills-gabitsdesign`, pasta `web-design/cara-propria` (anexe com add_repo e leia de lá).

## Passo 2: seguir a skill completa

Leia `$D/SKILL.md` inteiro e siga as instruções como se fossem desta skill. Todo caminho relativo citado lá (`referencias/`, `casos/`, `modelos/`, `scripts/`) fica dentro de `$D`. Carregue só os arquivos de apoio que a tarefa pedir. Os scripts são Node 18+ puro, sem `npm install`: rode-os passando caminhos absolutos (ex.: `node $D/scripts/varredura.mjs <pasta-do-projeto>`).

## Limites

- Não copie os prints de `$D/prints/` nem a identidade dos casos (mamaevireidev, deidegraca etc.) para projetos de cliente: são referência de método, não modelo para imitar.
- Se o projeto já tem `DESIGN.md` ou tokens, a regra zero da skill vale: o que já existe manda.
