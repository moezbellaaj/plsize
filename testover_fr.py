from playwright.sync_api import sync_playwright
JS="""()=>{const bad=[];const chk=(el,box,tag)=>{const r=el.getBoundingClientRect(),b=box.getBoundingClientRect();if(r.width&&(r.right>b.right+1||r.left<b.left-1))bad.push(tag+': '+(el.className||el.tagName)+' '+(el.textContent||'').trim().slice(0,30)+' ['+Math.round(r.right-b.right)+'px]')};
document.querySelectorAll('.r').forEach(row=>row.querySelectorAll('*').forEach(e=>chk(e,row,'ligne')));
document.querySelectorAll('.rv').forEach(e=>{const n=e.querySelector('.rvn');if(n&&n.offsetWidth>e.clientWidth+1)bad.push('chiffre coupe: '+n.textContent)});
document.querySelectorAll('.grp').forEach(g=>g.querySelectorAll('.field *').forEach(e=>{if(e.offsetParent)chk(e,g,'param')}));
document.querySelectorAll('.card,.cardc,.mp').forEach(c=>c.querySelectorAll('*').forEach(e=>{if(e.offsetParent&&!e.closest('svg')&&!e.closest('.tip')&&!e.closest('.tw'))chk(e,c,'carte')}));
document.querySelectorAll('.modes2 button').forEach(bt=>bt.querySelectorAll('*').forEach(e=>chk(e,bt,'mode')));const t=document.querySelector('.tabs');if(t&&t.scrollWidth>t.clientWidth+1)bad.push('onglets defilent');
if(document.documentElement.scrollWidth>innerWidth)bad.push('page deborde');return bad}"""
cases=[('defaut',{}),('beta 0,01',{'pminN':'0,01'}),('k40 f2 0,01',{'kN':'40','f2N':'0,01'}),('form 40',{'formN':'40'}),('beta 0,99',{'pminN':'0,99'})]
evals=['10','200','100000']
tot=0;fails=[]
import atexit as _ae, json as _js
LOG=[]
_ae.register(lambda: _js.dump(LOG,open('/home/claude/valid/bi/log_affichage_fr.json','w'),ensure_ascii=False))
with sync_playwright() as p:
    b=p.chromium.launch()
    for w in [360,390,768,1024,1280,1366,1920]:
        pg=b.new_page(viewport={'width':w,'height':900},reduced_motion='reduce'); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto('file:///home/claude/bi/index.html?lang=fr'); pg.wait_for_timeout(400)
        for mode in ['plan','eval']:
            pg.click(f'[data-mode="{mode}"]'); pg.wait_for_timeout(100)
            for name,vals in cases:
                pg.click('#reset'); pg.wait_for_timeout(80)
                for k,v in vals.items(): pg.fill('#'+k,v); pg.dispatch_event('#'+k,'input')
                for N in (evals if mode=='eval' else [None]):
                    if N: pg.fill('#nN',N); pg.dispatch_event('#nN','input')
                    if mode=='eval' and N=='10': 
                        pass
                    for view in ['all','isr','pow','ten']:
                        pg.click(f'[data-view="{view}"]'); pg.evaluate("document.querySelectorAll('details.tref').forEach(d=>d.open=true)"); pg.wait_for_timeout(60)
                        bad=pg.evaluate(JS); tot+=1; LOG.append([f'{w}px, mode {mode}, {name}, N={N}, onglet {view}','aucun débordement','aucun' if not bad else '; '.join(bad[:3]),'OK' if not bad else 'ÉCHEC'])
                        if bad: fails.append(f'{w}px {mode} {name} N={N} {view}: {bad[:3]}')
                    pg.click('[data-view="all"]')
        if errs: fails.append(f'{w} erreurs JS {errs[:2]}')
        pg.close()
    b.close()
print(tot,'situations verifiees,',len(fails),'avec debordement')
for f in fails[:25]: print(' -',f)
