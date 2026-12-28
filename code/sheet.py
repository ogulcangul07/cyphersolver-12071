import sys,os
from PIL import Image,ImageDraw,ImageFont
src,out,a,b=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
fr=[n for n in range(a,b+1) if os.path.exists(f"{src}/{n:04d}.jpg")]
W=420;cols=4
ths=[]
for n in fr:
    im=Image.open(f"{src}/{n:04d}.jpg").convert('L');im.thumbnail((W,W*2));ths.append((n,im))
H=max(t.size[1] for _,t in ths)+30;rows=(len(ths)+cols-1)//cols
S=Image.new('L',(cols*W,rows*H),255);d=ImageDraw.Draw(S)
try:f=ImageFont.truetype("arial.ttf",24)
except:f=None
for i,(n,t) in enumerate(ths):
    x,y=(i%cols)*W,(i//cols)*H;S.paste(t,(x,y+30));d.text((x+5,y+2),f"{n:04d}",fill=0,font=f)
S.save(out);print(out,S.size)
