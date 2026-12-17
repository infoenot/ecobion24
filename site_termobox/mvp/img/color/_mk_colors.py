from PIL import Image, ImageDraw, ImageFilter
import numpy as np, colorsys
im=Image.open('src.png').convert('RGB'); W,H=im.size
def ly(x,a,b):  # linear interp of y over (x1,y1),(x2,y2)
    (x1,y1),(x2,y2)=a,b; return y1+(y2-y1)*(x-x1)/(x2-x1)
P=[]
# beams
P.append([(133,0),(476,0),(490,86),(476,104),(133,33)])
P.append([(133,0),(230,0)])  # dummy
P=[[(133,max(0,ly(133,(230,20),(450,81)))),(490,86),(490,112),(133,ly(133,(230,55),(450,105)))],
   [(476,86),(530,80),(640,52),(720,35),(850,4),(850,40),(720,67),(640,80),(530,109),(476,112)]]
# verticals
P+= [[(255,58),(287,62),(287,414),(271,410),(255,404)],
     [(476,90),(504,90),(504,472),(476,472)],
     [(660,58),(691,52),(691,498),(660,498)],
     [(842,20),(850,18),(850,512),(842,512)],
     [(129,30),(136,30),(136,366),(129,366)]]
# rigels
P+= [[(135,359),(255,359),(255,371),(135,371)],
     [(287,352),(476,352),(476,364),(287,364)],
     [(504,352),(660,352),(660,365),(504,365)],
     [(691,358),(842,358),(842,372),(691,372)]]
# sills
P+= [[(357,470),(476,456),(476,470),(357,480)],
     [(504,455),(595,466),(660,475),(660,495),(595,482),(504,469)],
     [(691,478),(842,495),(842,511),(691,491)]]
m=Image.new('L',(W,H),0); d=ImageDraw.Draw(m)
for p in P: d.polygon(p,fill=255)
a=np.asarray(im).astype(float)/255
r,g,b=a[...,0],a[...,1],a[...,2]
mx=a.max(-1); mn=a.min(-1); v=mx; s=np.where(mx>0,(mx-mn)/np.maximum(mx,1e-6),0)
# hue
hh=np.zeros_like(mx); dd=np.maximum(mx-mn,1e-6)
hh=np.where(mx==r,((g-b)/dd)%6,np.where(mx==g,(b-r)/dd+2,(r-g)/dd+4))*60
occ=((hh>37)&((v<0.8)|(hh>48)))|(s<0.30)|(v<0.22)
occ2=np.zeros_like(occ)
for x0,x1,y0,y1 in [(255,287,140,330)]:
    for x in range(x0,x1):
        col=a[:,x]; ok=~occ[:,x]
        for y in range(y0,y1):
            lo,hi=max(y0,y-45),min(y1,y+45)
            sel=ok[lo:hi]
            if sel.sum()<10: occ2[y,x]=True; continue
            med=np.median(col[lo:hi][sel],0)
            occ2[y,x]=np.abs(col[y]-med).sum()>0.30
occ=occ|occ2
mk=np.asarray(m).astype(float)/255*(~occ)
mm=Image.fromarray((mk*255).astype('uint8')).filter(ImageFilter.MedianFilter(3)).filter(ImageFilter.GaussianBlur(0.7))
mm.save('mask.png')
M=np.asarray(mm).astype(float)[...,None]/255
lum=0.299*r+0.587*g+0.114*b
fl=lum[np.asarray(m)>0]; ref=np.median(fl)
sh=(lum/ref)  # shading
COL={'white':(232,231,227),'light':(196,197,195),'graphite':(74,77,82),'black':(32,32,34),'bronze':(120,96,72)}
Image.fromarray((a*255).astype('uint8')).save('c_oak.webp',quality=86)
for k,c in COL.items():
    c=np.array(c)/255
    shk = 1+(sh-1)*(0.55 if k in('white','light') else 0.9)
    out=np.clip(c*shk[...,None],0,1)
    if k in('graphite','black','bronze'):
        out=np.clip(out+ (sh[...,None]>1.25)*(sh[...,None]-1.25)*0.15,0,1)
    res=a*(1-M)+out*M
    Image.fromarray((res*255).astype('uint8')).save(f'c_{k}.webp',quality=86)
# preview
ims=[Image.open(f'c_{k}.webp') for k in ['oak','white','light','graphite','black','bronze']]
sheet=Image.new('RGB',(900*3,600*2))
for i,x in enumerate(ims): sheet.paste(x,((i%3)*900,(i//3)*600))
sheet.resize((1350,600)).save('sheet.png')
