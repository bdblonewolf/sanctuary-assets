from lib import *
SEAT_UP_Y=SEAT+b.thigh_r         # UpLeg joint height for 0.45 m seat (same rule as original seat_fix)
CLIPS=['sit','sit_talk','sleep','sit_down','stand_up','sit_to_sleep','sleep_to_sit']
# ---- design constants (metres, glTF space: +Y up, +Z forward, Left = +X)
KNEE_X=0.100      # knee centre offset from pelvis centre line
ANKLE_X=0.112
KNEE_Y=0.492
HAND_T=0.45       # hand position along hip->knee line
HAND_UP=0.038     # wrist above thigh top surface
HAND_X_IN=0.0     # extra inward shift
TOE_OUT_DEG=6.0
def lerp(a,b_,w): return a+(b_-a)*w.reshape((-1,)+(1,)*(a.ndim-1))
def slerp_pf(Ra,Rb,w):
    n=len(w)
    if Ra.single: Ra=R.from_quat(np.repeat(Ra.as_quat().reshape(1,4),n,0))
    if Rb.single: Rb=R.from_quat(np.repeat(Rb.as_quat().reshape(1,4),n,0))
    out=[]
    for k in range(len(w)):
        out.append(Slerp([0,1],R.from_quat([Ra.as_quat()[k],Rb.as_quat()[k]]))(float(w[k])).as_quat() if w[k]>0 else Ra.as_quat()[k])
    return R.from_quat(np.array(out))
def place(L,h,u,l,e,Kn,An,endR,w=None):
    GQ,GP=fk(b,L,h)
    r1=minrot(GP[:,l]-GP[:,u],Kn-GP[:,u]); Gu=r1*Rq(GQ[:,u])
    lg=Gu*Rq(L[:,l]); dl=lg.apply(b.sk.T[e]); r2=minrot(dl,An-Kn); Gl=r2*lg
    L2=L.copy(); pu=b.sk.par[u]
    L2[:,u]=(Rq(GQ[:,pu]).inv()*Gu).as_quat(); L2[:,l]=(Gu.inv()*Gl).as_quat(); L2[:,e]=(Gl.inv()*endR).as_quat()
    return L2
NEUTRAL=['Hips','Spine','Spine1','Spine2','Neck','Head','LeftShoulder','RightShoulder']
_sit=load('sit')
Lsm={n:R.from_quat(_sit[1][:,b.i(n)]).mean() for n in NEUTRAL}
_GQ,_GP=fk(b,_sit[1],_sit[2])
_off=(b.GPr[b.i('LeftUpLeg'),1]+b.GPr[b.i('RightUpLeg'),1])/2-b.GPr[b.i('Hips'),1]
HIPS_DY=(SEAT_UP_Y-_off)-_sit[2][:,1].mean()

def palm_basis(side):
    hnd=b.i(side+'Hand'); fr=b.dir[b.sk.names[hnd]]; fr=fr/np.linalg.norm(fr)
    idx=b.GPr[b.i(side+'HandIndex1')]-b.GPr[b.i(side+'HandPinky1')]
    n=np.cross(fr,idx); n=n/np.linalg.norm(n)
    if side=='Right': n=-n
    n=n-fr*np.dot(n,fr); n/=np.linalg.norm(n)
    return fr,n

def fem(L,h,params=None):
    L0=L.copy(); h0=h.copy(); L=L.copy(); h=h.copy(); F=len(L)
    hy=h[:,1]
    w=smooth((0.82-hy)/(0.82-0.60))
    # 1) pelvis/torso/head neutral + original motion delta (seated frame)
    for n in NEUTRAL:
        j=b.i(n); cur=R.from_quat(L[:,j])
        new=Rq(b.sk.Q[j])*(Lsm[n].inv()*cur)
        L[:,j]=slerp_pf(cur,new,w).as_quat()
    h[:,1]+=HIPS_DY*w
    # 2) legs: grounded ankle target + 2-bone IK (knee hint blends from original to design)
    GQ0,GP0=fk(b,L0,h0)
    GQ,GP=fk(b,L,h); cx=(GP[:,b.i('LeftUpLeg'),0]+GP[:,b.i('RightUpLeg'),0])/2
    l1=np.linalg.norm(b.GPr[b.i('LeftLeg')]-b.GPr[b.i('LeftUpLeg')]); l2=np.linalg.norm(b.GPr[b.i('LeftFoot')]-b.GPr[b.i('LeftLeg')])
    for side,s in (('Left',1),('Right',-1)):
        u,l,e=b.i(side+'UpLeg'),b.i(side+'Leg'),b.i(side+'Foot')
        GQ,GP=fk(b,L,h); H=GP[:,u]; Kc=GP[:,l]
        kx=cx+s*KNEE_X-H[:,0]; ky=KNEE_Y-H[:,1]
        kz=np.sqrt(np.maximum(l1**2-kx**2-ky**2,1e-6))
        Kd=H+np.stack([kx,ky,kz],1)
        ax=cx+s*ANKLE_X-Kd[:,0]; ay=b.GPr[e][1]-Kd[:,1]
        az=-np.sqrt(np.maximum(l2**2-ax**2-ay**2,1e-6))
        Ad=Kd+np.stack([ax,ay,az],1)
        A0=GP0[:,e]
        At=lerp(A0,Ad,w); At[:,1]=lerp(A0[:,1:2],Ad[:,1:2],w)[:,0]
        Khint=lerp(Kc,Kd,w)
        d=At-H; dl_=np.linalg.norm(d,axis=1,keepdims=True); dn=d/dl_
        dl_=np.clip(dl_,abs(l1-l2)+1e-3,(l1+l2)*0.999)
        aa=(l1*l1-l2*l2+dl_**2)/(2*dl_); hh=np.sqrt(np.maximum(l1*l1-aa*aa,0))
        pole=Khint-H; pole=pole-np.sum(pole*dn,1,keepdims=True)*dn; pole/=np.maximum(np.linalg.norm(pole,axis=1,keepdims=True),1e-9)
        Kt=H+dn*aa+pole*hh; At=H+dn*dl_
        Gd=R.from_euler('y',s*TOE_OUT_DEG,degrees=True)*Rq(b.GQr[e])
        Ge=slerp_pf(Rq(GQ0[:,e]),Gd,w)
        L=place(L,h,u,l,e,Kt,At,Ge)
    # 3) arms -> hands on thighs
    for side,s in (('Left',1),('Right',-1)):
        GQ,GP=fk(b,L,h)
        u,l,e=b.i(side+'Arm'),b.i(side+'ForeArm'),b.i(side+'Hand')
        Hh=GP[:,b.i(side+'UpLeg')]; Kk=GP[:,b.i(side+'Leg')]
        dthigh=(Kk-Hh); dthigh/=np.linalg.norm(dthigh,axis=1,keepdims=True)
        ctr=Hh+(Kk-Hh)*HAND_T
        P_d=ctr+np.array([0,b.thigh_r+HAND_UP,0])+np.array([-s*HAND_X_IN,0,0])
        # orientation: fingers along thigh (yawed slightly inward), palm down
        fr,nr=palm_basis(side)
        df=dthigh.copy(); yaw=R.from_euler('y',-s*8,degrees=True); df=yaw.apply(df)
        nd=np.array([0,-1.0,0])-df*(df@np.array([0,-1.0,0]))[:,None]; nd/=np.linalg.norm(nd,axis=1,keepdims=True)
        rest=np.stack([fr,nr,np.cross(fr,nr)],1)            # (3,3) columns? rows = vectors
        Mr=np.stack([fr,nr,np.cross(fr,nr)],0).T            # columns
        Rch=[]
        for k in range(len(w)):
            Md=np.stack([df[k],nd[k],np.cross(df[k],nd[k])],0).T
            Rch.append(Md@Mr.T)
        Rd=R.from_matrix(np.array(Rch))*Rq(b.GQr[e])
        Rt=slerp_pf(Rq(GQ[:,e]),Rd,w)
        Pt=lerp(GP[:,e],P_d,w)
        S=GP[:,u]; d=Pt-S; dl_=np.linalg.norm(d,axis=1,keepdims=True); dn=d/dl_
        a1=np.linalg.norm(b.GPr[l]-b.GPr[u]); a2=np.linalg.norm(b.GPr[e]-b.GPr[l])
        dl_=np.clip(dl_,abs(a1-a2)+1e-3,(a1+a2)*0.995)
        aa=(a1*a1-a2*a2+dl_**2)/(2*dl_); hh=np.sqrt(np.maximum(a1*a1-aa*aa,0))
        pole=np.array([s*0.55,-0.45,-0.7]); pole=pole-(pole@dn.T).T*dn if False else pole[None]-np.sum(pole[None]*dn,1,keepdims=True)*dn
        pole/=np.linalg.norm(pole,axis=1,keepdims=True)
        Kn=S+dn*aa+pole*hh; An=S+dn*dl_
        # blend toward the original elbow/hand by w (so transitions stay smooth)
        Kc=GP[:,l]; Kn=lerp(Kc,Kn,w); v=Kn-S; Kn=S+v/np.linalg.norm(v,axis=1,keepdims=True)*a1
        An=lerp(GP[:,e],An,w); v=An-Kn; An=Kn+v/np.linalg.norm(v,axis=1,keepdims=True)*a2
        L=place(L,h,u,l,e,Kn,An,Rt)
    return L,h,w
