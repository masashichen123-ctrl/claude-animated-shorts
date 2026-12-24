#!/bin/bash
# sheet.sh <prefix> <out.jpg> <cols> frames... : contact sheet with frame numbers
p=$1; o=$2; c=$3; shift 3
python3 - "$p" "$o" "$c" "$@" <<'P'
import sys
from PIL import Image, ImageDraw
p,o,c=sys.argv[1],sys.argv[2],int(sys.argv[3]); fs=sys.argv[4:]
W,H=405,720; n=len(fs); S=Image.new("RGB",(W*c,H*((n+c-1)//c)))
for i,f in enumerate(fs):
    im=Image.open(f"{p}{f}.jpg").resize((W,H)); ImageDraw.Draw(im).text((8,8),f,fill=(255,255,0),stroke_width=3,stroke_fill=(0,0,0),font_size=30); S.paste(im,(W*(i%c),H*(i//c)))
S.save(o,quality=88)
P
