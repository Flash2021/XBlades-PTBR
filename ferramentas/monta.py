"""Monta ob.vromfs.bin e launcher.dat em PT-BR a partir dos originais do jogo. Saida: saida/novo/"""
import sys,os,csv,io,re,zlib,zipfile,hashlib
sys.path.insert(0,os.path.dirname(__file__)); os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vromfs import abre,fecha
from fontbin import le
J=(sys.argv[1] if len(sys.argv)>1 else 'C:/Program Files (x86)/Steam/steamapps/common/X-Blades').rstrip('/\\')+'/'
sha=lambda b:hashlib.sha1(b).hexdigest(); rd=lambda p:open(p,'rb').read()
ORIG={}; erros=[]; avisos=[]
def carrega(n): return {int(l.split('|',1)[0]):l.split('|',1)[1] for l in open(f'traducao/pt/{n}.txt',encoding='utf8').read().split('\n') if l}
def fonte(n):
    r={}
    for l in open(f'traducao/fonte/{n}.txt',encoding='utf8').read().split('\n'):
        if not l: continue
        a=l.split('|'); r[int(a[0])]=('ref',a[1][1:]) if len(a)==2 and a[1].startswith('=') else ('id',a[1])
    return r
PT={n[:-4]:carrega(n[:-4]) for n in os.listdir('traducao/pt')}
F={f['nome']:f for f in le(rd(J+'gui/fonts.1080.bin'))[0]}
def larg(t,f='system'):
    f=F[f]; t=re.sub(r'<[^>]*>|\^[^^]*\^','',t)
    return max(sum(f['G'][f['M'][ord(c)]][8] for c in l if ord(c) in f['M']) for l in t.split('\\n'))
FONTE={'level_complete':'victory','level_finished':'victory','combo/mult_format':'catwoman'}
cod=lambda t:sorted(re.findall(r'%[0-9.]*[sd]|\^[^^]+\^|<[^>]+>',t))
def insere(b,e,novos):
    # poe a celula nova logo apos a coluna e, sem regravar o resto (o jogo nao aceita celula vazia escrita como "")
    o=bytearray(); lin=col=0; asp=False; feito=False
    def poe():
        v=novos[lin]; o.extend(b';'+(b'"'+v.replace('"','""').encode()+b'"' if v else b''))
    for c in b:
        ch=bytes([c])
        if c==34: asp=not asp
        if not asp and c in b';\r\n':
            if col==e and not feito: poe(); feito=True
            if c==59: col+=1
            if c==10: lin+=1; col=0; feito=False
        o+=ch
    assert lin==len(novos),(lin,len(novos)); return bytes(o)
def coluna(arq,b,base):
    s=b.decode('utf-8-sig'); R=list(csv.reader(io.StringIO(s,newline=''),delimiter=';')); cab=R[0]; e=cab.index('<English|standard>'); fo=fonte(base); usados=set()
    lat=[i for i,c in enumerate(cab) if re.match('<(German|Spanish|French|Italian|English)',c)]
    novos=['<Portuguese>']
    for i,x in enumerate(R[1:]):
        if len(x)<=e: raise SystemExit((arq,i,x))
        en=x[e]; pt=en
        if i in fo:
            t,v=fo[i]
            if t=='ref': a,k=v.split(':'); pt=PT[a][int(k)]
            else:
                assert x[0]==v,(arq,i,x[0],v)
                if i not in PT[base]: erros.append(f'{arq}:{i} sem traducao {v}')
                else: pt=PT[base][i]; usados.add(i)
            if '\n' in en: pt=pt.replace('\\n','\n')
            if cod(en)!=cod(pt): erros.append(f'{arq}:{i} codigos {cod(en)} x {cod(pt)}')
            f=FONTE.get(x[0],'system')
            if arq!='main.csv' or base!='launcher':
                falta={c for c in re.sub(r'<[^>]*>|\^[^^]*\^|\\n|%[0-9.]*[sd]','',pt) if ord(c) not in F[f]['M'] and c not in '\n*'}  # o * tambem falta no original
                if falta: erros.append(f'{arq}:{i} fonte {f} sem {falta}: {pt}')
            m=max(larg(x[k]) for k in lat if k<len(x)); w=larg(pt)
            if w>m: avisos.append((round(w/max(m,1),2),w,m,arq,x[0],pt[:110]))
        elif re.search('[A-Za-z]{2}',en): avisos.append((9,0,0,arq,x[0],'FORA DA LISTA: '+en[:80]))
        x.insert(e+1,pt); novos.append(pt)
    cab.insert(e+1,'<Portuguese>'); sob=set(PT[base])-usados
    if sob: erros.append(f'{arq} sobrando {sob}')
    n=insere(b,e,novos); assert list(csv.reader(io.StringIO(n.decode('utf-8-sig'),newline=''),delimiter=';'))==R; return n
def troca(b,a,n):
    assert b.count(a)==1,(a,b.count(a)); return b.replace(a,n)
def jogo():
    r=abre(rd(J+'ob.vromfs.bin')); assert abre(fecha(r))==r; D=dict(r); baixo={k.lower():k for k in D}
    assert not any(b'Portuguese' in x for x in D.values()),'o arquivo do jogo ja esta traduzido'
    for n in re.findall(r'file:t = "lang/(\w+)\.csv"',D['lang/localization.blk'].decode()):
        if n=='lang': continue
        k=baixo[f'lang/{n}.csv'.lower()]; D[k]=coluna(k,D[k],n.lower())
    x=D['lang/lang.csv'].rstrip()+'\r\n"langid/Portuguese";"Português"\r\n'.encode(); D['lang/lang.csv']=troca(x,'日本語'.encode(),'Japonês'.encode())
    x=D['lang/localization.blk']; D['lang/localization.blk']=x.replace(b'  lang:t = "English"',b'  lang:t = "English"\r\n  lang:t = "Portuguese"')
    k=b'{name = "Russian"'; D['scripts/langtable.nut']=troca(D['scripts/langtable.nut'],k,b'{name = "Portuguese", text = true,  vo = false },\r\n  {name = "Japanese", text = false,  vo = true },\r\n  '+k)
    return fecha([(n,D[n]) for n,_ in r])
def launcher():
    Z=zipfile.ZipFile(J+'launcher.dat'); I=Z.infolist(); D={i.filename:Z.read(i) for i in I}; n=lambda s:next(k for k in D if k.endswith(s)); assert not any(b'Portuguese' in x for k,x in D.items() if k!=n('main.html'))
    k=n('main.csv'); D[k]=coluna('main.csv',D[k],'launcher')
    k=n('localization.blk'); D[k]=troca(D[k],b'  lang:t = "English"',b'  lang:t = "English"\r\n  lang:t = "Portuguese"')
    k=n('main.html'); a='<option value="Italian">Italiano</option>'.encode(); D[k]=troca(D[k],a,'<option value="Portuguese">Português</option>\r\n      '.encode()+a)
    w=io.BytesIO()
    with zipfile.ZipFile(w,'w') as N:
        for i in I:
            q=zipfile.ZipInfo(i.filename,i.date_time); q.compress_type=i.compress_type; q.external_attr=i.external_attr; N.writestr(q,D[i.filename],compresslevel=9)
    return w.getvalue()
if __name__=='__main__':
    os.makedirs('saida/novo',exist_ok=True)
    for n,f in (('ob.vromfs.bin',jogo),('launcher.dat',launcher)):
        b=f(); open('saida/novo/'+n,'wb').write(b); print(n,len(b),sha(b))
    print('ERROS',len(erros)); print('\n'.join(erros)); print('AVISOS de largura (PT > maior idioma latino)')
    for a in sorted(avisos,reverse=True):
        if a[0]>=1.0 and a[2]<700: print(a)
