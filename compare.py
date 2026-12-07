"""Comparaison de l'outil (valeurs lues dans la page) avec un calcul indépendant (scipy)."""
from fractions import Fraction as _Fr
from decimal import Decimal as _De
def isrx(z,b):
    x=(_Fr(round(z*1000),1000)/_Fr(_De(repr(b))))**2
    return x.numerator//x.denominator+1
import math, itertools, random, json
import numpy as np
from scipy import stats
from playwright.sync_api import sync_playwright

def isr_ref(b, a, tails, pw):
    z = round(stats.norm.ppf(1 - a / tails) + stats.norm.ppf(pw), 3)
    return isrx(z, b)
def isr_unrounded(b, a, tails, pw):
    z = stats.norm.ppf(1 - a / tails) + stats.norm.ppf(pw)
    return math.floor((z / b) ** 2 + 1e-9) + 1
def power_ref(n, k, f2, a):
    d2 = n - k - 1
    if d2 < 1: return 0.0
    return stats.ncf.sf(stats.f.ppf(1 - a, k, d2), k, d2, f2 * n)
def npow_ref(k, f2, a, pw):
    n = k + 2
    hi = n
    while power_ref(hi, k, f2, a) < pw: hi *= 2
    lo = max(k + 2, hi // 2)
    while lo < hi:
        m = (lo + hi) // 2
        if power_ref(m, k, f2, a) >= pw: hi = m
        else: lo = m + 1
    return lo

random.seed(2026)
alphas=[0.01,0.05,0.1]; pws=[0.8,0.9,0.95]
isr_cases=[dict(pmin=b,alpha=a,pw=p,tails=t) for b in [0.01,0.05,0.07,0.08,0.1,0.13,0.15,0.2,0.25,0.3,0.35,0.4,0.47,0.5,0.7] for a in alphas for p in pws for t in [1,2]]
pow_cases=[dict(k=k,form=0,f2=f,alpha=a,pw=p) for k in [1,2,3,4,5,6,8,10,12,15,20,30,40] for f in [0.02,0.05,0.1,0.15,0.25,0.35,0.5,1.0] for a in alphas for p in pws]
pow_cases=random.sample(pow_cases,300)
pow_cases.insert(0,dict(k=3,form=0,f2=0.15,alpha=0.05,pw=0.8))   # cas de référence G*Power en première ligne
form_cases=[dict(k=k,form=fm,f2=0.15,alpha=0.05,pw=0.8) for k,fm in [(1,5),(3,8),(5,2),(2,12),(4,4)]]
eval_cases=[dict(N=N,pmin=0.2,k=k,f2=f,alpha=a,pw=0.8) for N in [30,77,120,155,300,1000] for k in [2,5] for f in [0.05,0.15] for a in [0.05]]

JS = r"""(cases)=>{
 const fire=(id,v)=>{const e=document.getElementById(id);e.value=String(v).replace('.',',');e.dispatchEvent(new Event('input',{bubbles:true}))};
 const seg=(k,v)=>{const b=document.querySelector(`[data-seg="${k}"] [data-v="${v}"]`);if(b&&b.getAttribute('aria-pressed')!=='true')b.click()};
 const num=t=>t.replace(/[\s ]/g,'');
 const out=[];
 for(const c of cases){
   if(c.mode){const b=document.querySelector(`[data-mode="${c.mode}"]`);if(b.getAttribute('aria-pressed')!=='true')b.click()}
   seg('eff','f2');
   for(const k of ['pmin','k','form','f2','N'])if(c[k]!==undefined)fire({pmin:'pminN',k:'kN',form:'formN',f2:'f2N',N:'nN'}[k],c[k]);
   for(const k of ['alpha','pw','tails'])if(c[k]!==undefined)seg(k,c[k]);
   out.push(['isr','pow','ten'].map(m=>num(document.querySelector('#v_'+m+' .rvn').textContent)));
 }
 return out}"""
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(); pg.goto('file:///home/claude/bi/index.html?lang=fr'); pg.wait_for_timeout(500)
    plan=[dict(c,mode='plan') for c in isr_cases]
    r_isr=pg.evaluate(JS,[dict(c,k=3,form=0,f2=0.15) for c in plan])
    r_pow=pg.evaluate(JS,[dict(c,mode='plan',pmin=0.2,tails=1) for c in pow_cases])
    r_form=pg.evaluate(JS,[dict(c,mode='plan',pmin=0.2,tails=1) for c in form_cases])
    r_eval=pg.evaluate(JS,[dict(c,mode='eval',form=0,tails=1) for c in eval_cases])
    b.close()

rows=[]
for c,r in zip(isr_cases,r_isr):
    ref=isr_ref(c['pmin'],c['alpha'],c['tails'],c['pw']); rows.append(('Racine carrée',c,int(r[0]),ref,isr_unrounded(c['pmin'],c['alpha'],c['tails'],c['pw'])))
for c,r in zip(pow_cases,r_pow):
    rows.append(('Analyse de puissance',c,int(r[1]),npow_ref(c['k'],c['f2'],c['alpha'],c['pw']),None))
for c,r in zip(form_cases,r_form):
    kp=max(c['k'],c['form']); rows.append(('Puissance (formatifs)',c,int(r[1]),npow_ref(kp,c['f2'],c['alpha'],c['pw']),None))
    rows.append(('Règle des 10 fois',c,int(r[2]),10*kp,None))
ev=[]
for c,r in zip(eval_cases,r_eval):
    z=round(stats.norm.ppf(0.95)+stats.norm.ppf(0.8),3); md=z/math.sqrt(c['N']); pa=power_ref(c['N'],c['k'],c['f2'],c['alpha'])
    tool_md=float(r[0].replace(',','.')); tp=r[1]
    tool_pa=1.0 if tp.startswith('>') else float(tp.replace('%','').replace(',','.'))/100
    ok_md=abs(tool_md-round(md,2))<1e-9; ok_pa=(pa>0.999 and tp.startswith('>')) or abs(tool_pa-round(pa*1000)/1000)<1e-9
    ev.append(dict(c=c,tool_md=r[0],ref_md=round(md,4),tool_pa=tp,ref_pa=round(pa*100,3),ok=ok_md and ok_pa))
bad=[x for x in rows if x[2]!=x[3]]
diff_round=[x for x in rows if x[0]=='Racine carrée' and x[3]!=x[4]]
print('comparaisons:',len(rows),'ecarts:',len(bad)); print('evaluations:',len(ev),'ecarts:',sum(not e['ok'] for e in ev))
print('cas ou l arrondi de z a 3 decimales change n:',len(diff_round), [ (x[1],x[3],x[4]) for x in diff_round[:5]])
json.dump(dict(rows=[(m,c,t,r,u) for m,c,t,r,u in rows],ev=ev),open('compare.json','w'))
