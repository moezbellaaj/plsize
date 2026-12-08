# PLSize: Sample size for PLS-SEM

[![DOI](https://img.shields.io/badge/DOI-10.6084%2Fm9.figshare.35253841-blue)](https://doi.org/10.6084/m9.figshare.35253841)

**PLSize** is a free, open-source and bilingual (English | French) web tool that computes the minimum sample size for PLS-SEM studies. It presents three published methods side by side, without imposing any one of them, and writes a neutral justification paragraph ready to use in a thesis or an article.

- **Use it online:** https://plsize.moez-bellaaj.workers.dev
- **Use it offline:** download `index.html` and open it in any recent browser. No installation, no internet connection, no data sent anywhere.

## Methods

| Method | What it computes | Reference |
|---|---|---|
| Inverse square root | Smallest integer strictly greater than (z / β min)², computed with exact integer arithmetic | Kock & Hadaya (2018); Hair et al. (2027) |
| Power analysis | Smallest n for which the F test of the most complex regression reaches the target power (noncentral F, λ = f² · n), the same computation model as G*Power for fixed-model multiple regression | Cohen (1992); Faul et al. (2009) |
| 10-times rule | 10 × the largest number of arrows pointing at a construct (structural predictors or formative indicators) | Barclay et al. (1995); Hair et al. (2017, pp. 25–26) |

Two modes: **Required size** (before data collection) and **Evaluate a sample** (smallest detectable β, power achieved, maximum number of predictors for a given N).

## Validation

- 752 independent recalculations (Excel and Python, SciPy), 0 discrepancies.
- 123 published values reproduced: Exhibit 1.7 of Hair et al. (2017, p. 26) and Table 1.5 of Hair et al. (2027).
- 8 cases checked directly in G*Power 3.1.9.7: identical sample sizes and achieved power.
- 2,136 automated interface tests (French 956, English 963, language switch 217) and 150 French/English result comparisons, 0 failures (Chromium, Playwright).
- Monte Carlo simulations of the actual power (exploratory).

Details are in `Validation PLSize v1.0.xlsx`.

## How to cite

Bellaaj, M. (2026). *PLSize: Sample size for PLS-SEM* (Version 1.0) [Computer software]. Figshare. https://doi.org/10.6084/m9.figshare.35253841

Please also cite the methods you report (e.g., Kock & Hadaya, 2018; Cohen, 1992). GitHub's "Cite this repository" button uses `CITATION.cff`.

## Repository contents

| File | Content |
|---|---|
| `index.html` | The tool: a single self-contained bilingual file with embedded fonts |
| `source-fr.html` | French source (the only file to edit) |
| `make_en.py` | Builds the English version through checked replacements |
| `build_bi.py` | Assembles the bilingual file with the FR \| EN switch |
| `test12_*.py`, `testchart_*.py`, `testtables_*.py`, `testover_*.py`, `inputs_*.py`, `test_lang.py`, `parity_bi.py` | Playwright test suites (French and English versions, language switch, French/English parity) |
| `stats.js` | Independent reference calculator used by the tests |
| `Validation PLSize v1.0.xlsx` | Validation workbook |
| `compare.py`, `build_xlsx.py`, `verifier_puissance.py` | Recalculation and workbook scripts |
| `gpower.json`, `gpower_tool.json` | Cases checked in G*Power 3.1.9.7 |
| `simulation_pls_sem.py`, `resultats_simulations.json` | Monte Carlo simulations and their results |

The scripts were written for the author's working environment: adapt the absolute paths before running them.

## License

- **Code:** GNU General Public License, version 3 (`LICENSE`). You may use, study, modify and redistribute PLSize; modified versions must remain under the GPL-3.0 and keep the author's notice. See `NOTICE.md` for the use of the name.
- **Fonts:** Inter and Gelasio, SIL Open Font License 1.1 (`LICENSE-FONTS.txt`).
- PLSize is provided as is, without any warranty. It is an independent tool, neither affiliated with nor endorsed by the authors cited, SmartPLS or G*Power, and it does not engage the responsibility of the University of Sfax or ISAAS.

## Author

Prof. Moez Bellaaj, Professor of Marketing, Institut Supérieur d'Administration des Affaires de Sfax (ISAAS), University of Sfax, Tunisia — moez.bellaaj@isaas.usf.tn — ORCID: [0000-0001-7149-5109](https://orcid.org/0000-0001-7149-5109)

**Use of AI:** the code and computations were produced with the assistance of Claude (Anthropic); three critical reviews were conducted with ChatGPT (OpenAI). Every result was checked by independent recalculation and compared with published values.

---

## En français

**PLSize** est un outil web gratuit, libre et bilingue (français | anglais) qui calcule la taille d'échantillon minimale en PLS-SEM. Il présente trois méthodes publiées côte à côte (inverse de la racine carrée, analyse de puissance, règle des 10 fois) et rédige un paragraphe de justification neutre.

- **En ligne :** https://plsize.moez-bellaaj.workers.dev
- **Hors connexion :** téléchargez `index.html` et ouvrez-le dans un navigateur récent. Aucune installation, aucune donnée transmise.
- **Pour citer :** Bellaaj, M. (2026). *PLSize : taille d'échantillon en PLS-SEM* (Version 1.0) [Logiciel]. Figshare. https://doi.org/10.6084/m9.figshare.35253841
- **Licence :** code sous GNU GPL version 3 ; polices sous SIL Open Font License 1.1. Une version modifiée doit rester sous GPL-3.0 et porter un autre nom (voir `NOTICE.md`).
