"""Cut magenta-background art: 6x6 character sheets, the UI kit, the 4x4 icon sheet, stacked backgrounds."""
import numpy as np
from PIL import Image
from scipy import ndimage as nd
FW,FH,AX,AY=320,256,140,240

def keyed(path_or_img):
    im=path_or_img if isinstance(path_or_img,Image.Image) else Image.open(path_or_img)
    a=np.array(im.convert('RGB')).astype(int); r,g,b=a[...,0],a[...,1],a[...,2]
    m=np.minimum(r,b)-g
    alpha=~((m>90)|((m>45)&(r>110)&(b>110)))
    edge=alpha&~nd.binary_erosion(alpha,iterations=2)
    for c in (0,2): a[...,c]=np.where(edge&(m>15),np.minimum(a[...,c],g+18),a[...,c])
    return a,alpha

def character(path,warn):
    a,alpha=keyed(path); H,W=alpha.shape
    if alpha.mean()>.6: raise SystemExit(f'{path}: background is not flat #FF00FF magenta')
    lab,n=nd.label(alpha,structure=np.ones((3,3))); own={}
    for i,sl in enumerate(nd.find_objects(lab),1):
        m=lab[sl]==i
        if m.sum()<W*H/50000: continue
        cy,cx=nd.center_of_mass(m)
        own.setdefault((min(5,int((cy+sl[0].start)/(H/6))),min(5,int((cx+sl[1].start)/(W/6)))),[]).append(i)
    missing=[(r+1,c+1) for r in range(6) for c in range(6) if (r,c) not in own]
    if missing: raise SystemExit(f'{path}: empty or merged cells (row, column): {missing}. Regenerate with wider margins.')
    S={}
    for k,ids in own.items():
        m=np.isin(lab,ids); ys,xs=np.where(m); box=(xs.min(),ys.min(),xs.max()+1,ys.max()+1)
        x0,y0,x1,y1=box; sub=m[y0:y1,x0:x1]
        thick=nd.binary_opening(sub,iterations=3); thick=thick if thick.sum() else sub
        top=thick.copy(); top[int((y1-y0)*.4):]=False
        S[k]=(m,box,np.median(np.where(top if top.sum() else thick)[1])+x0)
    off=np.median([S[0,c][2]-(c+.5)*W/6 for c in range(6)])
    ground={r:max(S[r,c][1][3] for c in range(6)) for r in range(6)}
    scale=170/np.median([S[0,c][1][3]-S[0,c][1][1] for c in range(6)])
    rgba=np.dstack([a,alpha*255]).astype(np.uint8)
    atlas=Image.new('RGBA',(FW*6,FH*6))
    for r in range(6):
        for c in range(6):
            m,(x0,y0,x1,y1),hx=S[r,c]
            ax=hx if r<3 else (c+.5)*W/6+off
            ay=y1 if r==3 else ground[r]
            cr=rgba[y0:y1,x0:x1].copy(); cr[...,3]=np.where(m[y0:y1,x0:x1],255,0)
            p=Image.fromarray(cr).resize((max(1,round((x1-x0)*scale)),max(1,round((y1-y0)*scale))),Image.NEAREST)
            px,py=round(AX+(x0-ax)*scale),round(AY+(y0-ay)*scale)
            if px<0 or py<0 or px+p.width>FW or py+p.height>FH: warn(f'{path}: row {r+1} frame {c+1} is clipped')
            f=Image.new('RGBA',(FW,FH)); f.paste(p,(px,py)); atlas.paste(f,(c*FW,r*FH))
    return atlas

def crop_alpha(a,alpha):
    lab,n=nd.label(alpha); sz=nd.sum(alpha,lab,range(1,n+1))
    alpha=np.isin(lab,1+np.where(sz>alpha.size/3000)[0])
    o=Image.fromarray(np.dstack([a,alpha*255]).astype(np.uint8)); return o.crop(o.getbbox())

UI_NAMES='panel banner red green grey slot bar starOn starOff lock node pause crown'.split()
def ui_kit(path):
    a,alpha=keyed(path); H,W=alpha.shape
    lab,n=nd.label(nd.binary_dilation(alpha,iterations=max(2,W//200)))
    B=[s for i,s in enumerate(nd.find_objects(lab),1) if alpha[s][lab[s]==i].sum()>W*H/600]
    if len(B)!=13: raise SystemExit(f'{path}: expected 13 separate UI pieces, found {len(B)}. Regenerate with wider gaps.')
    mid=lambda s:(s[0].start+s[0].stop)/2
    rows=[]
    for s in sorted(B,key=mid):
        if rows and mid(s)-mid(rows[-1][-1])<H*.08: rows[-1].append(s)
        else: rows.append([s])
    order=[s for r in rows for s in sorted(r,key=lambda s:s[1].start)]
    return {k:crop_alpha(a[s].copy(),alpha[s]) for k,s in zip(UI_NAMES,order)}

IC_NAMES='coin coins chest chestOpen potion heart sword fire wood gold armor boots left right up cross'.split()
def icons(path):
    a,alpha=keyed(path); H,W=alpha.shape; out={}
    for i,k in enumerate(IC_NAMES):
        r,c=divmod(i,4); s=(slice(r*H//4,(r+1)*H//4),slice(c*W//4,(c+1)*W//4))
        if not alpha[s].any(): raise SystemExit(f'{path}: icon cell {i+1} is empty')
        out[k]=crop_alpha(a[s].copy(),alpha[s])
    return out

def split_backgrounds(path):
    im=Image.open(path).convert('RGB'); q=np.array(im).astype(int)
    line=((q[...,0]>180)&(q[...,2]>180)&(q[...,1]<90)).mean(1)>.8
    lab,n=nd.label(~line)
    return [im.crop((0,s[0].start,im.width,s[0].stop)) for s in nd.find_objects(lab) if s[0].stop-s[0].start>im.height*.12]
