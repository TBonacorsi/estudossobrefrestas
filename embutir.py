# embutir.py -- embute no HTML exatamente as mesmas gravações para todes.
#
# Pasta de trabalho:
#   estudos-sobre-frestas-1.html   (no gitHub vai aparecer como index.html e ajuste ENTRADA)
#   audio/automoveis.mp3, vozes.mp3, espacos.mp3, passaros.mp3
#
# Uso:
#   python3 embutir.py             -> grava o SHA-256 de cada arquivo no HTML.
#                                     Publique o HTML junto da pasta audio/ (ex.: GitHub Pages).
#                                     Se um arquivo faltar ou for diferente, a página não toca.
#   python3 embutir.py --embutir   -> além do hash, coloca os sons dentro do próprio HTML
#                                     (arquivo único, funciona offline, fica bem maior mas é o jeito).
import base64, hashlib, json, sys

ENTRADA = 'index.html'
SAIDA   = 'index.html'
EMBUTIR = '--embutir' in sys.argv

NOMES = ['automóveis', 'vozes humanas', 'espaços expositivos', 'não identificados']
ARQS  = ['EstudosAM', 'EstudosVZ', 'EstudosEE', 'EstudosNI']
# Declaração de captura de cada tipologia:
INFO  = [
    '[quem gravou, onde, quando, com qual equipamento, quantos trechos]',
    '[quem gravou, onde, quando, com qual equipamento, quantos trechos]',
    '[quem gravou, onde, quando, com qual equipamento, quantos trechos]',
    '[quem gravou, onde, quando, com qual equipamento, quantos trechos]',
]

rec = []
for nome, arq, info in zip(NOMES, ARQS, INFO):
    caminho = f'{arq}.mp3'
    dados = open(caminho, 'rb').read()
    r = {'nome': nome, 'arquivo': caminho,
         'sha256': hashlib.sha256(dados).hexdigest(), 'info': info}
    if EMBUTIR:
        r['dados'] = 'data:audio/mpeg;base64,' + base64.b64encode(dados).decode()
    rec.append(r)
    print(f'{nome}: {len(dados)/1e6:.1f} MB  sha256 {r["sha256"][:12]}...')

html = open(ENTRADA, encoding='utf-8').read()
a = html.index('/*REC*/')
b = html.index('/*FIM*/')
html = html[:a] + '/*REC*/' + json.dumps(rec, ensure_ascii=False) + html[b:]
open(SAIDA, 'w', encoding='utf-8').write(html)
print('gravado:', SAIDA, f'({len(html)/1e6:.1f} MB)')
