from playwright.sync_api import sync_playwright
num=lambda t:''.join(c for c in t if c.isdigit() or c==',')
ok=0;fails=[];log=[]
import atexit as _ae, json as _js
LOG=[]
_ae.register(lambda: _js.dump(LOG,open('/home/claude/valid/bi/log_saisies_en.json','w'),ensure_ascii=False,default=str))
def check(n,g,e):
    global ok
    LOG.append([n,str(e),str(g),'OK' if g==e else 'ÉCHEC'])
    if g==e: ok+=1
    else: fails.append(f'{n}: {g!r} != {e!r}')
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1366,'height':900}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    EXT=[]; pg.on('request',lambda r: EXT.append(r.url) if not r.url.startswith(('file:','data:')) else None)
    pg.goto('file:///home/claude/bi/index.html?lang=en'); pg.wait_for_timeout(500)
    check('aucune requête externe au chargement (polices intégrées)',EXT,[])
    check('polices Inter et Gelasio chargées',pg.evaluate("Promise.all([document.fonts.load('600 20px Gelasio'),document.fonts.load('400 16px Inter')]).then(r=>r.map(x=>x.length))"),[1,1])
    v=lambda: tuple(num(pg.locator(f'#v_{m} .rvn').inner_text()) for m in ['isr','pow','ten'])
    def typ(id,t):
        el=pg.locator('#'+id); el.click(); pg.keyboard.press('Control+A'); pg.keyboard.press('Delete')
        if t: pg.keyboard.type(t)
        pg.wait_for_timeout(40)
    base=v()
    bad={'pminN':['','abc','-0,2','0','1','1,5','0,2,3','1e-1','..'],'kN':['','0','2,5','-3','41','trois'],'formN':['-1','41','1,5'],'f2N':['0','1,5','x'],'r2N':[]}
    for id,lst in bad.items():
        for t in lst:
            typ(id,t); inv=pg.get_attribute('#'+id,'aria-invalid'); msg=pg.inner_text('#'+id.replace('N','E')) if pg.locator('#'+id.replace('N','E')).count() else ''
            check(f'{id} refuse « {t} »',inv,'true'); check(f'{id} message « {t} »',len(msg)>10,True); log.append((id,t,'refusé',msg[:60]))
            r1=v(); pg.locator('#'+id).blur(); pg.wait_for_timeout(40); rest=pg.input_value('#'+id)
            check(f'{id} « {t} » : champ restauré',pg.get_attribute('#'+id,'aria-invalid'),None)
            typ(id,rest); check(f'{id} « {t} » : résultats = dernière valeur valide ({rest})',v(),r1)
        pg.click('#reset'); pg.wait_for_timeout(60)
    good=[('pminN',' 0,25 ',('99','77','30')),('pminN','0.25',('99','77','30')),('pminN','.25',('99','77','30')),('pminN','0,2',base),('kN',' 5 ',None),('kN','3',base)]
    for id,t,exp in good:
        typ(id,t); check(f'{id} accepte « {t} »',pg.get_attribute('#'+id,'aria-invalid'),None)
        if exp: check(f'{id} valeur « {t} »',v(),exp)
        log.append((id,t,'accepté',''))
    # flèches clavier et boutons
    pg.locator('#kN').focus(); pg.keyboard.press('ArrowUp'); pg.wait_for_timeout(40); check('flèche haut k',pg.input_value('#kN'),'4'); pg.keyboard.press('ArrowDown'); pg.wait_for_timeout(40)
    pg.locator('#kN').fill('1'); pg.dispatch_event('#kN','input'); check('bouton − désactivé à 1',pg.locator('[data-step="k"][data-d="-1"]').is_disabled(),True); pg.locator('#kN').fill('3'); pg.dispatch_event('#kN','input')
    # N en mode évaluation avec espace de milliers
    pg.click('[data-mode="eval"]'); typ('nN','1 000'); check('N « 1 000 » accepté',pg.get_attribute('#nN','aria-invalid'),None); typ('nN','1,000'); check('N « 1,000 » accepté',(pg.get_attribute('#nN','aria-invalid'),pg.locator('#v_ten').evaluate('e=>e.firstChild.textContent')),(None,'100')); typ('nN','10,000'); check('N « 10,000 » = 10000',pg.locator('#v_ten').evaluate('e=>e.firstChild.textContent'),'1,000'); typ('nN','1,0000'); check('N « 1,0000 » refusé',pg.get_attribute('#nN','aria-invalid'),'true'); typ('nN','5'); check('N 5 refusé',pg.get_attribute('#nN','aria-invalid'),'true'); typ('nN','200')
    pg.click('[data-mode="plan"]')
    # stockage corrompu
    pg.evaluate("localStorage.setItem('plsCalc9','{pas du json')"); pg.reload(); pg.wait_for_timeout(400); check('stockage corrompu -> défauts',v(),('155','77','30'))
    pg.evaluate("localStorage.setItem('plsCalc9',JSON.stringify({pmin:7,k:-2,alpha:0.33,pw:'x',view:'zzz',mode:'??'}))"); pg.reload(); pg.wait_for_timeout(400); check('valeurs aberrantes -> défauts',v(),('155','77','30'))
    # clavier : tout est atteignable avec Tab
    pg.evaluate("localStorage.clear()"); pg.reload(); pg.wait_for_timeout(400)
    seen=set()
    for i in range(80):
        pg.keyboard.press('Tab'); seen.add(pg.evaluate("document.activeElement.id||document.activeElement.dataset.mode||document.activeElement.dataset.view||document.activeElement.className"))
    check('clavier atteint modes, champs, onglets',all(x in seen for x in ['plan','eval','kN','pminN','f2N','all']),True)
    # mode sombre et impression
    pg.emulate_media(color_scheme='dark'); pg.reload(); pg.wait_for_timeout(300); check('mode sombre sans erreur',v(),('155','77','30'))
    pg.emulate_media(media='print'); pg.wait_for_timeout(200); check('impression sans débordement',pg.evaluate('document.documentElement.scrollWidth<=innerWidth'),True)
    check('erreurs JS',errs,[]); b.close()
print(ok,'ok',len(fails),'echecs'); [print(' -',f) for f in fails]
import json; json.dump(log,open('inputs.json','w'),ensure_ascii=False)
