from fractions import Fraction as _Fr
from decimal import Decimal as _De
def isrx(z,b):
    x=(_Fr(round(z*1000),1000)/_Fr(_De(repr(b))))**2
    return x.numerator//x.denominator+1
import math,subprocess,re
from statistics import NormalDist
from playwright.sync_api import sync_playwright
ND=NormalDist(); zc=lambda a,t,p: round(ND.inv_cdf(1-a/t)+ND.inv_cdf(p),3)
node=lambda e: subprocess.check_output(['node','-e',f'const s=require("/home/claude/calc/stats.js");{e}']).decode().strip()
ok=0;fails=[]
import atexit as _ae, json as _js
LOG=[]
_ae.register(lambda: _js.dump(LOG,open('/home/claude/valid/bi/log_graphique_fr.json','w'),ensure_ascii=False,default=str))
def check(n,g,e):
    global ok
    LOG.append([n,str(e),str(g),'OK' if g==e else 'ÉCHEC'])
    if g==e: ok+=1
    else: fails.append(f'{n}: {g!r} != {e!r}')
with sync_playwright() as p:
  for vw in [1366,390]:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':vw,'height':900},reduced_motion='reduce'); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file:///home/claude/bi/index.html?lang=fr'); pg.wait_for_timeout(600)
    for xv in ['pmin','k','f2','pw']:
        pg.click(f'[data-seg="xv"] [data-v="{xv}"]'); f=pg.locator('#fig'); f.scroll_into_view_if_needed(); pg.wait_for_timeout(200)
        labs=pg.eval_on_selector_all('#svg text.vl','els=>els.map(e=>[e.textContent,+e.getAttribute("y")])')
        check(f'{vw} {xv} etiquettes',sorted(int(t.replace(' ','')) for t,_ in labs),sorted([155,77,30]))
        ys=sorted(y for _,y in labs); check(f'{vw} {xv} sans chevauchement',all(ys[i+1]-ys[i]>=15.9 for i in range(len(ys)-1)),True)
        nt=pg.eval_on_selector_all('#svg text[text-anchor=end]','els=>els.length'); check(f'{vw} {xv} graduations <=8',nt<=8,True)
        bb=f.bounding_box()
        for frac in [0.15,0.5,0.85]:
            pg.mouse.move(bb['x']+bb['width']*frac,bb['y']+bb['height']*0.4); pg.mouse.move(bb['x']+bb['width']*frac+1,bb['y']+bb['height']*0.4); pg.wait_for_timeout(80)
            t=pg.inner_text('#tip'); xm=re.search(r'= ([\d,\s%]+)',t).group(1).strip()
            x=float(xm.replace('%','').replace(',','.').replace(' ','').strip())/(100 if '%' in xm else 1)
            st=dict(pmin=0.2,k=3,f2=0.15,pw=0.8); st[xv]=x
            exp=[isrx(zc(0.05,1,st['pw']),st['pmin']),int(node(f"console.log(s.nmin({max(int(st['k']),0)},{st['f2']},0.05,{st['pw']}))")),10*int(st['k'])]
            got=[int(re.search(m+r' : ([0-9\u202f]+)',t).group(1).replace('\u202f','')) for m in ['Racine','Puissance','10 fois']]
            check(f'{vw} {xv} infobulle x={x}',got,exp)
            check(f'{vw} {xv} points survol',pg.eval_on_selector_all('[id^=hd_]','els=>els.filter(e=>e.getAttribute("opacity")==="1").length'),3)
        pg.mouse.move(2,2)
    pg.hover('#lg [data-lm="pow"]') if vw>600 else None
    if vw>600: pg.wait_for_timeout(150); check('legende surbrillance',pg.eval_on_selector_all('#svg path','els=>els.filter(e=>e.getAttribute("opacity")==="0.15").length'),2)
    check(f'{vw} erreurs',errs,[]); b.close()
print(ok,'ok',len(fails),'echecs'); [print(' -',f) for f in fails[:20]]
