"""
Simulations Monte-Carlo du dossier de validation du calculateur d'échantillon PLS-SEM.
Ce script produit EXACTEMENT les résultats de la feuille « Simulations » du classeur
(mêmes scénarios, mêmes paramètres, mêmes graines aléatoires).

A1. Analyse de puissance, prédicteurs FIXES (modèle de Cohen, de Hair et al. et de la
    procédure « Fixed model » de G*Power) : une seule matrice X, fixée, dont le f² vaut
    exactement la valeur visée ; seules les erreurs sont tirées à chaque répétition.
    40 000 répétitions par scénario.
A2. Analyse de puissance, prédicteurs ALÉATOIRES : une nouvelle matrice X à chaque
    répétition. 20 000 répétitions par scénario.
B.  Inverse de la racine carrée, en PLS-SEM : modèle de mesure réflectif (4 indicateurs
    par construit), estimation PLS (algorithme de Lohmöller, mode A, schéma « path
    weighting »). 500 échantillons simulés par scénario, 400 rééchantillonnages bootstrap
    par échantillon. Test du plus petit chemin : t = β estimé / écart-type bootstrap,
    comparé au seuil normal unilatéral (1,645 à 5 %). Il ne s'agit pas d'un test par
    intervalle percentile. Résultats à lire comme des illustrations exploratoires.

Usage : python3 simulation_pls_sem.py            (numpy et scipy requis)
        python3 simulation_pls_sem.py --rapide   (essai rapide, résultats non comparables)
Durée complète : environ 30 à 60 minutes selon l'ordinateur (scénarios B en parallèle).
Les résultats sont écrits dans resultats_simulations.json.
"""
import json, sys, time
from multiprocessing import Pool
import numpy as np
from scipy import stats

ALPHA = 0.05
A_SCENARIOS = [(77, 3, 0.15), (45, 5, 1 / 3), (103, 3, 1 / 9), (55, 1, 0.15)]   # n, k, f²
B_SCENARIOS = [(155, 0.99), (155, 0.80), (155, 0.70), (155, 0.60), (77, 0.80)]   # n, loadings
BETAS = (0.2, 0.3, 0.4)          # plus petit chemin = 0,20
REPS_A1, REPS_A2, REPS_B, BOOT = 40000, 20000, 500, 400
P = 4
BLOCKS = [np.arange(j * P, (j + 1) * P) for j in range(4)]


# ---------------------------------------------------------------- A1. prédicteurs fixes
def sim_fixed(n, k, f2, reps, seed):
    rng = np.random.default_rng(seed)
    X = rng.standard_normal((n, k)); X -= X.mean(0)
    X = np.linalg.qr(X)[0] * np.sqrt(n)              # colonnes centrées, orthogonales, variance 1
    mu = X @ np.full(k, np.sqrt(f2 / k))              # variance de mu = f² (σ = 1) : f² exact
    Xc = np.column_stack([np.ones(n), X]); H = Xc @ np.linalg.solve(Xc.T @ Xc, Xc.T)
    fc = stats.f.ppf(1 - ALPHA, k, n - k - 1); hits = 0
    for i in range(0, reps, 4000):
        m = min(4000, reps - i)
        y = mu + rng.standard_normal((m, n))
        yh = y @ H.T
        sse = ((y - yh) ** 2).sum(1); sst = ((y - y.mean(1, keepdims=True)) ** 2).sum(1)
        hits += int(((((sst - sse) / k) / (sse / (n - k - 1))) > fc).sum())
    return hits / reps


# ---------------------------------------------------------------- A2. prédicteurs aléatoires
def sim_random(n, k, f2, reps, seed):
    rng = np.random.default_rng(seed)
    r2 = f2 / (1 + f2); beta = np.full(k, np.sqrt(r2 / k))
    fc = stats.f.ppf(1 - ALPHA, k, n - k - 1); hits = 0
    for i in range(0, reps, 2000):
        m = min(2000, reps - i)
        X = rng.standard_normal((m, n, k))
        y = X @ beta + rng.standard_normal((m, n)) * np.sqrt(1 - r2)
        Xc = np.concatenate([np.ones((m, n, 1)), X], axis=2)
        b = np.linalg.solve(Xc.transpose(0, 2, 1) @ Xc, Xc.transpose(0, 2, 1) @ y[..., None])[..., 0]
        sse = ((y - (Xc @ b[..., None])[..., 0]) ** 2).sum(1); sst = ((y - y.mean(1, keepdims=True)) ** 2).sum(1)
        hits += int(((((sst - sse) / k) / (sse / (n - k - 1))) > fc).sum())
    return hits / reps


# ---------------------------------------------------------------- B. PLS-SEM
def _std(a):
    a = a - a.mean(1, keepdims=True)
    return a / a.std(1, keepdims=True)


def pls_paths(X, tol=1e-7, max_iter=300):
    """PLS-SEM par lots, X : (B, n, 16) ; X1, X2, X3 -> Y. Renvoie les chemins (B, 3)."""
    X = _std(X); B, n, _ = X.shape
    w = [np.ones((B, P)) for _ in range(4)]
    for _ in range(max_iter):
        Y = np.stack([_std(np.einsum('bnp,bp->bn', X[:, :, BLOCKS[j]], w[j])) for j in range(4)], axis=2)
        Yx, Yy = Y[:, :, :3], Y[:, :, 3]
        c = np.linalg.solve(Yx.transpose(0, 2, 1) @ Yx, Yx.transpose(0, 2, 1) @ Yy[..., None])[..., 0]
        Z = np.empty_like(Y)
        Z[:, :, 3] = np.einsum('bnk,bk->bn', Yx, c)                       # endogène : coefficients de régression
        Z[:, :, :3] = Yy[..., None] * (np.einsum('bnk,bn->bk', Yx, Yy) / n)[:, None, :]   # exogènes : corrélations
        new = [np.einsum('bnp,bn->bp', X[:, :, BLOCKS[j]], Z[:, :, j]) / n for j in range(4)]   # mode A
        d = max(float(np.abs(new[j] / np.linalg.norm(new[j], axis=1, keepdims=True)
                             - w[j] / np.linalg.norm(w[j], axis=1, keepdims=True)).max()) for j in range(4))
        w = new
        if d < tol: break
    Y = np.stack([_std(np.einsum('bnp,bp->bn', X[:, :, BLOCKS[j]], w[j])) for j in range(4)], axis=2)
    Yx, Yy = Y[:, :, :3], Y[:, :, 3]
    return np.linalg.solve(Yx.transpose(0, 2, 1) @ Yx, Yx.transpose(0, 2, 1) @ Yy[..., None])[..., 0]


def make_data(rng, n, lam):
    xi = rng.standard_normal((n, 3)); r2 = float(np.sum(np.square(BETAS)))
    eta = xi @ np.asarray(BETAS) + rng.standard_normal(n) * np.sqrt(1 - r2)
    lv = np.column_stack([xi, eta])
    return np.repeat(lv, P, axis=1) * lam + rng.standard_normal((n, 4 * P)) * np.sqrt(1 - lam ** 2)


def sim_pls(args):
    n, lam, reps, boot, seed = args
    rng = np.random.default_rng(seed); zc = stats.norm.ppf(1 - ALPHA); sig = 0; est = []
    for _ in range(reps):
        D = make_data(rng, n, lam)
        b0 = pls_paths(D[None])[0, 0]
        bb = pls_paths(D[rng.integers(0, n, (boot, n))])[:, 0]
        sig += int(b0 / bb.std(ddof=1) > zc); est.append(b0)
    p = sig / reps
    return dict(n=n, loadings=lam, puissance=p, marge95=1.96 * (p * (1 - p) / reps) ** .5, beta_moyen=float(np.mean(est)), reps=reps, boot=boot, graine=seed)


if __name__ == '__main__':
    rapide = '--rapide' in sys.argv
    ra1, ra2, rb, bt = (2000, 2000, 20, 50) if rapide else (REPS_A1, REPS_A2, REPS_B, BOOT)
    t0 = time.time(); out = dict(A1=[], A2=[], B=[])
    for i, (n, k, f2) in enumerate(A_SCENARIOS):
        th = float(stats.ncf.sf(stats.f.ppf(1 - ALPHA, k, n - k - 1), k, n - k - 1, f2 * n))
        p1 = sim_fixed(n, k, f2, ra1, 1000 + i); p2 = sim_random(n, k, f2, ra2, 2000 + i)
        out['A1'].append(dict(n=n, k=k, f2=f2, theorique=th, puissance=p1, marge95=1.96 * (p1 * (1 - p1) / ra1) ** .5, reps=ra1, graine=1000 + i))
        out['A2'].append(dict(n=n, k=k, f2=f2, theorique=th, puissance=p2, marge95=1.96 * (p2 * (1 - p2) / ra2) ** .5, reps=ra2, graine=2000 + i))
        print(f'A  n={n} k={k} f²={f2:.3f} : théorique {th:.4f} | fixes {p1:.4f} | aléatoires {p2:.4f}', flush=True)
    with Pool() as pool:
        for r in pool.imap(sim_pls, [(n, lam, rb, bt, 3000 + i) for i, (n, lam) in enumerate(B_SCENARIOS)]):
            out['B'].append(r)
            print(f"B  n={r['n']} loadings={r['loadings']:.2f} : puissance {r['puissance']:.3f} (± {r['marge95']:.3f}), β moyen {r['beta_moyen']:.3f}", flush=True)
    out['duree_s'] = round(time.time() - t0)
    if not rapide:
        json.dump(out, open('resultats_simulations.json', 'w'), indent=1)
    print(f"Durée : {out['duree_s']} s")
