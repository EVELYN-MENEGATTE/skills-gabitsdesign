import re, os, sys
OUT = sys.argv[1]
s = open('/tmp/carta-antes.html').read()
def rep(a, b, n=1):
    global s
    assert s.count(a) >= 1, ('faltou', a[:80])
    s = s.replace(a, b) if n == 0 else s.replace(a, b, n)
def snap(k):
    open(f'{OUT}/etapa-{k}.html', 'w').write(s)
snap(0)
NEG, FITZ, OLD = '321ba126fae0203bca18a282eb0c4abd', '04d79e67f97fe83a4d40dcddda14bccc', '0d3fd9bf2da72e197e1d89952a3d7dca'

# 1 LIMPAR: subtítulo repete o manifesto; frases de efeito nas descrições
rep('\n<p style="margin: 0; max-width: 360px; color: #9c8f80">Três drinks que ficam o ano inteiro. O resto da carta troca a cada estação.</p>', '')
rep(' Amargo, ácido, sem pressa.', '')
rep(' O drink que dá nome à casa.', '')
rep(' Mexido devagar, servido em pedra única.', '')
snap(1)

# 2 TEXTO: título curto e verdadeiro, ingredientes como fato, CTA real
rep('Assinaturas da <em>casa</em>', 'Os três de <em>sempre</em>')
rep('Gin, Campari, vermute da casa e cambuci da Serra do Mar.', 'Gin · Campari · vermute da casa · cambuci da Serra do Mar')
rep('Gin, caju assado na brasa, limão e duas gotas de angostura.', 'Gin · caju assado na brasa · limão · angostura')
rep('Bourbon, rapadura de Paraty e bitter de laranja.', 'Bourbon · rapadura de Paraty · bitter de laranja')
rep('</h2>\n</div>', '</h2>\n<a href="#reserva" style="font-size: 13px; letter-spacing: .12em; text-transform: uppercase; color: #efe6da; text-underline-offset: 6px">Reservar para provar</a>\n</div>')
snap(2)

# 3 TIPOGRAFIA: itálico decorativo só no título; preço tabular; ingredientes como rótulo pequeno
for a in ('Negroni de <em>Cambuci</em>', 'Fitzgerald de <em>Caju</em>', 'Old Fashioned de <em>Rapadura</em>'):
    rep(a, a.replace('<em>', '').replace('</em>', ''))
rep('<p style="margin: 0; font-size: 14px; color: #9c8f80">R$', '<p style="margin: 0; font-size: 15px; color: #bfb2a2; font-variant-numeric: tabular-nums">R$', 0)
rep('<p style="margin: 0; color: #bfb2a2; font-size: 15px">', '<p style="margin: 0; color: #9c8f80; font-size: 12px; letter-spacing: .1em; text-transform: uppercase; line-height: 1.7">', 0)
snap(3)

# 4 IMAGEM: a foto é o produto -> nome e preço sobre a imagem, com escurecimento na base
def card(blob, alt, name, price, ingr, extra=''):
    return (f'<article class="bl-card" style="position: relative; overflow: hidden{extra}">\n'
            f'<img src="/_blob/{blob}" alt="{alt}" style="width: 100%; aspect-ratio: 4 / 5; object-fit: cover; display: block">\n'
            f'<div style="position: absolute; inset: auto 0 0 0; padding: 96px 24px 24px; background: linear-gradient(180deg, transparent, rgba(12,8,7,.92)); display: flex; flex-direction: column; gap: 10px">\n'
            f'<div style="display: flex; justify-content: space-between; gap: 16px; align-items: baseline"><h3 style="margin: 0; font-family: \'Instrument Serif\', serif; font-weight: 400; font-size: 32px; line-height: 1.1">{name}</h3><p style="margin: 0; font-size: 15px; color: #efe6da; font-variant-numeric: tabular-nums">{price}</p></div>\n'
            f'<p style="margin: 0; color: #bfb2a2; font-size: 12px; letter-spacing: .1em; text-transform: uppercase; line-height: 1.7">{ingr}</p>\n'
            f'</div>\n</article>')
cards4 = [card(NEG, 'Negroni de Cambuci num copo, à luz de vela', 'Negroni de Cambuci', 'R$ 42', 'Gin · Campari · vermute da casa · cambuci da Serra do Mar'),
          card(FITZ, 'Fitzgerald de Caju numa taça, à luz de vela', 'Fitzgerald de Caju', 'R$ 38', 'Gin · caju assado na brasa · limão · angostura'),
          card(OLD, 'Old Fashioned de Rapadura num copo, à luz de vela', 'Old Fashioned de Rapadura', 'R$ 46', 'Bourbon · rapadura de Paraty · bitter de laranja')]
i = s.index('<article'); j = s.rindex('</article>') + len('</article>')
s = s[:i] + '\n'.join(cards4) + s[j:]
snap(4)

# 5 COR: cada drink com sua cor-identidade (filete no topo do card); acento só na ação
COL = {NEG: '#b8322a', FITZ: '#d9862e', OLD: '#8a4a22'}
for b, c in COL.items():
    k = s.index(f'/_blob/{b}'); a = s.rindex('<article', 0, k); e = s.index('>', a)
    s = s[:e] + s[e:]  # no-op âncora
    s = s[:a] + s[a:e].replace('overflow: hidden', f'overflow: hidden; border-top: 3px solid {c}') + s[e:]
rep('color: #efe6da; text-underline-offset: 6px">Reservar para provar</a>', 'color: #c2643a; text-underline-offset: 6px; min-height: 44px; display: inline-flex; align-items: center">Reservar para provar</a>')
snap(5)

# 6 CONTROLES: 3 itens fixos, sem carrossel -> nada de setas; CTA já tem alvo de 44px. Etapa pulada.
snap(6)

# 7 LAYOUT: título menor à esquerda; grade com ritmo (card do meio desce), sangrando mais na largura
rep('max-width: 1320px; margin: 0 auto', 'max-width: 1440px; margin: 0 auto')
rep('font-size: clamp(44px, 5vw, 72px); line-height: 1">Os três de', 'font-size: clamp(36px, 3.6vw, 52px); line-height: 1">Os três de')
rep('margin-bottom: 64px', 'margin-bottom: 48px')
rep('<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 32px">',
    '<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 24px; align-items: start">')
k = s.index(f'/_blob/{FITZ}'); a = s.rindex('<article', 0, k); e = s.index('>', a)
s = s[:a] + s[a:e].replace('overflow: hidden', 'overflow: hidden; margin-top: clamp(0px, 6vw, 96px)') + s[e:]
snap(7)

# 8 MICRO-INTERAÇÃO: no hover/foco, a foto aproxima devagar (300 ms) — CSS no helmet (.bl-card)
snap(8)
print('ok')
