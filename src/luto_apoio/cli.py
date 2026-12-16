import json, sys
from . import __version__
from .core import analisar, demo, grafico_svg
from .web import serve

def main(argv=None):
    a=list(sys.argv[1:] if argv is None else argv)
    if not a or a[0] in ('-h','--help'):
        print('Uso: ara285 <demo|acolher arquivo.json|grafico [saida.svg]|serve|--version>'); return 0
    if a[0]=='--version': print('ara285 '+__version__); return 0
    if a[0]=='demo': print(demo(),end=''); return 0
    if a[0]=='acolher':
        if len(a)<2: print('informe o arquivo JSON',file=sys.stderr); return 2
        with open(a[1],encoding='utf-8') as f: r=analisar(json.load(f))
        print(json.dumps(r,ensure_ascii=False,indent=2)); return 0
    if a[0]=='grafico':
        destino=a[1] if len(a)>1 else 'assets/grafico.svg'
        open(destino,'w',encoding='utf-8').write(grafico_svg()); print('gráfico em '+destino); return 0
    if a[0]=='serve': serve(int(a[1]) if len(a)>1 else 2850); return 0
    print('comando desconhecido: '+a[0],file=sys.stderr); return 2
