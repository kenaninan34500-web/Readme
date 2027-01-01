#!/bin/bash
# bash recuperer.sh [dossier] : telecharge avatars et animations listes dans avatars.txt et animations.txt (Microsoft Rocketbox, MIT). Relancable.
set -e
M=$(cd "$(dirname "$0")"; pwd); D=${1:-$HOME/rb}; mkdir -p $D/av $D/an
[ -d $D/r/.git ] || git clone -q --filter=blob:none --no-checkout --depth 1 https://github.com/microsoft/Microsoft-Rocketbox.git $D/r
cd $D/r; git ls-tree -r HEAD --name-only > $D/files.txt
P=""
for a in $(cat $M/avatars.txt); do [ -s $D/av/$a/ok ] || P="$P $(grep -E "^Assets/Avatars/.*/$a/(Export/${a}_facial.fbx|Textures/.*_(color|normal)\.tga)$" $D/files.txt)"; done
for a in $(cat $M/animations.txt); do [ -s $D/an/$a.fbx ] || P="$P $(grep -E "/all_animations_max_motextr_(static|xy)/$a\.max\.fbx$" $D/files.txt)"; done
if [ -n "${P// /}" ]; then git sparse-checkout set --no-cone $(for p in $P; do echo /$p; done) >/dev/null 2>&1; git checkout -q; fi
python3 - $D $M <<'P'
import sys,os,glob,shutil
from PIL import Image
D,M=sys.argv[1:]
for a in open(M+'/avatars.txt').read().split():
    o=f'{D}/av/{a}'
    if os.path.exists(o+'/ok'):continue
    s=glob.glob(f'{D}/r/Assets/Avatars/*/{a}')[0];os.makedirs(o,exist_ok=True)
    shutil.copy(f'{s}/Export/{a}_facial.fbx',o+'/m.fbx')
    for t in glob.glob(s+'/Textures/*.tga'):
        n=os.path.basename(t)[:-4].lower();k='_'.join(n.split('_')[1:]);im=Image.open(t)
        im.thumbnail((2048,2048) if 'head' in k else (1024,1024))
        im.save(f'{o}/{k}.png')
    open(o+'/ok','w').write('1');print(a,sorted(os.listdir(o)))
for a in open(M+'/animations.txt').read().split():
    if not os.path.exists(f'{D}/an/{a}.fbx'):
        g=glob.glob(f'{D}/r/Assets/Animations/**/all_animations_max_motextr_*/{a}.max.fbx',recursive=True);g.sort();shutil.copy(g[0],f'{D}/an/{a}.fbx')
print('avatars prets')
P
