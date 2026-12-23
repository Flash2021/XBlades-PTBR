"""Extrai ob.vromfs.bin (Dagor): VRFS PC, tamanho, tamanho zlib, dados. Uso: vromfs.py <arquivo> <pasta>"""
import sys,os,zlib,struct
def abre(d):
    b=zlib.decompress(d[16:]) if d[:4]==b'VRFS' else d
    on,n,od,_=struct.unpack_from('<4I',b,0); r=[]
    for i in range(n):
        p=struct.unpack_from('<I',b,on+4*i)[0]; o,t=struct.unpack_from('<II',b,od+8*i)
        r.append((b[p:b.index(b'\0',p)].decode('latin1'),b[o:o+t]))
    return r
def fecha(r):
    n=len(r); nomes=b''; po=[]; base=(16+4*n+15)//16*16
    for a,_ in r: po.append(base+len(nomes)); nomes+=a.encode('latin1')+b'\0'
    od=(base+len(nomes)+15)//16*16; q=(od+8*n+15)//16*16; tab=b''; dados=bytearray()
    for _,x in r:
        tab+=struct.pack('<II',q+len(dados),len(x)); dados+=x; dados+=bytes(-len(dados)%16)
    b=struct.pack('<4I',16,n,od,n)+struct.pack(f'<{n}I',*po); b=b.ljust(base,b'\0')+nomes; b=b.ljust(od,b'\0')+tab; b=b.ljust(q,b'\0')+bytes(dados)
    z=zlib.compress(b,9); return b'VRFS\0\0PC'+struct.pack('<II',len(b),len(z))+z
if __name__=='__main__':
    for n,x in abre(open(sys.argv[1],'rb').read()):
        c=os.path.join(sys.argv[2],n); os.makedirs(os.path.dirname(c) or '.',exist_ok=True); open(c,'wb').write(x)
