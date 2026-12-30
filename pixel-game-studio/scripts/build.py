#!/usr/bin/env python3
"""Usage: python build.py PROJECT_DIR   (reads PROJECT_DIR/game.json and PROJECT_DIR/art/, writes PROJECT_DIR/game.html)"""
import sys,os,io,json,base64,re,tempfile
from PIL import Image
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,here)
import cut,placeholders as ph
P=sys.argv[1]; art=os.path.join(P,'art'); cfg=json.load(open(os.path.join(P,'game.json'),encoding='utf-8'))
tmp=tempfile.mkdtemp(); warnings=[]; used_code=[]
warn=warnings.append
def source(name,maker):
    for ext in ('png','webp','jpg','jpeg'):
        p=os.path.join(art,f'{name}.{ext}')
        if os.path.exists(p): return p
    p=os.path.join(tmp,name+'.png'); maker(p); used_code.append(name); return p
def uri(im,q=92,maxd=None):
    if maxd: im=im.copy(); im.thumbnail((maxd,maxd),Image.LANCZOS)
    b=io.BytesIO(); im.save(b,'WEBP',quality=q,method=4)
    return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()

enemies=cfg['enemies']; levels=cfg['levels']
assert 'boss' in enemies, 'game.json needs an enemy called "boss"'
assert 1<=len(levels)<=5, 'use 1 to 5 levels'
STATS={'melee':dict(hp=40,sp=.09,dmg=10,s=1,wind=520,reach=105,coins=3,run=False),
       'fast':dict(hp=30,sp=.17,dmg=8,s=.9,wind=380,reach=100,coins=4,run=True),
       'tank':dict(hp=90,sp=.06,dmg=16,s=1.15,wind=750,reach=115,coins=6,run=False),
       'boss':dict(hp=400,sp=.08,dmg=22,s=1.45,wind=700,reach=165,coins=6,run=False,name='Boss')}
ATLAS={}
hero=cfg.get('hero',{})
ATLAS['hero']=cut.character(source('hero',lambda p:ph.character(hero.get('colors'),hero.get('weapon','sword'),p)),warn)
for key,e in enemies.items():
    look=e.pop('art',key); kind=e.pop('type','boss' if key=='boss' else 'melee')
    default={'fast':{'accent':'#8e2639','armor':'#d8d2c0'},'boss':{'armor':'#5a5866','shade':'#3d3b48','accent':'#2f6b52','trim':'#9dff8a'}}.get(kind,{'armor':'#d8d2c0','shade':'#a39d8c','accent':'#2d6f78'})
    ATLAS[key]=cut.character(source(look,lambda p:ph.character(e.get('colors',default),e.get('weapon','hammer' if key=='boss' else 'axe'),p)),warn)
    enemies[key]={**STATS[kind],**e}
for n,l in enumerate(levels):
    l.setdefault('w',2600); l.setdefault('fx',['leaf','fog','ember'][n%3]); l.setdefault('par',30+12*n)
    for at,group in l['waves']:
        for k in group: assert k in enemies, f'unknown enemy "{k}" in level {n+1}'
assert any('boss' in g for _,g in levels[-1]['waves']), 'the last level needs a wave containing "boss"'

D=dict(hp=100,damage=20,speed=1,jump=1,doubleJump=False,potions=1,coins=0,shop=True,priceScale=1,difficulty='normal')
bad=set(cfg.get('options',{}))-set(D); assert not bad, f'unknown options: {bad}'
opt={**D,**cfg.get('options',{})}
hpk,opt['dmgScale']={'easy':(.7,.6),'normal':(1,1),'hard':(1.35,1.4)}[opt['difficulty']]
for e in enemies.values(): e['hp']=round(e['hp']*hpk)
def track(n):
    for name in (f'music{n}','music'):
        for ext,mime in (('mp3','audio/mpeg'),('ogg','audio/ogg'),('wav','audio/wav'),('m4a','audio/mp4')):
            p=os.path.join(art,f'{name}.{ext}')
            if os.path.exists(p): return f'data:{mime};base64,'+base64.b64encode(open(p,'rb').read()).decode()
music=[track(n+1) for n in range(len(levels))]
strips=[]
sheet=next((os.path.join(art,f'bg_sheet.{e}') for e in ('png','jpg','webp') if os.path.exists(os.path.join(art,f'bg_sheet.{e}'))),None)
if sheet: strips=cut.split_backgrounds(sheet)
BG=[]
for n,l in enumerate(levels):
    im=strips[n] if n<len(strips) else Image.open(source(f'bg{n+1}',lambda p:ph.background(n,p))).convert('RGB')
    im=im.resize((round(im.width*480/im.height),480),Image.LANCZOS)
    wide=Image.new('RGB',(im.width*2,480)); wide.paste(im,(0,0)); wide.paste(im.transpose(Image.FLIP_LEFT_RIGHT),(im.width,0))
    BG.append(uri(wide,90)); l.setdefault('g',432)

UI={k:uri(v,maxd=560) for k,v in cut.ui_kit(source('ui_kit',ph.ui_kit)).items()}
UI.update({k:uri(v,maxd=160) for k,v in cut.icons(source('icons',ph.icons)).items()})

EN=dict(level='Level',sword='Sword',heart='Health',armor='Armor',boots='Speed',pots='Potion',play='Play',shop='Shop',records='Records',soundOn='Sound: on',soundOff='Sound: off',choose='Choose a level',back='Back',levels='Levels',paused='Paused',resume='Resume',retry='Retry',next='Next',home='Home',again='Try again',max='Max',buy='Buy',poor='Not enough coins',fastest='Fastest times',noRecord='No record yet',local='On this device',win='Victory!',grand='Total victory!',time='Time',sec='s',newBest='New best',fallen='You have fallen',got='Coins collected:',tip='Upgrade your gear and try again',go='Move on ▶')
AR=dict(level='المستوى',sword='قوة السيف',heart='دم أكثر',armor='الدرع',boots='السرعة',pots='جرعة علاج',play='العب',shop='المتجر',records='الأرقام',soundOn='صوت: نعم',soundOff='صوت: لا',choose='اختر المرحلة',back='رجوع',levels='المراحل',paused='إيقاف مؤقت',resume='متابعة',retry='إعادة',next='التالي',home='الرئيسية',again='حاول مرة ثانية',max='كامل',buy='شراء',poor='العملات ما تكفي',fastest='أسرع الأوقات',noRecord='ما في رقم بعد',local='على هذا الجهاز',win='انتصرت!',grand='النصر العظيم!',time='الوقت',sec='ث',newBest='رقم جديد',fallen='سقطت',got='العملات:',tip='طوّر أسلحتك وحاول مرة ثانية',go='تقدّم ▶')
lang=cfg.get('lang','en'); title=cfg.get('title','Untitled Quest')
s={**(AR if lang=='ar' else EN),**cfg.get('strings',{})}
C=dict(title=title,rtl=lang in('ar','he','fa','ur'),s=s,enemies=enemies,levels=levels,opt=opt,music=music,save='game_'+re.sub(r'\W+','_',title).lower())
j=lambda o:json.dumps(o,ensure_ascii=False).replace('</','<\\/')
html=open(os.path.join(here,'..','assets','engine.html'),encoding='utf-8').read()
esc=title.replace('&','&amp;').replace('<','&lt;')
html=(html.replace('__LANG__',lang).replace('__DIR__','rtl' if C['rtl'] else 'ltr').replace('__TITLE__',esc)
      .replace('__CFG__',j(C)).replace('__A__',j({k:uri(v) for k,v in ATLAS.items()})).replace('__BG__',j(BG)).replace('__UI__',j(UI)))
out=os.path.join(P,'game.html'); open(out,'w',encoding='utf-8').write(html)
prev=Image.new('RGBA',(320*6,256*len(ATLAS)),(40,40,70,255))
for i,a in enumerate(ATLAS.values()):
    for c in range(6): prev.alpha_composite(a.crop((c*320,(c%6)*256,c*320+320,(c%6)*256+256)),(c*320,i*256))
prev.save(os.path.join(P,'frames_preview.png'))
for w in warnings: print('WARNING',w)
print('code-drawn placeholders:',', '.join(used_code) or 'none')
print('built',out,f'{os.path.getsize(out)/1e6:.1f} MB')
