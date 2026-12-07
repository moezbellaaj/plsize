import random,json,re
from playwright.sync_api import sync_playwright
random.seed(7);states=[]
for i in range(150):
    states.append(dict(pmin=random.choice([0.01,0.05,0.13,0.2,0.27,0.4,0.62,0.99]),k=random.randint(1,40),form=random.choice([0,2,8,40]),alpha=random.choice([0.01,0.05,0.1]),f2=random.choice([0.01,0.02,0.15,0.35,1]),r2=random.choice([0.01,0.1,0.25,0.95]),eff=random.choice(['f2','r2']),pw=random.choice([0.8,0.9,0.95]),tails=random.choice([1,2]),N=random.choice([10,57,200,1000,100000]),mode=random.choice(['plan','eval']),view='all',xv='pmin'))
dig=lambda t:re.sub(r'[^0-9]','',t)
res={}
with sync_playwright() as p:
    b=p.chromium.launch()
    for lang,path,key in [('fr','bi/index.html?lang=fr','plsCalc9'),('en','bi/index.html?lang=en','plsCalc9')]:
        pg=b.new_page();pg.goto(f'file:///home/claude/{path}');pg.wait_for_timeout(300);out=[]
        for st in states:
            pg.evaluate(f"localStorage.setItem('{key}',JSON.stringify({json.dumps(st)}))");pg.reload();pg.wait_for_timeout(60)
            out.append([dig(pg.locator('#v_'+m).evaluate('e=>e.firstChild.textContent')) for m in ['isr','pow','ten']])
        res[lang]=out
    b.close()
diff=[i for i in range(len(states)) if res['fr'][i]!=res['en'][i]]
print(len(states),'etats compares, ecarts:',len(diff),[ (states[i],res['fr'][i],res['en'][i]) for i in diff[:3]])
import json as _j
_j.dump([[f"état {i+1} : "+_j.dumps(states[i],ensure_ascii=False),'FR = EN : '+'/'.join(res['fr'][i]),'EN : '+'/'.join(res['en'][i]),'OK' if res['fr'][i]==res['en'][i] else 'ÉCHEC'] for i in range(len(states))],open('/home/claude/valid/bi/log_parite.json','w'),ensure_ascii=False)
