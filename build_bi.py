"""Builds the single bilingual PLSize file (FR | EN) from the verified French source
and the English file generated from it by en/make_en.py.
Every structural step is checked; any mismatch stops the build."""
import re, sys, subprocess, hashlib

FR_SRC = '/home/claude/v9b/index.html'
EN_SRC = '/home/claude/en/index.html'
OUT = '/home/claude/bi/index.html'

# 1. regenerate the English file from the current French source
subprocess.run([sys.executable, '/home/claude/en/make_en.py'], check=True)
fr = open(FR_SRC, encoding='utf-8').read()
en = open(EN_SRC, encoding='utf-8').read()


def need(cond, msg):
    if not cond:
        sys.exit('BUILD STOP: ' + msg)


# 2. language switch in the header of each language
SW = ('<div class="hact"><div class="lsw" role="group" aria-label="{g}">'
      '<button type="button" data-lang="fr" lang="fr" aria-label="Français" aria-pressed="{f}">FR</button>'
      '<button type="button" data-lang="en" lang="en" aria-label="English" aria-pressed="{e}">EN</button></div>')


def add_switch(s, group, cur, about):
    a = '    <button type="button" class="refbtn" id="refOpen"'
    need(s.count(a) == 1, 'refOpen ' + cur)
    s = s.replace(a, '    ' + SW.format(g=group, f=str(cur == 'fr').lower(), e=str(cur == 'en').lower())
                  + '<button type="button" class="refbtn" id="refOpen"')
    b = about + '</button>\n  </div>\n</header>'
    need(s.count(b) == 1, 'header end ' + cur)
    return s.replace(b, about + '</button></div>\n  </div>\n</header>')


fr = add_switch(fr, 'Langue', 'fr', 'À propos')
en = add_switch(en, 'Language', 'en', 'About')
# a single storage key for the shared settings
need(en.count("'plsCalc9en'") == 2, 'EN storage key')
en = en.replace("'plsCalc9en'", "'plsCalc9'")


def split(s):
    b = s.index('<body>')
    sc = s.index('<script>', b)
    se = s.index('</script>', sc)
    need(s.count('<script') == 1, 'one script')
    need(s[se:] == '</script>\n</body>\n</html>\n', 'file end')
    head, body, script = s[:b], s[b + len('<body>'):sc], s[sc + len('<script>'):se]
    styles = re.findall(r'<style>[\s\S]*?</style>', body)
    markup = re.sub(r'<style>[\s\S]*?</style>', '', body)
    return head, styles, markup, script


hf, sf, mf, jf = split(fr)
he, se_, me, je = split(en)
strip = lambda t: re.sub(r'/\*[\s\S]*?\*/', '', t)
need(len(sf) == len(se_) and all(strip(a) == strip(b) for a, b in zip(sf, se_)), 'body styles differ between languages')
need(strip(re.sub(r'<title>.*?</title>', '', hf.replace('lang="fr"', 'lang="en"'))) ==
     strip(re.sub(r'<title>.*?</title>', '', he)), 'heads differ between languages')
need(jf.startswith('\n{\n') and jf.rstrip().endswith('}') and je.startswith('\n{\n'), 'script wrapper')
need('</template>' not in mf + me and '</script' not in jf + je, 'unsafe sequences')

CSS = """<style>
/* sélecteur de langue */
.hact{display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.lsw{display:inline-flex;border:1px solid rgba(255,255,255,.35);border-radius:8px;overflow:hidden;background:rgba(255,255,255,.08)}
.lsw button{border:0;background:transparent;color:#d6e6f1;font-family:inherit;font-size:15px;font-weight:600;letter-spacing:.04em;padding:9px 12px;min-width:46px;cursor:pointer}
.lsw button+button{border-left:1px solid rgba(255,255,255,.35)}
.lsw button:hover{background:rgba(255,255,255,.18);color:#fff}
.lsw button[aria-pressed=true]{background:#fff;color:#0f3d5e;cursor:default}
.lsw button:focus-visible{outline:3px solid #fff;outline-offset:-3px;position:relative}
.lsw button[aria-pressed=true]:focus-visible{outline-color:#f2b84b}
</style>"""

head = hf.replace('<title>PLSize · Taille d\'échantillon en PLS-SEM</title>', '<title>PLSize</title>')
need(head.count('<title>PLSize</title>') == 1, 'title')
need(head.rstrip().endswith('</head>'), 'head end')
head = head.rstrip()[:-len('</head>')] + '\n' + '\n'.join(sf) + '\n' + CSS + '\n</head>\n'

BOOT = r"""
(()=>{
const LANGS=['fr','en'],KEY='plsLang',UIK='plsUI';
const TITLE={fr:"PLSize · Taille d'échantillon en PLS-SEM",en:'PLSize · Sample Size for PLS-SEM'};
const get=k=>{try{return localStorage.getItem(k)}catch(e){return null}};
const put=(k,v)=>{try{localStorage.setItem(k,v);return localStorage.getItem(k)===v}catch(e){return false}};
let q=null;try{q=(new URLSearchParams(location.search).get('lang')||'').toLowerCase()}catch(e){}
let lang=LANGS.includes(q)?q:null;
if(lang)put(KEY,lang);
if(!lang){const s=get(KEY);if(LANGS.includes(s))lang=s}
if(!lang){const n=(navigator.languages&&navigator.languages.length?[...navigator.languages]:[navigator.language||'']).map(x=>String(x).toLowerCase().slice(0,2));lang=n.find(x=>LANGS.includes(x))||'en'}
document.documentElement.lang=lang;document.title=TITLE[lang];
const tpl=document.getElementById('tpl-'+lang);
document.body.insertBefore(tpl.content.cloneNode(true),tpl);
document.querySelectorAll('template[id^="tpl-"]').forEach(t=>t.remove());
APP[lang]();
/* état d'interface conservé lors du changement de langue */
let ui=null;try{ui=JSON.parse(sessionStorage.getItem(UIK)||'null');sessionStorage.removeItem(UIK)}catch(e){}
if(ui&&typeof ui==='object'){
  const g=document.getElementById('bGuide');if(g&&['pilot','prior','none'].includes(ui.guide)){g.value=ui.guide;g.dispatchEvent(new Event('change'))}
  const j=document.getElementById('just');if(j&&ui.just)j.open=true;
  document.querySelectorAll('details.tref').forEach(d=>{if(ui.tref&&ui.tref[d.dataset.t])d.open=true});
  if(Array.isArray(ui.help))ui.help.forEach(id=>{const q=document.querySelector('.qb[aria-controls="'+String(id).replace(/[^\w-]/g,'')+'"]');if(q&&q.getAttribute('aria-expanded')==='false')q.click()});
  const y=+ui.y||0;requestAnimationFrame(()=>requestAnimationFrame(()=>{window.scrollTo(0,y);const b=document.querySelector('.lsw [aria-pressed="true"]');if(b&&ui.focus)b.focus({preventScroll:true})}));
}
document.querySelectorAll('.lsw [data-lang]').forEach(b=>b.addEventListener('click',()=>{
  const nl=b.dataset.lang;if(nl===lang||!LANGS.includes(nl))return;
  const tr={};document.querySelectorAll('details.tref').forEach(d=>tr[d.dataset.t]=d.open);
  const g=document.getElementById('bGuide'),j=document.getElementById('just');
  try{sessionStorage.setItem(UIK,JSON.stringify({y:window.scrollY,guide:g?g.value:'',just:!!(j&&j.open),tref:tr,help:[...document.querySelectorAll('.helpb:not([hidden])')].map(h=>h.id),focus:true}))}catch(e){}
  const saved=put(KEY,nl);
  let u=null;try{u=new URL(location.href)}catch(e){}
  if(u&&(!saved||u.searchParams.has('lang'))){u.searchParams.set('lang',nl);location.replace(u.href)}else location.reload();
}));
})();
"""


def fn(js):
    return 'function(){' + js + '}'


html = (head + '<body>\n'
        + '<template id="tpl-fr">' + mf + '</template>\n'
        + '<template id="tpl-en">' + me + '</template>\n'
        + '<script>\nconst APP={\nfr:' + fn(jf) + ',\nen:' + fn(je) + '\n};\n' + BOOT + '</script>\n</body>\n</html>\n')
html = html.replace('<html lang="fr">', '<html lang="fr">', 1)
need(html.count('<html lang="fr">') == 1, 'html lang')
open(OUT, 'w', encoding='utf-8').write(html)
print('OK', len(html), hashlib.sha256(html.encode()).hexdigest()[:16])
