import numpy as np, sys
from PIL import Image, ImageFilter
src='/home/user/jasminelim99/jasmine-ai-solutions/assets/images/founder-original.jpg'
X0,Y0,X1,Y1=400,1020,920,1600
im=np.asarray(Image.open(src).convert('RGB').crop((X0,Y0,X1,Y1))).astype(float)
H,W,_=im.shape
yy,xx=np.mgrid[0:H,0:W]/np.array([H,W])[:,None,None]
# background samples: top band + left/right strips (above the shoulders)
s=np.zeros((H,W),bool); s[:25,:]=True; s[:260,:20]=True; s[:260,-20:]=True
A=np.stack([np.ones_like(xx),xx,yy,xx*xx,yy*yy,xx*yy],-1)
bg=np.zeros_like(im)
for c in range(3):
    coef,*_=np.linalg.lstsq(A[s],im[...,c][s],rcond=None); bg[...,c]=A@coef
d=np.sqrt(((im-bg)**2).sum(-1))
print('bg residual p95 on samples',np.percentile(d[s],95))
T=float(sys.argv[1]) if len(sys.argv)>1 else 14
ok=d<T
m=np.zeros((H,W),bool); m[0,:]=ok[0,:]; m[:,0]|=ok[:,0]; m[:,-1]|=ok[:,-1]
while True:
    g=m.copy(); g[1:]|=m[:-1]; g[:-1]|=m[1:]; g[:,1:]|=m[:,:-1]; g[:,:-1]|=m[:,1:]; g&=ok
    if (g==m).all(): break
    m=g
# enclosed backdrop pockets between hair and neck: bright, lavender (blue >= red) pixels inside two small boxes
lum=im.mean(-1); lav=(im[...,2]-im[...,0])>-6
for (bx0,by0,bx1,by1) in [(244,160,276,240),(396,186,442,268)]:
    box=np.zeros((H,W),bool); box[by0:by1,bx0:bx1]=True
    m|=box&lav&(lum>195)
fg=Image.fromarray(((~m)*255).astype(np.uint8))
fg=fg.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MaxFilter(3))  # remove specks
fg=fg.filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.MinFilter(5))  # close holes, shrink 1px
a=np.asarray(fg.filter(ImageFilter.GaussianBlur(1.6))).astype(float)/255
# fade out the bottom 110 px (covered by the title card anyway)
a*=np.clip((H-1-np.arange(H))/110,0,1)[:,None]
# decontaminate edges: pull edge colour away from the lavender backdrop
fgc=np.where(a[...,None]>0.02,(im-(1-a[...,None])*bg)/np.maximum(a[...,None],0.25),im)
out=np.dstack([np.clip(fgc,0,255),a*255]).astype(np.uint8)
Image.fromarray(out,'RGBA').save('cutout.png')
prev=Image.new('RGBA',(W*2,H),(155,246,52,255)); prev.paste(Image.new('RGBA',(W,H),(243,241,237,255)),(W,0))
o=Image.fromarray(out,'RGBA'); prev.alpha_composite(o,(0,0)); prev.alpha_composite(o,(W,0)); prev.save('preview.png')
