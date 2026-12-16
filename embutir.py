
# embutir.py -- Trabalho com a versão final das gravações
# Uso:
#   python3 embutir.py             -> grava o SHA-256 de cada arquivo no HTML.
#                                     Se um arquivo faltar ou for diferente, a página não toca.
#   python3 embutir.py --embutir
#                                    
import base64, hashlib, json, sys

ENTRADA = 'estudos-sobre-frestas-1.html'
SAIDA   = 'index-final.html'
EMBUTIR = '--embutir' in sys.argv

NOMES = ['automóveis', 'vozes humanas', 'espaços expositivos', 'não identificados']
ARQS  = ['EstudoAM', 'EstudoVZ', 'EstudoEE', 'EstudoNI']
# Declaração de captura de cada tipologia (aparece em "sobre as gravações"):
INFO  = [
    'Gravado por Fernanda Vaidergorn, com um iPhone 16E, em uma tarde de visita ao MAC, em São Paulo (2 de julho de 2026).',
    'Gravado por Fernanda Vaidergorn, com um iPhone 16E, em uma tarde de visita ao MAC, em São Paulo (2 de julho de 2026).',
    'Gravado por Fernanda Vaidergorn, com um iPhone 16E, em uma tarde de visita ao MAC, em São Paulo (2 de julho de 2026).',
    'Gravado por Fernanda Vaidergorn, com um iPhone 16E, em uma tarde de visita ao MAC, em São Paulo (2 de julho de 2026).',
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
