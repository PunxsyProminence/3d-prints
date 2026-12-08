import sys,os,numpy as np,trimesh,itertools,json
solid=trimesh.load(sys.argv[1]); P=float(sys.argv[2]); s_arm=float(sys.argv[3]); Rmin=float(sys.argv[4]); N=int(sys.argv[5]); out=sys.argv[6] if len(sys.argv)>6 else None
NCH=int(os.environ.get("NCH","1")); C=128; R0=C-25.9/2-float(os.environ.get("EDGE","1.5"))
links=[]; owner=[]
for c in range(NCH):
    th=np.linspace(0,8*np.pi,80000); r=R0-s_arm*NCH*th/(2*np.pi); a=th+2*np.pi*c/NCH
    xy=np.c_[C+r*np.cos(a),C+r*np.sin(a)]; d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(xy,axis=0),axis=1))]
    for i in range(N):
        k=np.searchsorted(d,i*P)
        if r[k]<Rmin: break
        t=np.arctan2(*(xy[min(k+1,len(xy)-1)]-xy[k])[::-1])
        m=solid.copy(); m.apply_transform(trimesh.transformations.rotation_matrix(np.radians(45 if i%2==0 else -45),[0,1,0]))
        m.apply_transform(trimesh.transformations.rotation_matrix(t-np.pi/2,[0,0,1])); m.apply_translation([xy[k][0],xy[k][1],-m.bounds[0][2]]); links.append(m); owner.append(c)
mind=99;worst=None
for i,j in itertools.combinations(range(len(links)),2):
    a,b=links[i],links[j]
    if np.any(a.bounds[0]-3>b.bounds[1]) or np.any(b.bounds[0]-3>a.bounds[1]): continue
    q,_=trimesh.sample.sample_surface_even(b,4000); g=-trimesh.proximity.ProximityQuery(a).signed_distance(q).max()
    if g<mind: mind,worst=g,(i,j)
allm=trimesh.util.concatenate(links)
print(json.dumps(dict(chains=NCH,pitch=P,arm=s_arm,per_chain=[owner.count(c) for c in range(NCH)],min_gap=round(mind,2),worst=worst,bounds=allm.bounds.round(1).tolist())))
if out: allm.export(out)
