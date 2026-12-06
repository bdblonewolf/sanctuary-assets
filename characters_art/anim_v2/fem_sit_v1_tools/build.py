from fem import *
import pygltflib,sys,os,json
OUT=sys.argv[1] if len(sys.argv)>1 else 'clips_female_medium_hourglass_a_fem_sit_v1.glb'
g=pygltflib.GLTF2().load(ORIG); blob=bytearray(g.binary_blob())
names=[n.name for n in g.nodes]
def accdata(i):
    a=g.accessors[i]; bv=g.bufferViews[a.bufferView]; return a,bv
stats={}
for an in g.animations:
    if an.name not in CLIPS: continue
    ts,Q,h=load(an.name)
    L,h2,w=fem(Q,h)
    # key times must match original
    ch0=an.channels[0]; ti=acc(g,an.samplers[ch0.sampler].input)[:,0]
    assert len(ti)==len(ts) and np.abs(ti-ts).max()<1e-4,(an.name,len(ti),len(ts),np.abs(ti-ts).max())
    # sign continuity per joint
    for j in range(L.shape[1]):
        for k in range(1,len(L)):
            if np.dot(L[k,j],L[k-1,j])<0: L[k,j]=-L[k,j]
    for ch in an.channels:
        smp=an.samplers[ch.sampler]; a,bv=accdata(smp.output)
        nm=g.nodes[ch.target.node].name
        if ch.target.path=='rotation':
            arr=L[:,b.sk.idx[nm]]
        else: arr=h2
        arr=np.ascontiguousarray(arr,dtype=np.float32)
        off=(bv.byteOffset or 0)+(a.byteOffset or 0)
        assert arr.nbytes==a.count*(4 if ch.target.path=='rotation' else 3)*4,(an.name,nm)
        blob[off:off+arr.nbytes]=arr.tobytes()
    stats[an.name]=dict(frames=len(ts),dur=float(ts[-1]))
g.set_binary_blob(bytes(blob))
g.asset=pygltflib.Asset(version='2.0',generator='sanctuary anim_v2 fem_sit_v1 (numpy edit of clips_female_medium_hourglass_a.glb)')
g.save_binary(OUT)
print(OUT,os.path.getsize(OUT)); print(json.dumps(stats))
