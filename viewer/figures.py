from pathlib import Path
import csv,gzip,json,numpy as np,base64
P=Path(__file__).resolve().parent
with gzip.open(P.parent/'data/bright/xhip.tsv.gz','rt') as f:lines=[l for l in f if l.strip() and not l.startswith('#')]
rows=[r for r in csv.DictReader([lines[0]]+lines[3:],delimiter='\t') if r['RV'].strip() and float(r['Plx'])>0]
index={int(r['HIP']):i for i,r in enumerate(rows)}
a=np.frombuffer(base64.b64decode((P/'tracks.txt').read_text()),'<f4').reshape(-1,8)[:len(rows),:3].astype(float);a/=np.linalg.norm(a,axis=1)[:,None]
source=json.loads((P/'modern.json').read_text());data={c['common_name']['native']:c['lines'] for c in source['constellations']};data['Big Dipper']=next(c['lines'] for c in source['asterisms'] if 'Big Dipper' in str(c));out={};missing=set()
for name,paths in sorted(data.items()):
 pairs=[]
 for path in paths:
  for i,j in zip(path,path[1:]):
   if i in index and j in index:pairs.append([index[i],index[j]])
   else:missing.update({i,j}-index.keys())
 if not pairs:print('empty',name);continue
 ids=np.unique(pairs);x,y,z=a[ids].mean(0);ra=np.degrees(np.arctan2(y,x))%360;dec=np.degrees(np.arctan2(z,np.hypot(x,y)))
 out[name]=[round(ra,3),round(dec,3),pairs]
print(len(out),len(missing),missing, out['Orion']);(P/'figures.json').write_text(json.dumps(out))
