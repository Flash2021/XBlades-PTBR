"""Mostra japones | PT lado a lado (o japones e' a base). uso: lado.py arquivo..."""
import sys,re
for n in sys.argv[1:]:
    print('=====',n); P=dict(l.split('|',1) for l in open(f'traducao/pt/{n}.txt',encoding='utf8').read().split('\n') if '|' in l)
    for l in open(f'traducao/fonte/{n}.txt',encoding='utf8').read().split('\n'):
        c=l.split('|')
        if len(c)<3: continue
        j=next((x[2:] for x in c[2:] if x.startswith('J ')),'(sem JP) '+c[2]); print(f'{c[0]}|{j}\n   > {P.get(c[0])}')
