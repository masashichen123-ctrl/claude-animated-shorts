#!/bin/bash
# qs.sh <out.jpg> <step> <cols> parts... : contact sheet with true frame numbers from finished parts
o=$1; st=$2; c=$3; shift 3; d=$(mktemp -d /tmp/claude-0/qs.XXXX)
for p in "$@"; do a=$((10#$(basename $p | cut -c3-6))); ffmpeg -v error -i out/all/$p -vf "select='not(mod(n+$a,$st))',scale=270:480" -vsync 0 $d/$(printf %04d $a)_%03d.png & done; wait
python3 - $d $o $c $st <<'P'
import sys,glob,os
from PIL import Image,ImageDraw
d,o,c,st=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); F=sorted(glob.glob(d+'/*.png')); S=Image.new('RGB',(270*c,480*((len(F)+c-1)//c)))
for i,f in enumerate(F):
    a,k=os.path.basename(f)[:-4].split('_'); a=int(a); n=a+(-a)%st+(int(k)-1)*st; im=Image.open(f); ImageDraw.Draw(im).text((5,5),str(n),fill=(255,255,0),stroke_width=2,stroke_fill=(0,0,0),font_size=22); S.paste(im,(270*(i%c),480*(i//c)))
S.save(o,quality=85)
P
rm -rf $d
