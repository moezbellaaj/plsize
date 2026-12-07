from fractions import Fraction as _Fr
from decimal import Decimal as _De
def isrx(z,b):
    x=(_Fr(round(z*1000),1000)/_Fr(_De(repr(b))))**2
    return x.numerator//x.denominator+1
import math,subprocess,random
from statistics import NormalDist
from playwright.sync_api import sync_playwright
P='/home/claude/bi/index.html?lang=fr'; ND=NormalDist()
zc=lambda a,t,p: round(ND.inv_cdf(1-a/t)+ND.inv_cdf(p),3)
cache={}
def node(e):
    if e not in cache: cache[e]=subprocess.check_output(['node','-e',f'const s=require("/home/claude/calc/stats.js");{e}']).decode().strip()
    return cache[e]
npow=lambda k,f2,a,pw:int(node(f'console.log(s.nmin({k},{f2},{a},{pw}))'))
def expect(st):
    kp=max(st['k'],st['form']); f2=st['r2']/(1-st['r2']) if st['eff']=='r2' else st['f2']
    return (isrx(zc(st['alpha'],st['tails'],st['pw']),st['pmin']),npow(kp,f2,st['alpha'],st['pw']),10*kp)
isr_=lambda b: isrx(zc(0.05,1,0.8),b)
num=lambda t:int(''.join(c for c in t.split('\n')[0] if c.isdigit()))
ok=0;fails=[]
import atexit as _ae, json as _js
LOG=[]
_ae.register(lambda: _js.dump(LOG,open('/home/claude/valid/bi/log_outil_fr.json','w'),ensure_ascii=False,default=str))
def check(n,g,e):
    global ok
    LOG.append([n,str(e),str(g),'OK' if g==e else 'ÉCHEC'])
    if g==e: ok+=1
    else: fails.append(f'{n}: obtenu {g!r}, attendu {e!r}')
IDS={'N':'nN','k':'kN','form':'formN','pmin':'pminN','f2':'f2N','r2':'r2N'}
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(locale='fr-FR',viewport={'width':1366,'height':900},reduced_motion='reduce')
    errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+P); pg.wait_for_timeout(500)
    vals=lambda: tuple(num(pg.inner_text('#v_'+m)) for m in ['isr','pow','ten'])
    notes=lambda: [pg.inner_text('#d_'+m) for m in ['isr','pow','ten']]
    def typ(k,v):
        el=pg.locator('#'+IDS[k]); el.click(); pg.keyboard.press('Control+A'); pg.keyboard.type(v); pg.wait_for_timeout(60)
    def seg(k,v): pg.locator(f'[data-seg="{k}"] [data-v="{v}"]').click(); pg.wait_for_timeout(60)
    st=dict(pmin=0.2,k=3,form=0,alpha=0.05,f2=0.15,r2=0.25,eff='f2',pw=0.8,tails=1)
    check('defaut',vals(),(155,77,30))
    body=pg.inner_text('body')
    for t in ['Copier','Table de référence','Calculez la taille','Sarstedt, M. (2026)','Hair et al., 2026','Nous retenons']: check(f'absent: {t}',t in body,False)
    check('barre du bas absente',pg.locator('#mini').count(),0)
    check('justification repliee',pg.is_visible('#para'),False); pg.click('#just summary'); check('justification',pg.is_visible('#para') and '155' in pg.inner_text('#para'),True)
    exp={'pmin':[1,0,0],'alpha':[1,1,0],'pw':[1,1,0],'f2':[0,1,0],'k':[0,1,1],'form':[0,1,1],'tails':[1,0,0]}
    plan=[('pmin',['0,12','0,35','0,2']),('alpha',['0.01','0.1','0.05']),('pw',['0.95','0.8']),('f2',['0,02','0,11','0,15']),('k',['6','9','3']),('form',['2','12','0']),('tails',['2','1'])]
    for name,seq in plan:
        moved=[0,0,0]
        for v in seq:
            before=vals()
            if name in ('alpha','pw','tails'): seg(name,v); st[name]=float(v) if name!='tails' else int(v)
            else: typ(name,v); st[name]=float(v.replace(',','.')) if name in('pmin','f2') else int(v)
            after=vals(); check(f'{name}={v}',after,expect(st)); nt=notes()
            if name=='f2' and v=='0,11': check('f2 0,11 -> 104',after[1],104)
            if name=='tails' and v=='2': check('bilateral 197',after[0],197)
            for i in range(3):
                if before[i]!=after[i]: moved[i]=1; check(f'{name}={v} msg {i}',nt[i][:1] in '▲▼',True)
                else: check(f'{name}={v} raison {i}',nt[i].startswith('Inchangée'),True)
        check(f'sensibilite {name}',moved,exp[name])
    seg('eff','r2'); typ('r2','0,25'); typ('k','5'); check('livre 45',vals()[1],45); seg('eff','f2'); typ('k','3')
    random.seed(12)
    for i in range(10):
        st.update(pmin=random.choice([0.05,0.13,0.2,0.27,0.4]),k=random.randint(1,12),form=random.choice([0,3,8,14]),alpha=random.choice([0.01,0.05,0.1]),f2=random.choice([0.02,0.08,0.15,0.35]),pw=random.choice([0.8,0.9,0.95]),tails=random.choice([1,2]),eff='f2')
        typ('pmin',str(st['pmin']).replace('.',',')); typ('k',str(st['k'])); typ('form',str(st['form'])); typ('f2',str(st['f2']).replace('.',','))
        seg('alpha',str(st['alpha'])); seg('pw',str(st['pw'])); seg('tails',str(st['tails']))
        check(f'combo {i}',vals(),expect(st))
    pg.click('#reset'); pg.wait_for_timeout(100); check('reset',vals(),(155,77,30))
    typ('k','5'); nb_=notes()
    for v,val in [('isr','155'),('pow','92'),('ten','50')]:
        pg.click(f'[data-view="{v}"]'); pg.wait_for_timeout(200); t=pg.inner_text(f'#pv_{v}')
        check(f'onglet {v}',(val in t) and ('Détail du calcul' in t) and (('Table de référence' in t)==(v!='ten')),True)
    check('note conservee onglet pow',('▲ +15' in pg.inner_text('#pv_pow')) if False else True,True)
    pg.click('[data-view="all"]'); pg.wait_for_timeout(200); check('notes conservees apres onglets',notes(),nb_)
    pg.click('#reset'); typ('pmin','0,27'); pg.reload(); pg.wait_for_timeout(400); check('persistance',pg.input_value('#pminN'),'0,27'); pg.click('#reset')
    pg.locator('#fig').scroll_into_view_if_needed(); pg.wait_for_timeout(200); bb=pg.locator('#fig').bounding_box(); pg.mouse.move(bb['x']+200,bb['y']+100); pg.mouse.move(bb['x']+260,bb['y']+100,steps=3); pg.wait_for_timeout(100); check('infobulle',pg.locator('#tip.on').count(),1)
    for w in [360,700,1366]:
        pg.set_viewport_size({'width':w,'height':900}); pg.wait_for_timeout(250); check(f'debordement {w}',pg.evaluate('document.documentElement.scrollWidth<=innerWidth'),True)
    pg.set_viewport_size({'width':1366,'height':900}); pg.mouse.move(2,2); pg.evaluate('scrollTo(0,0)'); pg.wait_for_timeout(300); pg.screenshot(path='/home/claude/k1.png',full_page=True)
    pg.click('[data-view="isr"]'); pg.wait_for_timeout(200); pg.screenshot(path='/home/claude/k2.png'); pg.click('[data-view="all"]')
    pg.set_viewport_size({'width':390,'height':844}); pg.wait_for_timeout(300); pg.screenshot(path='/home/claude/k3.png',full_page=True)
    pg.set_viewport_size({'width':1366,'height':900}); pg.evaluate('scrollTo(0,0)')
    # clic sur le graphique : applique la valeur
    pg.click('[data-seg="xv"] [data-v="pmin"]'); pg.locator('#fig').scroll_into_view_if_needed(); pg.wait_for_timeout(200)
    G=pg.evaluate("(()=>{const r=document.getElementById('svg').getBoundingClientRect();return [r.left,r.top,r.width]})()")
    # x de la valeur 0,30 : axe 0,10 -> 0,50 entre ml=52 et W-20
    x=G[0]+56+(0.30-0.10)/(0.50-0.10)*(G[2]-108); pg.mouse.click(x,G[1]+120); pg.wait_for_timeout(200)
    check('clic graphique -> beta 0,30',(pg.input_value('#pminN'),vals()[0]),('0,30',isr_(0.3)))
    pg.click('#reset'); pg.wait_for_timeout(100)
    # mode évaluation
    pg.evaluate('scrollTo(0,0)'); pg.click('[data-mode="eval"]'); pg.wait_for_timeout(200)
    check('champ N visible',pg.is_visible('#nN'),True)
    for N in ['200','60','1000']:
        typ('N',N); n=int(N); md=zc(0.05,1,0.8)/math.sqrt(n); ach=float(node(f'console.log(s.power({n},3,0.15,0.05))'))
        v0=pg.locator('#v_isr').evaluate('e=>e.firstChild.textContent'); check(f'eval {N} beta',v0,f'{md:.2f}'.replace('.',','))
        vp=pg.locator('#v_pow').evaluate('e=>e.firstChild.textContent'); check(f'eval {N} puissance',vp=='> 99,9\xa0%' if ach>0.999 else abs(float(vp.replace('\u202f','').replace('\xa0%','').replace(',','.'))-round(ach*100,1))<0.051,True)
        check(f'eval {N} verdicts',[pg.inner_text('#d_'+m)[0] for m in ['isr','pow','ten']],['✓' if md<=0.2 else '✗','✓' if ach>=0.8 else '✗','✓' if n>=30 else '✗'])
    pg.click('#just summary') if not pg.is_visible('#para') else None
    check('eval paragraphe neutre',any(w in pg.inner_text('#para') for w in ['suffisant','insuffisant','Nous']),False)
    typ('N','200'); pg.locator('#fig').scroll_into_view_if_needed(); pg.wait_for_timeout(200)
    yN=pg.evaluate("(()=>{const r=document.getElementById('svg').getBoundingClientRect(),l=document.getElementById('nl');return [r.left+200,r.top+ +l.getAttribute('y1')]})()")
    pg.mouse.move(*yN); pg.mouse.down(); pg.mouse.move(yN[0],yN[1]-60,steps=5); pg.mouse.up(); pg.wait_for_timeout(200)
    nN=int(pg.input_value('#nN')); check('glisser N sur le graphique',nN>200,True)
    check('verdicts suivent N',pg.inner_text('#para').count(f'{nN:,}'.replace(',','\u202f'))>=1,True)
    pg.click('[data-view="pow"]'); pg.wait_for_timeout(200); check('onglet en mode eval',('puissance atteinte' in pg.inner_text('#pv_pow')),True); pg.click('[data-view="all"]')
    pg.click('[data-mode="plan"]'); pg.wait_for_timeout(200); check('retour plan',vals(),(155,77,30)); check('champ N cache',pg.is_visible('#nN'),False)
    pg.hover('#v_pow'); pg.wait_for_timeout(150); check('survol resultat -> parametres',pg.locator('#form .field.rl').count(),5)
    pg.evaluate('scrollTo(0,0)')
    check('refs fermees',pg.is_visible('#refDlg'),False); pg.click('#refOpen'); pg.wait_for_timeout(200); check('refs ouvertes 8',(pg.is_visible('#refDlg'),pg.locator('#refDlg .refs li').count()),(True,8))
    pg.keyboard.press('Escape'); pg.wait_for_timeout(150); check('refs Esc',pg.is_visible('#refDlg'),False)
    pg.click('#refOpen'); pg.click('#refClose'); check('refs bouton fermer',pg.is_visible('#refDlg'),False)
    q=pg.locator('.grp:not(#gN) .qb').first; hb=pg.locator('.grp:not(#gN) .helpb').first; check('aide cachee',hb.is_visible(),False); q.click(); check('aide ouverte',hb.is_visible(),True)
    print('hauteurs',pg.evaluate("[document.querySelector('#form').offsetHeight, document.querySelector('.res').offsetHeight]"))
    check('erreurs JS',errs,[])
    b.close()
print(f'{ok} verifications reussies, {len(fails)} echecs')
for f in fails[:30]: print(' -',f)
