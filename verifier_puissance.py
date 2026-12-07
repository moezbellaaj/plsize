"""
Vérifie la colonne G (« Calcul indépendant ») de la feuille « Analyse de puissance » du classeur
de validation : recalcule chaque taille minimale avec scipy (loi F non centrale, λ = f²·n,
ddl k et n − k − 1, k = max(prédicteurs, indicateurs formatifs)) et la compare à la colonne G
et à la valeur de l'outil (colonne F).

Usage :
  python3 verifier_puissance.py "Validation PLSize v1.0.xlsx"            vérifie seulement
  python3 verifier_puissance.py "Validation PLSize v1.0.xlsx" --ecrire   écrit en plus les
        valeurs recalculées dans la colonne G et enregistre une copie « ... (recalculé).xlsx »
Dépendances : openpyxl, scipy.
"""
import sys
from openpyxl import load_workbook
from scipy import stats


def power(n, k, f2, a):
    d2 = n - k - 1
    return 0.0 if d2 < 1 else stats.ncf.sf(stats.f.ppf(1 - a, k, d2), k, d2, f2 * n)


def nmin(k, f2, a, pw):
    hi = k + 2
    while power(hi, k, f2, a) < pw:
        hi *= 2
    lo = max(k + 2, hi // 2)
    while lo < hi:
        m = (lo + hi) // 2
        if power(m, k, f2, a) >= pw: hi = m
        else: lo = m + 1
    return lo


path = next((a for a in sys.argv[1:] if not a.startswith('--')), 'Validation PLSize v1.0.xlsx')
ecrire = '--ecrire' in sys.argv
wb = load_workbook(path)
ws = wb['Analyse de puissance']
ok = bad = 0
for r in range(5, ws.max_row + 1):
    k, form, f2, a, pw, tool, stored = (ws.cell(row=r, column=c).value for c in range(1, 8))
    if k is None:
        continue
    ref = nmin(max(k, form or 0), f2, a, pw)
    if ref == tool == stored:
        ok += 1
    else:
        bad += 1
        print(f'ligne {r} : outil {tool}, colonne G {stored}, recalcul {ref}')
    if ecrire:
        ws.cell(row=r, column=7, value=ref)
print(f'{ok} lignes conformes, {bad} écart(s)')
if ecrire:
    out = path.replace('.xlsx', ' (recalculé).xlsx')
    wb.save(out)
    print(f'Colonne G réécrite dans : {out}')
