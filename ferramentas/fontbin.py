"""Leitor de gui/fonts.*.bin (Dagor DFB v3)."""
import struct
def le(d):
    assert d[:4]==b'DFB\3'; n=struct.unpack_from('<I',d,4)[0]; p=8; F=[]
    for _ in range(n):
        tam=struct.unpack_from('<I',d,p)[0]; b=p+4
        og,ng,op,np_,ot,nt=struct.unpack_from('<6I',d,b); met=struct.unpack_from('<8b',d,b+24)
        on=struct.unpack_from('<I',d,b+0x220)[0]; nome=d[b+on:d.index(b'\0',b+on)].decode()
        G=[struct.unpack_from('<4f4b4B',d,b+og+24*i) for i in range(ng)]
        M={}
        for pg in range(np_):
            o,ini,c=struct.unpack_from('<IHH',d,b+op+8*pg)
            if o!=0xffffffff:
                for k in range(c):
                    g=struct.unpack_from('<H',d,b+o+2*k)[0]
                    if g: M[pg*256+ini+k]=g
        F.append(dict(nome=nome,p=p,b=b,tam=tam,og=og,ng=ng,op=op,np=np_,ot=ot,nt=nt,met=met,G=G,M=M,tex=struct.unpack_from(f'<{nt*2}I',d,b+ot))); p=b+tam
    return F,p
if __name__=='__main__':
    PT='ãõáéíóúâêôàçüÃÕÁÉÍÓÚÂÊÔÀÇ–—…“”‘’ºª«»'
    import sys
    for r in sys.argv[1:]:
        d=open(f'teste/X-Blades/gui/fonts.{r}.bin','rb').read(); F,p=le(d); print('==',r,len(d),'fim blocos',hex(p),d[p:p+48].hex(' ',4))
        for f in F: print(f['nome'],'glifos',f['ng'],'met',f['met'],'tex',f['tex'],'texset',{g[9] for g in f['G']},{g[10:] for g in f['G']},'FALTA:',''.join(c for c in PT if ord(c) not in f['M']),'| A' ,f['G'][f['M'].get(65,0)])
