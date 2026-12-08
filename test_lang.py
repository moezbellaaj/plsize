"""Tests of the FR | EN language switch of the bilingual PLSize file."""
import re, json, atexit
from playwright.sync_api import sync_playwright

U = 'file:///home/claude/bi/index.html'
LOG = []; ok = 0; fails = []
atexit.register(lambda: json.dump(LOG, open('/home/claude/valid/bi/log_langue.json', 'w'), ensure_ascii=False, default=str))


def check(n, g, e):
    global ok
    LOG.append([n, str(e), str(g), 'OK' if g == e else 'ÉCHEC'])
    if g == e: ok += 1
    else: fails.append(f'{n}: obtenu {g!r}, attendu {e!r}')


H1 = {'fr': "Taille d'échantillon en PLS-SEM", 'en': 'Sample size for PLS-SEM'}
TITLE = {'fr': "PLSize · Taille d'échantillon en PLS-SEM", 'en': 'PLSize · Sample Size for PLS-SEM'}
dig = lambda t: re.sub(r'[^0-9]', '', t)


def langs_script(lst):
    return f"Object.defineProperty(navigator,'languages',{{get:()=>{json.dumps(lst)}}});Object.defineProperty(navigator,'language',{{get:()=>{json.dumps(lst[0])}}});"


with sync_playwright() as p:
    b = p.chromium.launch()
    ext = []

    def newpage(locale='fr-FR', langs=None, block=False, vw=1366, vh=900, scheme='light'):
        ctx = b.new_context(locale=locale, viewport={'width': vw, 'height': vh}, color_scheme=scheme)
        if langs: ctx.add_init_script(langs_script(langs))
        if block: ctx.add_init_script("Object.defineProperty(window,'localStorage',{get(){throw new DOMException('blocked','SecurityError')}});")
        pg = ctx.new_page(); pg.errs = []
        pg.on('pageerror', lambda e: pg.errs.append(str(e)))
        pg.on('console', lambda m: pg.errs.append(m.text) if m.type == 'error' else None)
        pg.on('request', lambda r: ext.append(r.url) if not r.url.startswith(('file:', 'data:', 'blob:')) else None)
        return ctx, pg

    def state(pg):
        return dict(lang=pg.evaluate('document.documentElement.lang'), title=pg.title(), h1=pg.inner_text('h1'))

    # 1. detection from the browser language
    for loc, langs, exp in [('fr-FR', None, 'fr'), ('fr-CA', None, 'fr'), ('fr', None, 'fr'), ('en-US', None, 'en'), ('en-GB', None, 'en'),
                            ('de-DE', None, 'en'), ('ar-TN', None, 'en'), ('ar-TN', ['ar-TN', 'fr-FR', 'en'], 'fr'), ('de', ['de', 'en', 'fr'], 'en'),
                            ('it', ['it', 'es'], 'en'), ('FR-fr', ['FR-fr'], 'fr')]:
        ctx, pg = newpage(loc, langs); pg.goto(U); pg.wait_for_timeout(300)
        st = state(pg)
        check(f'détection {langs or loc}', st, dict(lang=exp, title=TITLE[exp], h1=H1[exp]))
        check(f'détection {langs or loc} : erreurs', pg.errs, [])
        ctx.close()

    # 2. URL parameter, case, invalid value, memory
    ctx, pg = newpage('fr-FR')
    pg.goto(U + '?lang=en'); pg.wait_for_timeout(300); check('?lang=en prioritaire sur navigateur fr', state(pg)['lang'], 'en')
    pg.goto(U); pg.wait_for_timeout(300); check('choix ?lang=en mémorisé', state(pg)['lang'], 'en')
    pg.goto(U + '?lang=FR'); pg.wait_for_timeout(300); check('?lang=FR (majuscules)', state(pg)['lang'], 'fr')
    pg.goto(U + '?lang=xx'); pg.wait_for_timeout(300); check('?lang=xx ignoré, choix mémorisé (fr)', state(pg)['lang'], 'fr')
    pg.goto(U + '?lang='); pg.wait_for_timeout(300); check('?lang= vide ignoré', state(pg)['lang'], 'fr')
    pg.goto(U + '?a=1&lang=en#x'); pg.wait_for_timeout(300); check('?lang avec autres paramètres et ancre', state(pg)['lang'], 'en')
    check('erreurs (paramètres URL)', pg.errs, [])
    ctx.close()
    ctx, pg = newpage('en-US')
    pg.goto(U); pg.wait_for_timeout(300)
    pg.evaluate("localStorage.setItem('plsLang','fr')"); pg.reload(); pg.wait_for_timeout(300)
    check('choix mémorisé prioritaire sur navigateur en', state(pg)['lang'], 'fr')
    pg.evaluate("localStorage.setItem('plsLang','zz')"); pg.reload(); pg.wait_for_timeout(300)
    check('choix mémorisé invalide ignoré', state(pg)['lang'], 'en')
    ctx.close()

    # 3. DOM integrity in each language
    for l in ['fr', 'en']:
        ctx, pg = newpage(); pg.goto(U + '?lang=' + l); pg.wait_for_timeout(300)
        check(f'{l} : modèles retirés', pg.locator('template').count(), 0)
        check(f'{l} : un seul outil', (pg.locator('#refOpen').count(), pg.locator('#form').count(), pg.locator('#refDlg').count()), (1, 1, 1))
        check(f'{l} : identifiants uniques', pg.evaluate("(()=>{const a=[...document.querySelectorAll('[id]')].map(e=>e.id);return a.length-new Set(a).size})()"), 0)
        check(f'{l} : boutons de langue', pg.evaluate("[...document.querySelectorAll('.lsw button')].map(b=>[b.textContent,b.getAttribute('aria-pressed'),b.getAttribute('aria-label'),b.lang])"),
              [['FR', str(l == 'fr').lower(), 'Français', 'fr'], ['EN', str(l == 'en').lower(), 'English', 'en']])
        check(f'{l} : nom du groupe', pg.get_attribute('.lsw', 'aria-label'), {'fr': 'Langue', 'en': 'Language'}[l])
        body = pg.inner_text('body')
        other = {'fr': ['Sample size', 'Settings', 'Power analysis', 'observations would'], 'en': ["Taille d'échantillon", 'Paramètres', 'Analyse de puissance', 'Règle des 10 fois']}[l]
        check(f'{l} : aucun texte de l autre langue', [t for t in other if t in body], [])
        pg.click('#refOpen'); pg.wait_for_timeout(150)
        cit = pg.inner_text('#refDlg .cit')
        check(f'{l} : citation', cit, {'fr': "Bellaaj, M. (2026). PLSize : taille d'échantillon en PLS-SEM (Version 1.0) [Logiciel]. Figshare. https://doi.org/10.6084/m9.figshare.35253841",
                                         'en': 'Bellaaj, M. (2026). PLSize: Sample size for PLS-SEM (Version 1.0) [Computer software]. Figshare. https://doi.org/10.6084/m9.figshare.35253841'}[l])
        check(f'{l} : 8 références', pg.locator('#refDlg .refs li').count(), 8)
        pg.keyboard.press('Escape')
        pg.click('.lsw [aria-pressed="true"]'); pg.wait_for_timeout(300)
        check(f'{l} : clic sur la langue active sans effet', (state(pg)['lang'], pg.evaluate('performance.getEntriesByType("navigation").length')), (l, 1))
        pg.evaluate('window.__mark=1'); pg.click('.lsw [aria-pressed="true"]'); pg.wait_for_timeout(300)
        check(f'{l} : pas de rechargement', pg.evaluate('window.__mark'), 1)
        check(f'{l} : erreurs', pg.errs, [])
        ctx.close()

    # 4. switching keeps every setting, the results and the interface state
    def setall(pg, l):
        def typ(i, v): pg.fill('#' + i, v); pg.dispatch_event('#' + i, 'input'); pg.wait_for_timeout(40)
        d = (lambda x: x.replace('.', ',')) if l == 'fr' else (lambda x: x)
        typ('kN', '7'); typ('formN', '9'); typ('pminN', d('0.17')); pg.click('[data-seg="eff"] [data-v="r2"]'); typ('r2N', d('0.3'))
        pg.click('[data-seg="alpha"] [data-v="0.01"]'); pg.click('[data-seg="pw"] [data-v="0.9"]'); pg.click('[data-seg="tails"] [data-v="2"]')
        pg.click('[data-seg="xv"] [data-v="k"]')

    def snap(pg):
        return dict(
            inputs=[pg.input_value('#' + i).replace(',', '.') for i in ['kN', 'formN', 'pminN', 'r2N', 'f2N', 'nN']],
            segs=pg.evaluate("[...document.querySelectorAll('[data-seg]')].map(g=>g.dataset.seg+'='+(g.querySelector('[aria-pressed=true]')||{dataset:{}}).dataset.v)"),
            mode=pg.evaluate("document.querySelector('[data-mode][aria-pressed=true]').dataset.mode"),
            view=pg.evaluate("document.querySelector('[data-view][aria-selected=true]').dataset.view"),
            vals=[dig(pg.locator('#v_' + m).evaluate('e=>e.firstChild.textContent')) for m in ['isr', 'pow', 'ten']] if pg.locator('#v_isr').count() else None)

    for l, nl in [('fr', 'en'), ('en', 'fr')]:
        for mode in ['plan', 'eval']:
            ctx, pg = newpage(); pg.goto(U + '?lang=' + l); pg.wait_for_timeout(300)
            setall(pg, l)
            if mode == 'eval':
                pg.click('[data-mode="eval"]'); pg.fill('#nN', '345'); pg.dispatch_event('#nN', 'input'); pg.wait_for_timeout(80)
            pg.click('.field:has(#pminN) .qb'); pg.select_option('#bGuide', 'prior'); pg.click('#just summary')
            before = snap(pg)
            pg.evaluate('window.scrollTo(0,420)'); pg.wait_for_timeout(100); y0 = pg.evaluate('scrollY')
            pg.evaluate("document.querySelector('.lsw [data-lang=\"%s\"]').click()" % nl); pg.wait_for_timeout(700)
            after = snap(pg)
            check(f'{l}->{nl} {mode} : langue', state(pg), dict(lang=nl, title=TITLE[nl], h1=H1[nl]))
            check(f'{l}->{nl} {mode} : paramètres et résultats identiques', after, before)
            check(f'{l}->{nl} {mode} : aide β min conservée', (pg.input_value('#bGuide'), pg.inner_text('#gTxt') != ''), ('prior', True))
            check(f'{l}->{nl} {mode} : aide β min restée ouverte', pg.is_visible('#bGuide'), True)
            check(f'{l}->{nl} {mode} : justification ouverte', pg.evaluate("document.getElementById('just').open"), True)
            check(f'{l}->{nl} {mode} : défilement conservé', abs(pg.evaluate('scrollY') - y0) <= 2, True)
            check(f'{l}->{nl} {mode} : focus sur le bouton de langue', pg.evaluate("document.activeElement.dataset.lang"), nl)
            check(f'{l}->{nl} {mode} : état temporaire effacé', pg.evaluate("sessionStorage.getItem('plsUI')"), None)
            pg.reload(); pg.wait_for_timeout(300)
            check(f'{l}->{nl} {mode} : choix mémorisé après rechargement', state(pg)['lang'], nl)
            check(f'{l}->{nl} {mode} : erreurs', pg.errs, [])
            ctx.close()

    # method pages: open reference table kept, view kept
    for l, nl in [('fr', 'en'), ('en', 'fr')]:
        for v in ['isr', 'pow', 'ten']:
            ctx, pg = newpage(); pg.goto(U + '?lang=' + l); pg.wait_for_timeout(300)
            pg.click(f'[data-view="{v}"]'); pg.wait_for_timeout(150)
            if v != 'ten': pg.click(f'details.tref[data-t="{v}"] summary'); pg.wait_for_timeout(100)
            pg.click(f'.lsw [data-lang="{nl}"]'); pg.wait_for_timeout(700)
            check(f'{l}->{nl} onglet {v} conservé', pg.evaluate("document.querySelector('[data-view][aria-selected=true]').dataset.view"), v)
            if v != 'ten': check(f'{l}->{nl} table {v} ouverte', pg.evaluate(f"document.querySelector('details.tref[data-t=\"{v}\"]').open"), True)
            check(f'{l}->{nl} onglet {v} : erreurs', pg.errs, [])
            ctx.close()

    # 5. URL parameter is updated when present
    ctx, pg = newpage(); pg.goto(U + '?lang=fr'); pg.wait_for_timeout(300)
    pg.click('.lsw [data-lang="en"]'); pg.wait_for_timeout(700)
    check('paramètre ?lang mis à jour', (pg.url.split('?')[1], state(pg)['lang']), ('lang=en', 'en'))
    pg.click('.lsw [data-lang="fr"]'); pg.wait_for_timeout(700)
    check('retour en français', (pg.url.split('?')[1], state(pg)['lang']), ('lang=fr', 'fr'))
    ctx.close()

    # 6. keyboard
    ctx, pg = newpage(); pg.goto(U + '?lang=fr'); pg.wait_for_timeout(300)
    pg.keyboard.press('Tab'); pg.keyboard.press('Tab')
    check('clavier : Tab atteint EN', pg.evaluate("document.activeElement.dataset.lang"), 'en')
    pg.keyboard.press('Enter'); pg.wait_for_timeout(700)
    check('clavier : Entrée change la langue', state(pg)['lang'], 'en')
    check('clavier : focus conservé sur EN', pg.evaluate("document.activeElement.dataset.lang"), 'en')
    ctx.close()

    # 7. storage blocked: tool works, switching still works through the URL
    for loc, exp in [('fr-FR', 'fr'), ('en-US', 'en')]:
        ctx, pg = newpage(loc, block=True); pg.goto(U); pg.wait_for_timeout(300)
        check(f'stockage bloqué {loc} : langue', state(pg)['lang'], exp)
        check(f'stockage bloqué {loc} : résultats', [dig(pg.inner_text('#v_' + m).split('\n')[0]) for m in ['isr', 'pow', 'ten']], ['155', '77', '30'])
        nl = 'en' if exp == 'fr' else 'fr'
        pg.click(f'.lsw [data-lang="{nl}"]'); pg.wait_for_timeout(700)
        check(f'stockage bloqué {loc} : changement de langue', (state(pg)['lang'], pg.url.endswith('lang=' + nl)), (nl, True))
        check(f'stockage bloqué {loc} : erreurs', [e for e in pg.errs if 'blocked' not in e], [])
        ctx.close()

    # 8. reset keeps the language
    for l in ['fr', 'en']:
        ctx, pg = newpage(); pg.goto(U); pg.wait_for_timeout(200); pg.click(f'.lsw [data-lang="{l}"]'); pg.wait_for_timeout(600)
        pg.click('#reset'); pg.wait_for_timeout(150); pg.reload(); pg.wait_for_timeout(300)
        check(f'{l} : réinitialisation sans changer la langue', state(pg)['lang'], l)
        ctx.close()

    # 9. layout of the header at all widths, light and dark
    def lum(c):
        v = [int(x) / 255 for x in re.findall(r'\d+', c)[:3]]
        v = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in v]
        return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2]
    ratio = lambda a, b: (max(lum(a), lum(b)) + 0.05) / (min(lum(a), lum(b)) + 0.05)
    for scheme in ['light', 'dark']:
        for l in ['fr', 'en']:
            for w in [320, 360, 390, 768, 1024, 1366, 1920]:
                ctx, pg = newpage(vw=w, scheme=scheme); pg.goto(U + '?lang=' + l); pg.wait_for_timeout(250)
                tag = f'{scheme} {l} {w}px'
                check(f'{tag} : pas de débordement horizontal', pg.evaluate('document.documentElement.scrollWidth<=innerWidth'), True)
                r = pg.evaluate("(()=>{const h=document.querySelector('.hero .wrap').getBoundingClientRect();return [...document.querySelectorAll('.lsw button,#refOpen')].map(e=>{const r=e.getBoundingClientRect();return [r.left>=h.left-1&&r.right<=h.right+1,Math.round(r.height),getComputedStyle(e).visibility]})})()")
                check(f'{tag} : boutons visibles, dans le bandeau, hauteur ≥ 40 px', all(a and hh >= 40 and vis == 'visible' for a, hh, vis in r), True)
                if w == 1366:
                    act = pg.evaluate("(()=>{const b=document.querySelector('.lsw [aria-pressed=true]'),c=getComputedStyle(b);return [c.color,c.backgroundColor]})()")
                    ina = pg.evaluate("getComputedStyle(document.querySelector('.lsw [aria-pressed=false]')).color")
                    check(f'{tag} : contraste bouton actif ≥ 4,5', ratio(*act) >= 4.5, True)
                    check(f'{tag} : contraste bouton inactif ≥ 4,5 (fond le plus clair du dégradé)', min(ratio(ina, 'rgb(15,61,94)'), ratio(ina, 'rgb(20,80,122)')) >= 4.5, True)
                if w in (360, 1366) and scheme == 'light':
                    pg.screenshot(path=f'/home/claude/bi/hdr_{l}_{w}.png', clip={'x': 0, 'y': 0, 'width': w, 'height': 220})
                check(f'{tag} : erreurs', pg.errs, [])
                ctx.close()

    check('aucune requête externe', ext, [])
    b.close()

print(f'{ok} ok {len(fails)} echecs')
for f in fails[:40]: print(' -', f)
