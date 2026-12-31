import sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont
I=sys.argv[1]
RED=(220,38,38)
font=ImageFont.truetype('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc',30) if __import__('os').path.exists('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc') else ImageFont.load_default()
def mark(im, boxes):
    d=ImageDraw.Draw(im)
    for n,(x0,y0,x1,y1) in enumerate(boxes,1):
        d.rounded_rectangle((x0,y0,x1,y1),radius=10,outline=RED,width=5)
        r=22; cx,cy=x0-6,y0-6
        d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=RED)
        d.text((cx,cy),str(n),fill='white',font=font,anchor='mm')
    return im
def blur(im, boxes):
    for b in boxes:
        reg=im.crop(b).filter(ImageFilter.GaussianBlur(14)); im.paste(reg,b)
    return im
def pad(im,p=30):
    out=Image.new('RGB',(im.width+2*p,im.height+2*p),'white'); out.paste(im,(p,p)); return out
def save(im,name): im.convert('RGB').save(name,optimize=True); print(name, im.size)

# 1 download page (Windows)
im=Image.open('download_win.png').convert('RGB').crop((0,0,1280,560))
save(mark(pad(im),[(433+30-8,369+30-8,688+30+8,409+30+8)]),'s1_download.png')
# 2 open Claude from Windows search
im=Image.open(f'{I}/5.png').convert('RGB')
im=blur(im,[(0,0,70,913)])
save(mark(pad(im),[(70+30,155+30,450+30,222+30),(514+30,355+30,666+30,397+30)]),'s2_open.png')
# 3 Code icon (top-left of the app)
im=Image.open(f'{I}/6.png').convert('RGB').crop((0,0,560,360))
save(mark(pad(im),[(225+30,-4+30,268+30,26+30)]),'s3_code.png')
# 4 new session: folder + Local + chat box
im=Image.open(f'{I}/9.png').convert('RGB').crop((340,380,1240,740))
im=blur(im,[(40,315,330,355)])
save(mark(pad(im),[(42+30,240+30,255+30,278+30),(265+30,240+30,375+30,278+30),(34+30,100+30,856+30,230+30)]),'s4_session.png')
# 4b + menu, Add folder grey -> change environment
im=Image.open(f'{I}/8.png').convert('RGB').crop((380,450,1240,790))
save(mark(pad(im),[(25+30,185+30,330+30,215+30),(330+30,150+30,500+30,190+30)]),'s4b_addfolder.png')
# web: Projects -> New project
im=Image.open(f'{I}/7.png').convert('RGB').crop((150,90,1430,470))
im=blur(im,[(40,175,1250,360)])
save(mark(pad(im),[(1120+30,36+30,1245+30,76+30)]),'w1_newproject.png')
