import sys,numpy as np,trimesh
solid=trimesh.load(sys.argv[1])
def put(tilt,cx,cy,th):
    m=solid.copy(); m.apply_transform(trimesh.transformations.rotation_matrix(np.radians(tilt),[0,1,0]))
    m.apply_transform(trimesh.transformations.rotation_matrix(th,[0,0,1])); m.apply_translation([cx,cy,0]); return m
A=put(45,0,0,0); pq=trimesh.proximity.ProximityQuery(A)
print('pitch  ' + ' '.join('%5d'%f for f in range(0,100,10)))
for p in (31,34,37,40,42):
    row=[]
    for f in range(0,100,10):
        ph=np.radians(f); j=np.array([0,p/2]); c=j+p/2*np.array([-np.sin(ph),np.cos(ph)])
        B=put(-45,c[0],c[1],ph); q,_=trimesh.sample.sample_surface_even(B,5000)
        row.append(-pq.signed_distance(q).max())
    print('%5.0f  '%p+' '.join('%5.1f'%g for g in row))
