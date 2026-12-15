from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
r=Path(__file__).resolve().parents[1];W,H=1052,688
im=Image.new('RGBA',(W,H));p=im.load()
for y in range(H):
 for x in list(range(310))+list(range(746,W)):
  edge=(x if x<310 else W-1-x)/310
  glow=max(0,1-abs(y-240)/420)
  p[x,y]=(int(2+edge*1),int(12+glow*22),int(52+glow*94+edge*35),255)
d=ImageDraw.Draw(im)
font=r/'public/Montserrat-ExtraBold.ttf'
def text(cx,y,s,size,color):
 f=ImageFont.truetype(str(font),size);box=d.textbbox((0,0),s,font=f);d.text((cx-(box[2]-box[0])/2,y),s,font=f,fill=color)
for a,b in [(0,310),(746,1052)]:
 cx=(a+b)//2
 for y in range(-100,850,76):d.line([(a,y+85),(b,y-20)],fill=(18,50,132,255),width=1)
 d.line([(a+18,68),(b-18,68)],fill=(44,89,188,255),width=1)
 text(cx,22,'TRUQUE DO BICHO',20,'white');text(cx,76,'SISTEMA DE PALPITES',11,'#B9FC01')
 d.ellipse((cx-100,155,cx+100,355),outline=(25,67,163,255),width=1)
 d.ellipse((cx-115,140,cx+115,370),outline=(14,49,137,255),width=1)
 text(cx,420,'GERADOR',30,'white');text(cx,458,'DE MILHARES',26,'#B9FC01')
 text(cx,508,'Escolha seu bicho.',12,'white');text(cx,528,'Gere seus palpites.',12,'white')
 d.rounded_rectangle((a+26,569,b-26,619),radius=10,fill='#B9FC01')
 text(cx-9,583,'COMEÇAR AGORA',13,'#0131CD');d.line((b-55,592,b-43,592),fill='#0131CD',width=2);d.line((b-48,587,b-43,592,b-48,597),fill='#0131CD',width=2)
 text(cx,643,'INSTALAR APLICATIVO',10,'#FFFFFF')
d.rectangle((307,0,309,H),fill='#B9FC01');d.rectangle((746,0,748,H),fill='#B9FC01')
d.rectangle((0,69,1052,688),fill=(0,0,0,0))
im.save(r/'public/cabecalhos.png')
