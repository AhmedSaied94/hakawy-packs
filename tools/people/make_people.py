# Writes people as .person files: packs/README explains the format.
import sys,pickle,struct,gzip,subprocess,os,re
from concurrent.futures import ThreadPoolExecutor
raw,specs,out,keys,fine,light=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4].split(','),sys.argv[5],sys.argv[6]
m,r=pickle.load(open(raw,'rb')); S=os.path.dirname(os.path.abspath(raw)); os.makedirs(out,exist_ok=True)
BONES=['root','spine','head','pup','lid','brow','jaw','aL','fL','aR','fR','tL','sL','tR','sR']
text=open(specs).read()
def height(k):
    line=re.search(r'^\s*%s: \{(.*)\}'%k,text,re.M).group(1); h=re.search(r'\bh: ([\d.]+)',line); return float(h.group(1)) if h else 1.0
def one(k):
    e=m[k]; n,i,o=e['n'],e['i'],e['a']; block=r[o:o+n*18]; io=o+n*18; p=0; idx=[]
    for q in range(i):
        p=(p+(r[io+q]|r[io+i+q]<<8|r[io+2*i+q]<<16|r[io+3*i+q]<<24))&0xffffffff; idx.append(p)
    assert max(idx)<n
    a,b=f'{S}/{k}.in',f'{S}/{k}.slim'; open(a,'wb').write(struct.pack('<II',n,i)+block+struct.pack(f'<{i}I',*idx))
    said=subprocess.run([os.path.join(os.path.dirname(os.path.abspath(__file__)),'slim'),a,b,fine,'.35',light],capture_output=True,text=True,check=True).stdout.strip()
    d=open(b,'rb').read(); n,fi,ln,li=struct.unpack('<4I',d[:16]); i=li+fi; idx=struct.unpack(f'<{i}I',d[16+n*18:]); os.remove(a); os.remove(b); assert n<65536; idx=[x for q in range(0,i,3) for x in (idx[q],idx[q+2],idx[q+1])]
    joints=[x for bone in BONES for x in e['J'][bone]]
    body=b'HKP1'+struct.pack('<4If',ln,li,n,fi,height(k))+struct.pack('<45f',*joints)+d[16:16+n*18]+struct.pack(f'<{i}H',*idx)
    z=gzip.compress(body,9,mtime=0); open(f'{out}/{k}.person','wb').write(z); return f'{k}: {said}, {len(z)//1024} KB'
with ThreadPoolExecutor(6) as pool:
    for line in pool.map(one,keys): print(line)
