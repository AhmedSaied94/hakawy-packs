import sys,re,json,base64,zlib,pickle
t=open(sys.argv[1]).read()
i=t.index('PEOPLE={m:')+len('PEOPLE={m:')
m,end=json.JSONDecoder().raw_decode(t[i:])
z=re.match(r',z:"([^"]+)"',t[i+end:]).group(1)
r=zlib.decompress(base64.b64decode(z),-15)
pickle.dump((m,r),open(sys.argv[2],'wb'))
print(len(m),'people, raw MB',round(len(r)/1e6,1))
for k,e in m.items(): print(k,e['n'],e['i']//3,sorted(set(e)-{'a','n','i','J','sx'}))
