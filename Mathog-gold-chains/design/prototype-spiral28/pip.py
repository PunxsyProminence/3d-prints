import sys,re,numpy as np,trimesh,manifold3d as mf
s=open(sys.argv[1],encoding='utf-8').read()
V=np.array(re.findall(r'<vertex x="([^"]+)" y="([^"]+)" z="([^"]+)"',s),float)
F=np.array(re.findall(r'<triangle v1="(\d+)" v2="(\d+)" v3="(\d+)"',s),int)
link=trimesh.Trimesh(V,F,process=True)
def M(t): return mf.Manifold(mf.Mesh(vert_properties=np.asarray(t.vertices,np.float32),tri_verts=np.asarray(t.faces,np.uint32)))
def T(m): g=m.to_mesh(); return trimesh.Trimesh(g.vert_properties[:,:3],g.tri_verts,process=True)
# solid link: mirror the uncut -x half
half=M(link)^mf.Manifold.cube([40,80,20],True).translate([-20,0,0])
solid=T(half+half.mirror([1,0,0]))
print('solid link',solid.extents.round(3),'vol',round(solid.volume,1),'watertight',solid.is_watertight,'bodies',len(solid.split()))
solid.export(sys.argv[2])
def place(m,ang,y):
    R=trimesh.transformations.rotation_matrix(np.radians(ang),[0,1,0]); t=m.copy(); t.apply_transform(R); t.apply_translation([0,y,0]); return t
pts,_=trimesh.sample.sample_surface_even(solid,20000)
def gap(p):
    a=place(solid,45,0); b=place(solid,-45,p); c=place(solid,45,2*p)
    pq=trimesh.proximity.ProximityQuery(a)
    pb=trimesh.transform_points(pts,np.eye(4)); 
    bpts,_=trimesh.sample.sample_surface_even(b,15000); cpts,_=trimesh.sample.sample_surface_even(c,15000)
    dab=pq.signed_distance(bpts)  # positive = inside a
    dac=pq.signed_distance(cpts)
    return -dab.max(), -dac.max()
for p in (28,29,30,31,32,34,38,42):
    print('pitch',p,'gap A-B %.2f  A-C %.2f'%gap(p))
a=place(solid,45,0); print('tilted height',round(a.extents[2],2),'footprint x',round(a.extents[0],2))
