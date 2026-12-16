from PIL import Image, ImageDraw, ImageFont
import os
RAIZ=os.path.join(os.path.dirname(__file__),'..')
def fonte(n,bold=False):
    for p in ['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if bold else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf']:
        if os.path.exists(p): return ImageFont.truetype(p,n)
    return ImageFont.load_default()
def quadro(passo=3):
    img=Image.new('RGB',(1200,675),(7,11,18)); d=ImageDraw.Draw(img,'RGBA')
    for i in range(675): d.line([(0,i),(1200,i)],fill=(7+i//28,11+i//22,18+i//14))
    d.ellipse([-220,-260,520,240],fill=(36,52,77,120)); d.ellipse([860,380,1320,820],fill=(52,74,102,90))
    d.rounded_rectangle([60,48,430,88],20,outline=(88,119,159),width=2)
    d.text((82,58),'● local e privado · 127.0.0.1:2850',font=fonte(19),fill=(169,198,228))
    d.text((60,108),'Luto & Apoio',font=fonte(62,True),fill=(232,239,247))
    d.text((62,182),'memória, rituais e rede — sem diagnóstico, sem prazo',font=fonte(24),fill=(157,177,199))
    d.rounded_rectangle([60,235,700,610],28,fill=(255,255,255,14),outline=(168,195,224,55),width=2)
    d.text((95,260),'89 dias',font=fonte(72,True),fill=(188,214,242))
    d.text((97,345),'primeiros meses · memória de Dona Aurora (fictícia)',font=fonte(20),fill=(147,167,189))
    mems=[('2019','O bolo de laranja'),('2022','Viagem ao interior'),('2025','Conselho repetido')]
    for i,(ano,t) in enumerate(mems[:passo]):
        y=400+i*64; d.line([(118,y+8),(118,y+58)],fill=(88,119,159),width=3)
        d.ellipse([110,y,126,y+16],fill=(143,180,217))
        d.text((145,y-4),ano,font=fonte(17),fill=(143,166,189)); d.text((205,y-7),t,font=fonte(23,True),fill=(219,230,242))
    d.rounded_rectangle([735,235,1140,430],28,fill=(255,255,255,14),outline=(168,195,224,55),width=2)
    d.text((770,260),'Rede e rituais',font=fonte(27,True),fill=(232,239,247))
    for i,t in enumerate(['Marina — companhia','Paulo — burocracia','Chá das 17h · sextas','Carta mensal · dia 18']):
        d.text((770,308+i*30),'· '+t,font=fonte(20),fill=(197,212,228))
    d.rounded_rectangle([735,455,1140,610],28,fill=(232,213,168,22),outline=(138,109,59),width=2)
    d.text((770,478),'Ressalva importante',font=fonte(24,True),fill=(232,213,168))
    d.text((770,518),'não substitui profissional\nCVV 188 · SAMU 192',font=fonte(20),fill=(219,230,242))
    return img
os.makedirs(os.path.join(RAIZ,'assets'),exist_ok=True)
quadro().save(os.path.join(RAIZ,'assets','print.png'))
frames=[quadro(i) for i in (1,2,3,3)]
frames[0].save(os.path.join(RAIZ,'assets','demo.gif'),save_all=True,append_images=frames[1:],duration=[650,650,1400,500],loop=0)
print('assets gerados')
