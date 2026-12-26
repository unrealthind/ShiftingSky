from pathlib import Path
import numpy as np, gzip, csv
D=Path(__file__).resolve().parent
with gzip.open(D/'data/bright/xhip.tsv.gz','rt') as f:
 lines=[l for l in f if l.strip() and not l.startswith('#')]
bright=list(csv.DictReader([lines[0]]+lines[3:],delimiter='\t'))
with open(D/'data/gaia/gaia_dr3.csv') as f: gaia=list(csv.DictReader(f))
def convert(rows,keys,year):
 ra,de,pl,ma,md,rv,mag,color=np.array([[float(r[k].strip() or 'nan') for k in keys.split()] for r in rows]).T
 a,b=np.radians([ra,de]); c,s=np.cos(a),np.sin(a); h,j=np.cos(b),np.sin(b)
 u=np.c_[h*c,h*s,j]; east=np.c_[-s,c,0*s]; north=np.c_[-j*c,-j*s,h]
 d=1000/pl; v=(u*rv[:,None]*1.022712165+(east*ma[:,None]+north*md[:,None])*d[:,None]*np.pi/648)*1.0
 assert np.allclose((v*u).sum(axis=1),rv*1.022712165)
 return d[:,None]*u+v*((2016-year)/1e6),v,mag,np.nan_to_num(color,nan=.6)
bright=[r for r in bright if r['RV'].strip() and float(r['Plx'])>0]
gaia=[r for r in gaia if float(r['parallax'])>10*float(r['parallax_error'])]
x=convert(bright,'RAJ2000 DEJ2000 Plx pmRA pmDE RV Vmag B-V',1991.25)
g=convert(gaia,'ra dec parallax pmra pmdec radial_velocity phot_g_mean_mag bp_rp',2016)
def unit(p):return p/np.sqrt(np.einsum("ij,ij->i",p,p))[:,None]
u=unit(x[0]); w=unit(g[0]); mask=np.concatenate([(chunk@u.T).max(axis=1)<np.cos(np.radians(5/3600)) for chunk in np.array_split(w,80)])
print('XHIP, Gaia retained, proximity rejects',len(u),mask.sum(),(~mask).sum(),flush=True)
p,v,m,ci=[np.concatenate([a,b[mask]]) for a,b in zip(x,g)]
ci[len(u):]*=.75
assert np.isfinite(p+v).all() and np.isfinite(m).all()
import base64
tracks=np.column_stack((p,v,m,ci)).astype('<f4')
print(tracks.shape)
(D/'viewer/tracks.txt').write_text(base64.b64encode(tracks.tobytes()).decode())
