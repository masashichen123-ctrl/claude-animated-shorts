import sys
from PIL import Image, ImageDraw
out,W,cols=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); fs=sys.argv[4:]
H=W*16//9; s=Image.new("RGB",(W*min(cols,len(fs)),H*((len(fs)+cols-1)//cols)))
for k,p in enumerate(fs):
    im=Image.open(p).convert("RGB").resize((W,H),Image.LANCZOS); ImageDraw.Draw(im).text((4,4),p.split("/")[-1][1:6],fill="yellow",stroke_width=2,stroke_fill="black"); s.paste(im,((k%cols)*W,(k//cols)*H))
s.save(out,quality=88)
