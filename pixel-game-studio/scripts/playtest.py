#!/usr/bin/env python3
"""Usage: python playtest.py GAME.html OUT_DIR  - a bot plays every level, dodging; saves screenshots."""
import sys,os
from playwright.sync_api import sync_playwright
game=os.path.abspath(sys.argv[1]); out=sys.argv[2]; os.makedirs(out,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':960,'height':580}); err=[]
    g.on('pageerror',lambda e:err.append(str(e))); g.goto('file://'+game); g.wait_for_timeout(900)
    shot=lambda n:(g.wait_for_timeout(200),g.screenshot(path=f'{out}/{n}.png'))
    press=lambda i:(g.wait_for_timeout(150),g.evaluate('(i)=>B_(i)',i))[1]
    text=lambda k:g.evaluate('(k)=>CFG.s[k]',k)
    N=g.evaluate('CFG.levels.length'); shot('title'); press(text('shop')); shot('shop'); press(text('back'))
    press(text('play')); shot('map'); press('lv0')
    held=None; cleared=[]; seen=set()
    for i in range(9000):
        s=g.evaluate('G_()')
        if s['state']=='win':
            if held: g.keyboard.up(held); held=None
            cleared.append((s['lv']+1,s['hp'])); g.wait_for_timeout(1300); shot(f"win{s['lv']+1}")
            if s['lv']==N-1: break
            if not press(text('shop')): press(text('next')); continue
            for _ in range(3): press(text('buy'))
            press(text('levels')); press(f"lv{s['lv']+1}"); continue
        if s['state']!='play': break
        t=min(s['E'],key=lambda q:abs(q['x']-s['px']),default=None); want='ArrowRight'
        if s['hp']<50 and s['pots']: g.keyboard.press('h')
        if t:
            d=t['x']-s['px']; to,away=('ArrowRight','ArrowLeft') if d>0 else ('ArrowLeft','ArrowRight'); st=t['st']
            want=to if abs(d)>145 else None
            if st=='attack' and t['t']<(850 if t['k']=='boss' else 600) and abs(d)<230: want=away
            elif st=='charge':
                want=None
                if t['t']>450 and abs(d)<300: g.keyboard.press('ArrowUp')
            elif st=='slam':
                want=None
                if 950<t['t']<1300 or 800<t['t']<1100: g.keyboard.press('ArrowUp')
            elif abs(d)<=145:
                g.keyboard.down(to); g.wait_for_timeout(15); g.keyboard.up(to); g.keyboard.press(' ')
            if s['lv'] not in seen and abs(d)<200: shot(f"level{s['lv']+1}"); seen.add(s['lv'])
        if want!=held:
            if held: g.keyboard.up(held)
            if want: g.keyboard.down(want)
            held=want
        g.wait_for_timeout(30)
    print('end state:',g.evaluate('G_().state'),'| levels cleared (level, hp):',cleared,'of',N,'| errors:',err or 'none'); b.close()
