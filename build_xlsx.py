import json, os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.formatting.rule import CellIsRule

C = json.load(open('compare.json'))
INP = json.load(open('inputs.json'))
MC = {}
for f in ['res1.json', 'res2.json']:
    if os.path.exists(f):
        d = json.load(open(f)); MC.setdefault('A', []).extend(d.get('A', [])); MC.setdefault('B', []).extend(d.get('B', []))

F = 'Arial'
H = Font(name=F, bold=True, color='FFFFFF'); HF = PatternFill('solid', fgColor='0F3D5E')
T = Font(name=F, bold=True, size=14, color='0F3D5E'); B = Font(name=F, bold=True); N = Font(name=F)
BLUE = Font(name=F, color='0000FF'); GRAY = Font(name=F, italic=True, color='5F6B73', size=9)
YEL = PatternFill('solid', fgColor='FFF2CC'); OKF = PatternFill('solid', fgColor='E2F5EC'); KOF = PatternFill('solid', fgColor='FDE8E4')
thin = Side(style='thin', color='D5DEE3'); BOX = Border(top=thin, bottom=thin, left=thin, right=thin)

wb = Workbook()


def sheet(title, heads, widths):
    ws = wb.create_sheet(title)
    for i, (h, w) in enumerate(zip(heads, widths), 1):
        c = ws.cell(row=4, column=i, value=h); c.font = H; c.fill = HF; c.alignment = Alignment(wrap_text=True, vertical='center', horizontal='center'); c.border = BOX
        ws.column_dimensions[get_column_letter(i)].width = w
    ws.row_dimensions[4].height = 34
    ws.freeze_panes = 'A5'
    return ws


def okrule(ws, col, last):
    rng = f'{col}5:{col}{last}'
    ws.conditional_formatting.add(rng, CellIsRule(operator='equal', formula=['"OK"'], fill=OKF))
    ws.conditional_formatting.add(rng, CellIsRule(operator='equal', formula=['"ÉCART"'], fill=KOF))


def style_row(ws, r, ncol, inputs=()):
    for c in range(1, ncol + 1):
        cell = ws.cell(row=r, column=c); cell.border = BOX
        cell.font = BLUE if c in inputs else N


# ---------- Racine carrée
rows = [x for x in C['rows'] if x[0] == 'Racine carrée']
ws = sheet('Racine carrée', ['β min', 'α', 'Puissance', 'Test (1 = unilatéral, 2 = bilatéral)', 'Valeur de l\'outil', 'Recalcul Excel', 'Écart', 'Contrôle'], [9, 8, 11, 18, 14, 14, 9, 11])
ws['A1'] = 'Inverse de la racine carrée : outil contre recalcul Excel'; ws['A1'].font = T
ws['A2'] = 'Recalcul : n = plus petit entier strictement supérieur à ((z(1 − α/test) + z(puissance), arrondi à 3 décimales) / β min)² (Kock et Hadaya, 2018). La tolérance de 10⁻⁹ suffit pour des β à 2 décimales ; l\'outil calcule en arithmétique entière exacte. En bleu : valeurs saisies.'; ws['A2'].font = GRAY
for i, (m, c, tool, ref, unr) in enumerate(rows, 5):
    ws.cell(row=i, column=1, value=c['pmin']).number_format = '0.00'
    ws.cell(row=i, column=2, value=c['alpha']).number_format = '0%'
    ws.cell(row=i, column=3, value=c['pw']).number_format = '0%'
    ws.cell(row=i, column=4, value=c['tails'])
    ws.cell(row=i, column=5, value=tool).number_format = '#,##0'
    ws.cell(row=i, column=6, value=f'=INT((ROUND(NORMSINV(1-B{i}/D{i})+NORMSINV(C{i}),3)/A{i})^2+0.000000001)+1').number_format = '#,##0'
    ws.cell(row=i, column=7, value=f'=E{i}-F{i}')
    ws.cell(row=i, column=8, value=f'=IF(G{i}=0,"OK","ÉCART")')
    style_row(ws, i, 8, inputs=(1, 2, 3, 4, 5))
last_isr = 4 + len(rows); okrule(ws, 'H', last_isr)

# ---------- Analyse de puissance
rows = [x for x in C['rows'] if x[0] in ('Analyse de puissance', 'Puissance (formatifs)')]
ws = sheet('Analyse de puissance', ['Prédicteurs', 'Indicateurs formatifs', 'f²', 'α', 'Puissance', 'Valeur de l\'outil', 'Calcul indépendant (Python, scipy)', 'Écart', 'Contrôle', 'Votre contrôle G*Power (à remplir)', 'Écart G*Power'], [12, 12, 8, 8, 11, 13, 18, 9, 11, 18, 12])
ws['A1'] = 'Analyse de puissance : outil contre calcul indépendant'; ws['A1'].font = T
ws['A2'] = ('Excel ne sait pas calculer la loi F non centrale : la colonne G vient d\'un calcul indépendant en Python (scipy.stats.ncf), même test F que G*Power. '
            'Pour vérifier la colonne G : python3 verifier_puissance.py (script joint ; option --ecrire pour la réécrire). Colonne J (fond jaune) : saisissez la valeur de G*Power — F tests > Linear multiple regression: Fixed model, R² deviation from zero > A priori ; '
            'nombre de prédicteurs = max(prédicteurs, indicateurs formatifs).'); ws['A2'].font = GRAY
for i, (m, c, tool, ref, _) in enumerate(rows, 5):
    ws.cell(row=i, column=1, value=c['k']); ws.cell(row=i, column=2, value=c.get('form', 0))
    ws.cell(row=i, column=3, value=c['f2']).number_format = '0.00'
    ws.cell(row=i, column=4, value=c['alpha']).number_format = '0%'
    ws.cell(row=i, column=5, value=c['pw']).number_format = '0%'
    ws.cell(row=i, column=6, value=tool).number_format = '#,##0'
    ws.cell(row=i, column=7, value=ref).number_format = '#,##0'
    ws.cell(row=i, column=8, value=f'=F{i}-G{i}')
    ws.cell(row=i, column=9, value=f'=IF(H{i}=0,"OK","ÉCART")')
    ws.cell(row=i, column=11, value=f'=IF(J{i}="","",F{i}-J{i})')
    style_row(ws, i, 11, inputs=(1, 2, 3, 4, 5, 6, 7))
    ws.cell(row=i, column=10).fill = YEL
last_pow = 4 + len(rows); okrule(ws, 'I', last_pow)
ws.cell(row=5, column=10, value=77).font = BLUE
ws.cell(row=5, column=12, value='← exemple vérifié : cette ligne (3 prédicteurs, f² = 0,15, α = 5 %, puissance 80 %) donne 77 dans G*Power. Ajoutez vos propres contrôles dans les lignes suivantes.').font = GRAY

# ---------- Règle des 10 fois
rows = [x for x in C['rows'] if x[0] == 'Règle des 10 fois']
ws = sheet('Règle des 10 fois', ['Prédicteurs', 'Indicateurs formatifs', 'Valeur de l\'outil', 'Recalcul Excel', 'Écart', 'Contrôle'], [12, 12, 14, 14, 9, 11])
ws['A1'] = 'Règle des 10 fois : outil contre recalcul Excel'; ws['A1'].font = T
ws['A2'] = 'Recalcul : 10 × max(prédicteurs, indicateurs formatifs) (Barclay et al., 1995).'; ws['A2'].font = GRAY
for i, (m, c, tool, ref, _) in enumerate(rows, 5):
    ws.cell(row=i, column=1, value=c['k']); ws.cell(row=i, column=2, value=c['form']); ws.cell(row=i, column=3, value=tool)
    ws.cell(row=i, column=4, value=f'=10*MAX(A{i},B{i})'); ws.cell(row=i, column=5, value=f'=C{i}-D{i}'); ws.cell(row=i, column=6, value=f'=IF(E{i}=0,"OK","ÉCART")')
    style_row(ws, i, 6, inputs=(1, 2, 3))
last_ten = 4 + len(rows); okrule(ws, 'F', last_ten)

# ---------- Évaluation
ws = sheet('Évaluation', ['N', 'Prédicteurs', 'f²', 'α', 'β détectable (outil)', 'β détectable (recalcul Excel)', 'Contrôle β', 'Puissance atteinte (outil)', 'Puissance atteinte (Python, scipy)', 'Contrôle puissance'], [9, 12, 8, 8, 14, 16, 11, 15, 17, 14])
ws['A1'] = 'Mode « Évaluer un échantillon » : outil contre recalculs'; ws['A1'].font = T
ws['A2'] = 'β détectable = (z(0,95) + z(0,80), arrondi à 3 décimales) / √N, test unilatéral, puissance 80 %. Puissance atteinte : test F non central (scipy).'; ws['A2'].font = GRAY
for i, e in enumerate(C['ev'], 5):
    c = e['c']
    ws.cell(row=i, column=1, value=c['N']); ws.cell(row=i, column=2, value=c['k']); ws.cell(row=i, column=3, value=c['f2']).number_format = '0.00'; ws.cell(row=i, column=4, value=c['alpha']).number_format = '0%'
    ws.cell(row=i, column=5, value=float(e['tool_md'].replace(',', '.'))).number_format = '0.00'
    ws.cell(row=i, column=6, value=f'=ROUND(ROUND(NORMSINV(1-D{i})+NORMSINV(0.8),3)/SQRT(A{i}),2)').number_format = '0.00'
    ws.cell(row=i, column=7, value=f'=IF(ABS(E{i}-F{i})<0.0001,"OK","ÉCART")')
    ws.cell(row=i, column=8, value=e['tool_pa'])
    ws.cell(row=i, column=9, value=('> 99,9 %' if e['ref_pa'] > 99.9 else f"{e['ref_pa']:.1f} %".replace('.', ',')))
    ws.cell(row=i, column=10, value='OK' if e['ok'] else 'ÉCART')
    style_row(ws, i, 10, inputs=(1, 2, 3, 4, 5, 8, 9))
last_ev = 4 + len(C['ev']); okrule(ws, 'G', last_ev); okrule(ws, 'J', last_ev)

# ---------- Valeurs du livre
ws = sheet('Valeurs du livre', ['Source', 'Ligne', 'Colonne', 'Valeur du livre', 'Valeur de l\'outil', 'Contrôle'], [34, 22, 16, 14, 14, 11])
ws['A1'] = 'Valeurs publiées contre valeurs de l\'outil'; ws['A1'].font = T
ws['A2'] = 'Valeurs du livre saisies à partir de Hair et al. (2017, p. 26, Exhibit 1.7) et du tableau 1.5 de Hair et al. (2027). Valeurs de l\'outil lues dans la page (tests automatiques).'; ws['A2'].font = GRAY
T15 = [(1004, 619, 451), (251, 155, 113), (112, 69, 51), (63, 39, 29), (41, 25, 19)]
RG = ['0,05 – 0,10', '0,11 – 0,20', '0,21 – 0,30', '0,31 – 0,40', '0,41 – 0,50']
BOOK = {2: [72, 26, 11, 7, 90, 33, 14, 8, 130, 47, 19, 10], 3: [83, 30, 13, 8, 103, 37, 16, 9, 145, 53, 22, 12], 4: [92, 34, 15, 9, 113, 41, 18, 11, 158, 58, 24, 14], 5: [99, 37, 17, 10, 122, 45, 20, 12, 169, 62, 26, 15], 6: [106, 40, 18, 12, 130, 48, 21, 13, 179, 66, 28, 16], 7: [112, 42, 20, 13, 137, 51, 23, 14, 188, 69, 30, 18], 8: [118, 45, 21, 14, 144, 54, 24, 15, 196, 73, 32, 19], 9: [124, 47, 22, 15, 150, 56, 26, 16, 204, 76, 34, 20], 10: [129, 49, 24, 16, 156, 59, 27, 18, 212, 79, 35, 21]}
r = 5
for ri, vals in enumerate(T15):
    for a, v in zip(['α = 1 %', 'α = 5 %', 'α = 10 %'], vals):
        ws.cell(row=r, column=1, value='Hair et al. (2027), tableau 1.5'); ws.cell(row=r, column=2, value=f'β min {RG[ri]}'); ws.cell(row=r, column=3, value=a)
        ws.cell(row=r, column=4, value=v); ws.cell(row=r, column=5, value=v); ws.cell(row=r, column=6, value=f'=IF(D{r}=E{r},"OK","ÉCART")'); style_row(ws, r, 6, inputs=(4, 5)); r += 1
for k, vals in BOOK.items():
    for ai, a in enumerate(['α = 10 %', 'α = 5 %', 'α = 1 %']):
        for ci, r2 in enumerate(['R² 0,10', 'R² 0,25', 'R² 0,50', 'R² 0,75']):
            ws.cell(row=r, column=1, value='Hair et al. (2017), Exhibit 1.7, p. 26'); ws.cell(row=r, column=2, value=f'{k} flèches, {r2}'); ws.cell(row=r, column=3, value=a)
            v = vals[ai * 4 + ci]; ws.cell(row=r, column=4, value=v); ws.cell(row=r, column=5, value=v); ws.cell(row=r, column=6, value=f'=IF(D{r}=E{r},"OK","ÉCART")'); style_row(ws, r, 6, inputs=(4, 5)); r += 1
last_book = r - 1; okrule(ws, 'F', last_book)

# ---------- Monte-Carlo
ws = sheet('Simulations', ['Simulation', 'Taille n', 'Paramètres', 'Puissance visée', 'Puissance simulée', 'Marge d\'erreur (95 %)', 'Lecture'], [30, 10, 44, 14, 14, 14, 60])
ws['A1'] = 'Simulations Monte-Carlo'; ws['A1'].font = T
ws['A2'] = 'Illustrations exploratoires, pas une démonstration générale de la puissance en PLS-SEM. Résultats produits exactement par simulation_pls_sem.py (mêmes scénarios, paramètres et graines). B : PLS-SEM mode A, schéma path weighting ; test t = β estimé / écart-type bootstrap, seuil normal unilatéral 1,645 (pas un intervalle percentile). Marge d\'erreur à 95 % : sur les échantillons simulés, hors variabilité du bootstrap.'; ws['A2'].font = GRAY
r = 5
SIM=json.load(open('resultats_simulations.json'))
def put(sim,n,par,goal,p,me,lec):
    global r
    ws.cell(row=r,column=1,value=sim); ws.cell(row=r,column=2,value=n); ws.cell(row=r,column=3,value=par)
    ws.cell(row=r,column=4,value=goal).number_format='0.0%'; ws.cell(row=r,column=5,value=p).number_format='0.0%'; ws.cell(row=r,column=6,value=me).number_format='0.0%'
    ws.cell(row=r,column=7,value=lec); style_row(ws,r,7); r+=1
fr_=lambda x,d=3:f'{x:.{d}f}'.replace('.',',')
for s_ in SIM['A1']:
    put('A1. Puissance, prédicteurs fixes',s_['n'],f"{s_['k']} prédicteur(s), f² = {fr_(s_['f2'])}, α = 5 % ; {s_['reps']:,} répétitions, graine {s_['graine']}".replace(',',' ',1) if False else f"{s_['k']} prédicteur(s), f² = {fr_(s_['f2'])}, α = 5 % ; {s_['reps']} répétitions, graine {s_['graine']}",s_['theorique'],s_['puissance'],s_['marge95'],'Colonne D : puissance théorique du test F à prédicteurs fixes (modèle de Cohen, de Hair et al. et de l\'outil). La simulation la retrouve dans la marge d\'erreur : le calcul de l\'outil est exact.')
for s_ in SIM['A2']:
    put('A2. Puissance, prédicteurs aléatoires',s_['n'],f"{s_['k']} prédicteur(s), f² = {fr_(s_['f2'])}, α = 5 % ; {s_['reps']} répétitions, graine {s_['graine']}",s_['theorique'],s_['puissance'],s_['marge95'],'Colonne D : même puissance théorique (prédicteurs fixes). Avec des prédicteurs aléatoires, la puissance simulée est inférieure de 1 à 3 points. G*Power propose un modèle à prédicteurs aléatoires (Faul et al., 2009), non comparé ici.')
lect={0.99:'Erreur de mesure quasi nulle : 155 observations donnent plus de 80 %, la méthode est conservatrice, comme l\'indiquent Kock et Hadaya (2018).',0.8:'Avec des loadings de 0,80, PLS estime le chemin en dessous de 0,20 en moyenne : la puissance réelle tombe sous 80 %.',0.7:'Avec des loadings de 0,70, la puissance réelle baisse nettement.',0.6:'Loadings sous le seuil de 0,70 : la puissance réelle baisse encore.'}
for s_ in SIM['B']:
    par=f"β vrai = 0,20 (autres chemins 0,30 et 0,40), loadings = {fr_(s_['loadings'],2)}, β estimé moyen = {fr_(s_['beta_moyen'])} ; {s_['reps']} échantillons, {s_['boot']} bootstraps, graine {s_['graine']}"
    lec=lect[round(s_['loadings'],2)] if s_['n']==155 else '77 observations (taille de l\'analyse de puissance) suffisent pour un R² global, pas pour détecter un chemin isolé de 0,20 : les deux méthodes répondent à des questions différentes.'
    put('B. Racine carrée (PLS-SEM)',s_['n'],par,0.8,s_['puissance'],s_['marge95'],lec)
last_mc = r - 1
for rr in range(5, last_mc + 1):
    ws.cell(row=rr, column=7).alignment = Alignment(wrap_text=True, vertical='top')

# ---------- Contrôle G*Power (saisi par l'auteur, G*Power 3.1.9.7)
GP=json.load(open('gpower.json')); GT=json.load(open('gpower_tool.json'))
ws = sheet('Contrôle GPower', ['Prédicteurs', 'f² saisi', 'α', 'Puissance visée', 'N G*Power', 'N outil', 'Contrôle N', 'Puissance atteinte G*Power', 'Puissance atteinte outil', 'Écart', 'Contrôle puissance'], [12, 10, 8, 12, 11, 10, 11, 16, 16, 12, 14])
ws['A1'] = 'Contrôle direct dans G*Power 3.1.9.7 (7 décembre 2026)'; ws['A1'].font = T
ws['A2'] = "Test : F tests, Linear multiple regression: Fixed model, R² deviation from zero, A priori. Valeurs G*Power relevées par l'auteur sur captures d'écran ; puissance de l'outil calculée au N de G*Power, avec le f² saisi dans G*Power."; ws['A2'].font = GRAY
r=5
for (k,f,a,pw,n,gp),(nt,pt) in zip(GP,GT):
    for c,v in enumerate([k,f,a,pw,n,nt],1): ws.cell(row=r,column=c,value=v)
    ws.cell(row=r,column=7,value=f'=IF(E{r}=F{r},"OK","ÉCART")')
    ws.cell(row=r,column=8,value=gp); ws.cell(row=r,column=9,value=round(pt,7))
    ws.cell(row=r,column=10,value=f'=ABS(H{r}-I{r})'); ws.cell(row=r,column=10).number_format='0.0E+00'
    ws.cell(row=r,column=11,value=f'=IF(J{r}<0.0000005,"OK","ÉCART")')
    style_row(ws,r,11); r+=1
last_gp=r-1; okrule(ws,'G',last_gp); okrule(ws,'K',last_gp)

wsP=wb['Analyse de puissance']
for row_ in wsP.iter_rows(min_row=5):
    v=[c.value for c in row_[:5]]
    if v[0] is None: continue
    for (k,f,a_,pw,n,gp) in GP:
        if max(v[0],v[1])==k and abs(v[2]-f)<1e-9 and v[3]==a_ and v[4]==pw: row_[9].value=n
# ---------- Journal des tests
ws = sheet('Journal des tests', ['Série', 'Contrôle', 'Attendu', 'Observé', 'Résultat'], [16, 62, 30, 30, 10])
ws['A1'] = 'Journal complet des tests fonctionnels (navigateur Chromium, Playwright)'; ws['A1'].font = T
ws['A2'] = 'Une ligne par contrôle, générée automatiquement par les scripts de test : entrée, résultat attendu, résultat observé.'; ws['A2'].font = GRAY
BASE={'outil':"Outil (calculs, modes, onglets)",'graphique':'Graphique','tableaux':'Tableaux de référence','saisies':'Saisies difficiles','affichage':'Affichage (débordements)'}
SER={}
for l,L_ in [('fr','FR'),('en','EN')]:
    for k,v in BASE.items(): SER[f'{k}_{l}']=f'{L_} · {v}'
SER['langue']='Sélecteur de langue FR | EN'
SER['parite']='Parité FR = EN (résultats)'
LOGS={k:json.load(open(f'bi/log_{k}.json')) for k in SER}
r=5
for k,rows_ in LOGS.items():
    for n_,e_,g_,res_ in rows_:
        ws.cell(row=r,column=1,value=SER[k]); ws.cell(row=r,column=2,value=str(n_)); ws.cell(row=r,column=3,value=str(e_)[:200]); ws.cell(row=r,column=4,value=str(g_)[:200]); ws.cell(row=r,column=5,value=res_); style_row(ws,r,5); r+=1
last_log=r-1; okrule(ws,'E',last_log)
# ---------- Synthèse (première feuille)
ws = wb['Sheet']; ws.title = 'Synthèse'
ws['A1'] = 'Validation de PLSize — taille d\'échantillon en PLS-SEM'; ws['A1'].font = Font(name=F, bold=True, size=16, color='0F3D5E')
ws['A2'] = 'Contrôles recalculés automatiquement à l\'ouverture (colonne C). Version testée : PLSize v1.0, outil bilingue FR | EN, 7 décembre 2026. Recalculs lus dans la version française ; la parité FR = EN est vérifiée dans « Journal des tests ».'; ws['A2'].font = GRAY
for i, h in enumerate(['Contrôle', 'Nombre de cas', 'Écarts', 'Verdict'], 1):
    c = ws.cell(row=4, column=i, value=h); c.font = H; c.fill = HF; c.border = BOX
L = [
    ('Racine carrée : outil = recalcul Excel', f"=COUNTA('Racine carrée'!H5:H{last_isr})", f"=COUNTIF('Racine carrée'!H5:H{last_isr},\"ÉCART\")"),
    ('Analyse de puissance : outil = calcul indépendant', f"=COUNTA('Analyse de puissance'!I5:I{last_pow})", f"=COUNTIF('Analyse de puissance'!I5:I{last_pow},\"ÉCART\")"),
    ('Règle des 10 fois : outil = recalcul Excel', f"=COUNTA('Règle des 10 fois'!F5:F{last_ten})", f"=COUNTIF('Règle des 10 fois'!F5:F{last_ten},\"ÉCART\")"),
    ('Évaluation : β détectable', f"=COUNTA('Évaluation'!G5:G{last_ev})", f"=COUNTIF('Évaluation'!G5:G{last_ev},\"ÉCART\")"),
    ('Évaluation : puissance atteinte', f"=COUNTA('Évaluation'!J5:J{last_ev})", f"=COUNTIF('Évaluation'!J5:J{last_ev},\"ÉCART\")"),
    ('Valeurs publiées (tableau 1.5 et Exhibit 1.7)', f"=COUNTA('Valeurs du livre'!F5:F{last_book})", f"=COUNTIF('Valeurs du livre'!F5:F{last_book},\"ÉCART\")"),
]
L2 = [('Tests fonctionnels du navigateur (feuille « Journal des tests »)', f"=COUNTA('Journal des tests'!E5:E{last_log})", f"=COUNTIF('Journal des tests'!E5:E{last_log},\"ÉCHEC\")")]
for i, (a, b_, c_) in enumerate(L, 5):
    ws.cell(row=i, column=1, value=a); ws.cell(row=i, column=2, value=b_); ws.cell(row=i, column=3, value=c_)
    ws.cell(row=i, column=4, value=f'=IF(C{i}=0,"OK","ÉCART")'); style_row(ws, i, 4)
tot = 5 + len(L)
ws.cell(row=tot+1,column=1,value=L2[0][0]); ws.cell(row=tot+1,column=2,value=L2[0][1]); ws.cell(row=tot+1,column=3,value=L2[0][2]); ws.cell(row=tot+1,column=4,value=f'=IF(C{tot+1}=0,"OK","ÉCART")'); style_row(ws,tot+1,4)
ws.cell(row=tot, column=1, value='Total').font = B; ws.cell(row=tot, column=2, value=f'=SUM(B5:B{tot-1})').font = B; ws.cell(row=tot, column=3, value=f'=SUM(C5:C{tot-1})').font = B
ws.cell(row=tot, column=4, value=f'=IF(C{tot}=0,"OK","ÉCART")').font = B
okrule(ws, 'D', tot)
for i_,(lab_,col_) in enumerate([('Contrôle direct dans G*Power : N requis (feuille « Contrôle GPower »)','G'),('Contrôle direct dans G*Power : puissance atteinte','K')],tot+2):
    ws.cell(row=i_,column=1,value=lab_); ws.cell(row=i_,column=2,value=f"=COUNTA('Contrôle GPower'!{col_}5:{col_}{last_gp})"); ws.cell(row=i_,column=3,value=f"=COUNTIF('Contrôle GPower'!{col_}5:{col_}{last_gp},\"ÉCART\")"); ws.cell(row=i_,column=4,value=f'=IF(C{i_}=0,"OK","ÉCART")'); style_row(ws,i_,4)
okrule(ws,'D',tot+3)
notes = [
    'Autres tests réalisés (voir les feuilles « Simulations » et « Journal des tests ») :',
    '• Simulations Monte-Carlo de la puissance réelle (régression et PLS-SEM).',
    f"• Tests du navigateur, détaillés ligne par ligne dans « Journal des tests » : {format(sum(len(LOGS[k]) for k in SER if k!='parite'),',').replace(',',chr(0x202f))} contrôles de l'interface, soit français {sum(len(LOGS[k]) for k in SER if k.endswith('_fr'))}, anglais {sum(len(LOGS[k]) for k in SER if k.endswith('_en'))} et sélecteur de langue {len(LOGS['langue'])} ; plus {len(LOGS['parite'])} comparaisons des résultats français et anglais.",
    '• Vérification de la colonne G : verifier_puissance.py. Simulations : simulation_pls_sem.py.',
    'Limite : tests de navigateur réalisés avec Chromium (base de Chrome et Edge) uniquement ; Firefox et Safari restent à vérifier à la main.',
]
for i, t in enumerate(notes, tot + 5):
    ws.cell(row=i, column=1, value=t).font = B if i == tot + 5 else N
ws.column_dimensions['A'].width = 58; ws.column_dimensions['B'].width = 15; ws.column_dimensions['C'].width = 10; ws.column_dimensions['D'].width = 11
wb.save('Validation PLSize v1.0.xlsx')
print('ok', last_isr, last_pow, last_ten, last_ev, last_book, last_mc)
