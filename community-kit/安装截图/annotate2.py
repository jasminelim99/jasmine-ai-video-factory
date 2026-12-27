import sys
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0,'.')
from annotate import mark, pad, save, RED
I=sys.argv[1]
f=ImageFont.truetype('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc',28)
def cross(im,box,label):
    d=ImageDraw.Draw(im); x0,y0,x1,y1=box
    d.rounded_rectangle(box,radius=10,outline=RED,width=5)
    d.line((x0,y0,x1,y1),fill=RED,width=5); d.line((x0,y1,x1,y0),fill=RED,width=5)
    tw=d.textlength(label,font=f); d.rounded_rectangle((x1-tw-16,y1+8,x1,y1+48),radius=8,fill=RED)
    d.text((x1-tw-8,y1+28),label,fill='white',font=f,anchor='lm')
# GitHub page: copy the address bar, don't press green Code
im=Image.open(f'{I}/12.png').convert('RGB').crop((0,0,1915,440))
im=pad(im); mark(im,[(150+30,4+30,800+30,46+30)]); cross(im,(1186+30,380+30,1320+30,420+30),'不要按这个')
save(im,'g1_github.png')
# skills.sh page: press the copy icon (tabs cropped out)
im=Image.open(f'{I}/13.png').convert('RGB').crop((0,56,1887,560))
im=pad(im); mark(im,[(1212+30,383-56+30,1246+30,423-56+30)])
save(im,'g2_skillssh.png')
