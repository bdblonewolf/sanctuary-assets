import sys; sys.path.insert(0,'/workspace/sanctuary-assets/characters_art/anim_v2/tools')
from rt import *
A='/workspace/sanctuary-assets/characters_art/'
ORIG=A+'anim_v2/clips_female_medium_hourglass_a.glb'
b=Body(ORIG,'f',A+'bodies/female_medium_hourglass_a.glb')
def load(c):
    ts,Q,T,tr=b.sk.clip(c); return ts,Q,T[:,b.i('Hips')]
