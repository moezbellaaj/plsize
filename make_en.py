"""Builds the English version of PLSize from the French source, string by string.
Every replacement must match the expected number of times, otherwise the script stops."""
import re, sys

SRC = '/home/claude/v9b/index.html'
OUT = '/home/claude/en/index.html'
s = open(SRC, encoding='utf-8').read()


def R(a, b, n=1):
    global s
    c = s.count(a)
    if c != n:
        sys.exit(f'COUNT {c} != {n} for: {a[:100]!r}')
    s = s.replace(a, b)


# ------------------------------------------------------------------ document
R('<html lang="fr">', '<html lang="en">')
R("<title>PLSize · Taille d'échantillon en PLS-SEM</title>", '<title>PLSize · Sample Size for PLS-SEM</title>')

# ------------------------------------------------------------------ header + about dialog
R("<h1>Taille d'échantillon en PLS-SEM</h1>", '<h1>Sample size for PLS-SEM</h1>')
R('</svg>À propos</button>', '</svg>About</button>')
R('<h2 id="refT">À propos de PLSize</h2>', '<h2 id="refT">About PLSize</h2>')
R('aria-label="Fermer">×</button>', 'aria-label="Close">×</button>')
R('<a href="#ab-m">Méthodes</a><a href="#ab-v">Validation</a><a href="#ab-a">Auteur et citation</a><a href="#ab-r">Références</a>',
  '<a href="#ab-m">Methods</a><a href="#ab-v">Validation</a><a href="#ab-a">Author and citation</a><a href="#ab-r">References</a>')
R('<section id="ab-m"><h3>Méthodes</h3>', '<section id="ab-m"><h3>Methods</h3>')
R('<p>PLSize applique trois méthodes publiées et les présente côte à côte, sans en imposer une.</p>',
  '<p>PLSize applies three published methods and presents them side by side, without imposing any one of them.</p>')
R('<p><b>Inverse de la racine carrée</b> : Kock et Hadaya (2018), méthode retenue par Hair et al. (2027). Plus petit entier strictement supérieur à (z / β min)², calculé en arithmétique exacte.</p>',
  '<p><b>Inverse square root</b>: Kock and Hadaya (2018), the method adopted by Hair et al. (2027). Smallest integer strictly greater than (z / β min)², computed with exact arithmetic.</p>')
R('<p><b>Analyse de puissance</b> : test F de la régression la plus complexe du modèle (Cohen, 1992), même modèle de calcul que G*Power, régression multiple à modèle fixe (Faul et al., 2009). Ce test porte sur le R² global de la régression, pas sur chaque coefficient de chemin. Prédicteurs comptés selon Hair et al. (2017, pp. 25-26).</p>',
  '<p><b>Power analysis</b>: F test of the most complex regression in the model (Cohen, 1992), the same computation model as G*Power, fixed-model multiple regression (Faul et al., 2009). This test concerns the overall R² of the regression, not each path coefficient. Predictors counted as in Hair et al. (2017, pp. 25–26).</p>')
R('<p><b>Règle des 10 fois</b> : Barclay et al. (1995), repère indicatif.</p>',
  '<p><b>10-times rule</b>: Barclay et al. (1995), a rough benchmark.</p>')
R("<b>Domaine de validité.</b> PLSize concerne le PLS-SEM ; il ne remplace pas une analyse de puissance propre au CB-SEM. Les termes d'interaction et les variables de contrôle comptent comme prédicteurs. En analyse multigroupe, chaque groupe doit atteindre la taille minimale. La taille indiquée porte sur les observations exploitables, après nettoyage des données.",
  "<b>Scope.</b> PLSize applies to PLS-SEM; it does not replace a power analysis specific to CB-SEM. Interaction terms and control variables count as predictors. In multigroup analysis, each group must reach the minimum size. The size shown refers to usable observations, after data cleaning.")
R("<span>recalculs indépendants, 0 écart</span>", '<span>independent recalculations, 0 discrepancies</span>')
R("<span>valeurs des livres retrouvées</span>", '<span>published values reproduced</span>')
R("<div><b>2\u202f136</b><span>tests de l'interface, 0 échec</span></div>", '<div><b>2,136</b><span>interface tests, 0 failures</span></div>')
R("<span>relectures critiques, points corrigés</span>", '<span>critical reviews, issues addressed</span>')
R("<p>Chaque résultat a été recalculé indépendamment en Excel et en Python. Les valeurs sont identiques au tableau 1.5 de Hair et al. (2027) et à l'Exhibit 1.7 de Hair et al. (2017, p. 26). Des simulations Monte-Carlo ont estimé la puissance réelle, et trois relectures critiques du code et des formules ont été menées avec un modèle d'IA tiers ; tous les points relevés ont été traités. Dossier de validation disponible sur demande.</p>",
  "<p>Every result was recalculated independently in Excel and Python. The values are identical to Table 1.5 of Hair et al. (2027) and Exhibit 1.7 of Hair et al. (2017, p. 26). Monte Carlo simulations estimated the actual power, and three critical reviews of the code and formulas were conducted with a third-party AI model; all issues raised were addressed. Validation file available on request.</p>")
R('<p class="lim">Limite : la taille calculée est un minimum. Avec des loadings modérés (0,70 à 0,80), la puissance réelle peut être plus faible : prévoyez une marge.</p>',
  '<p class="lim">Limitation: the computed size is a minimum. With moderate loadings (0.70 to 0.80), the actual power may be lower; plan for a margin.</p>')
R('<section id="ab-a"><h3>Auteur et citation</h3>', '<section id="ab-a"><h3>Author and citation</h3>')
R("<p><b>Auteur</b> : Pr. Moez Bellaaj, professeur de marketing, Institut Supérieur d'Administration des Affaires de Sfax (ISAAS), Université de Sfax, Tunisie. Conception, cahier des charges, choix méthodologiques et validation.</p>",
  "<p><b>Author</b>: Prof. Moez Bellaaj, Professor of Marketing, Institut Supérieur d'Administration des Affaires de Sfax (ISAAS), University of Sfax, Tunisia. Design, specifications, methodological choices and validation.</p>")
R("<p><b>Usage de l'IA</b> : le code et les calculs ont été produits avec l'assistance de Claude (Anthropic). Trois relectures critiques ont été menées avec ChatGPT (OpenAI). Chaque résultat a été vérifié par recalcul indépendant et comparé aux valeurs publiées.</p>",
  "<p><b>Use of AI</b>: the code and computations were produced with the assistance of Claude (Anthropic). Three critical reviews were conducted with ChatGPT (OpenAI). Every result was checked by independent recalculation and compared with published values.</p>")
R('<p><b>Contact</b> : <a href="mailto:moez.bellaaj@isaas.usf.tn">moez.bellaaj@isaas.usf.tn</a> (en précisant la version utilisée).</p>',
  '<p><b>Contact</b>: <a href="mailto:moez.bellaaj@isaas.usf.tn">moez.bellaaj@isaas.usf.tn</a> (please mention the version used).</p>')
R('<p class="ct">Pour citer PLSize</p>', '<p class="ct">How to cite PLSize</p>')
R("<p class=\"cit\">Bellaaj, M. (2026). <i>PLSize : taille d'échantillon en PLS-SEM</i> (Version 1.0) [Logiciel]. Figshare. <a href=\"https://doi.org/10.6084/m9.figshare.35253841\" target=\"_blank\" rel=\"noopener\">https://doi.org/10.6084/m9.figshare.35253841</a></p>",
  '<p class="cit">Bellaaj, M. (2026). <i>PLSize: Sample size for PLS-SEM</i> (Version 1.0) [Computer software]. Figshare. <a href="https://doi.org/10.6084/m9.figshare.35253841" target="_blank" rel="noopener">https://doi.org/10.6084/m9.figshare.35253841</a></p>')
R('<p class="terms">En plus de PLSize, citez les méthodes utilisées (par exemple Kock et Hadaya, 2018 ; Cohen, 1992) ; le paragraphe de justification les mentionne déjà.</p>',
  '<p class="terms">In addition to PLSize, cite the methods used (e.g., Kock &amp; Hadaya, 2018; Cohen, 1992); the justification paragraph already mentions them.</p>')
R("<p class=\"ct\">Conditions d'utilisation</p>", '<p class="ct">Terms of use</p>')
R("<b>Licence.</b> PLSize est un logiciel libre et gratuit, distribué sous licence GNU GPL version 3 : vous pouvez l'utiliser, l'étudier, le modifier et le redistribuer, à condition de conserver la mention de l'auteur et de diffuser toute version modifiée sous la même licence. Le nom « PLSize » désigne la version officielle : une version modifiée doit porter un autre nom. Merci de citer PLSize dans vos travaux.",
  "<b>License.</b> PLSize is free and open-source software, distributed under the GNU General Public License, version 3: you may use, study, modify and redistribute it, provided that you keep the author’s notice and release any modified version under the same license. The name “PLSize” refers to the official version: a modified version must use a different name. Please cite PLSize in your work.")
R("<b>Absence de garantie.</b> PLSize a fait l'objet d'un développement et d'une validation approfondis, mais il est fourni tel quel, sans aucune garantie. Ses résultats sont une aide à la décision : le choix final de la taille d'échantillon et sa justification relèvent de la seule responsabilité de l'utilisateur. L'auteur ne peut être tenu responsable des conséquences de son utilisation.",
  "<b>No warranty.</b> PLSize has been carefully developed and validated, but it is provided as is, without any warranty. Its results support decision-making: the final choice of sample size and its justification remain the sole responsibility of the user. The author cannot be held liable for any consequences of its use.")
R("<b>Indépendance.</b> PLSize est un outil indépendant : il n'est ni affilié aux auteurs cités, ni approuvé par eux, ni par les éditeurs de SmartPLS ou de G*Power ; les noms de logiciels appartiennent à leurs propriétaires. PLSize est une réalisation personnelle de l'auteur et n'engage ni l'Université de Sfax ni l'ISAAS.",
  "<b>Independence.</b> PLSize is an independent tool: it is neither affiliated with nor endorsed by the authors cited, nor by the developers of SmartPLS or G*Power; software names belong to their respective owners. PLSize is the author’s personal work and does not engage the responsibility of the University of Sfax or ISAAS.")
R("<b>Données.</b> Les calculs sont effectués dans votre navigateur ; aucune valeur saisie n'est transmise à un serveur. Vos derniers paramètres sont mémorisés uniquement sur votre appareil.",
  "<b>Data.</b> All computations run in your browser; no value you enter is sent to a server. Your last settings are stored only on your device.")
R('<p class="lim">© 2026 Moez Bellaaj. Logiciel libre sous licence GNU GPL v3. Polices Inter et Gelasio sous licence SIL Open Font License 1.1.</p>',
  '<p class="lim">© 2026 Moez Bellaaj. Free software under the GNU GPL v3. Inter and Gelasio fonts under the SIL Open Font License 1.1.</p>')
R('<section id="ab-r"><h3>Références</h3>', '<section id="ab-r"><h3>References</h3>')
R('(2e éd.). Lawrence Erlbaum Associates.', '(2nd ed.). Lawrence Erlbaum Associates.')
R('(PLS-SEM)</i> (2e éd.). Sage.', '(PLS-SEM)</i> (2nd ed.). Sage.')
R('(PLS-SEM)</i> (4e éd.). Sage.', '(PLS-SEM)</i> (4th ed.). Sage.')

# ------------------------------------------------------------------ modes + form
R('<p class="modeq" id="modeq">Que voulez-vous faire&nbsp;?</p>', '<p class="modeq" id="modeq">What do you want to do?</p>')
R('<span class="mt2">Taille requise<small>avant la collecte</small></span>', '<span class="mt2">Required size<small>before data collection</small></span>')
R("<span class=\"mt2\">Évaluer un échantillon<small>j'ai déjà N réponses</small></span>", '<span class="mt2">Evaluate a sample<small>I already have N responses</small></span>')
R('<div class="topbar"><h2>Paramètres</h2>', '<div class="topbar"><h2>Settings</h2>')
R('title="Rétablir les valeurs par défaut : β min 0,20 ; 3 prédicteurs ; 0 indicateur formatif ; f² 0,15 ; α 5 % ; puissance 80 % ; test unilatéral"><span aria-hidden="true">↺</span> Valeurs par défaut</button>',
  'title="Restore the defaults: β min 0.20; 3 predictors; 0 formative indicators; f² 0.15; α 5%; power 80%; one-tailed test"><span aria-hidden="true">↺</span> Defaults</button>')
R('<label class="lab" for="nN">Taille de votre échantillon (N)</label>', '<label class="lab" for="nN">Your sample size (N)</label>')
R('aria-label="Diminuer de 10">', 'aria-label="Decrease by 10">')
R('aria-label="Augmenter de 10">', 'aria-label="Increase by 10">')
R('<span class="unitx">observations exploitables</span>', '<span class="unitx">usable observations</span>')
R('<p class="hint">Après nettoyage des données (réponses incomplètes ou aberrantes retirées). Vous pouvez aussi faire glisser la ligne « Votre N » sur le graphique.</p>',
  '<p class="hint">After data cleaning (incomplete or careless responses removed). You can also drag the “Your N” line on the chart.</p>')
R('<h2>Votre modèle</h2>', '<h2>Your model</h2>')
R('<label class="lab" for="kN">Prédicteurs maximum</label>', '<label class="lab" for="kN">Maximum predictors</label>')
R("<span class=\"sub\">Le plus grand nombre de flèches qui arrivent sur une même variable dépendante (variable expliquée par d'autres, vers laquelle pointent des flèches).</span>",
  '<span class="sub">The largest number of arrows pointing at a single dependent variable (a variable explained by other variables, with arrows pointing to it).</span>')
R('aria-label="Diminuer">', 'aria-label="Decrease">', 2)
R('aria-label="Augmenter">', 'aria-label="Increase">', 2)
R('<span class="unitx">minimum 1</span>', '<span class="unitx">minimum 1</span>')
R("<p class=\"hint\">Comptez les flèches qui arrivent sur chaque variable dépendante (contrôles et termes d'interaction compris) et gardez le plus grand nombre. Exemple : Attitude, Norme et Contrôle → Intention = <b>3</b>.</p>",
  '<p class="hint">Count the arrows pointing at each dependent variable (including controls and interaction terms) and keep the largest number. Example: Attitude, Norm and Control → Intention = <b>3</b>.</p>')
R('<label class="lab" for="formN">Indicateurs formatifs maximum</label>', '<label class="lab" for="formN">Maximum formative indicators</label>')
R("<span class=\"sub\">Le plus grand nombre d'indicateurs formatifs d'un même construit (flèches qui vont de l'indicateur vers le construit).</span><p class=\"hint\">Ils comptent dans l'analyse de puissance et dans la règle des 10 fois : un construit formatif est estimé par une régression sur ses indicateurs. Hair et al. (2017, pp. 25-26) retiennent donc le nombre maximal de flèches pointant vers un construit, dans le modèle structurel comme dans les modèles de mesure.</p>",
  '<span class="sub">The largest number of formative indicators of a single construct (arrows going from the indicator to the construct).</span><p class="hint">They count in the power analysis and in the 10-times rule: a formative construct is estimated by a regression on its indicators. Hair et al. (2017, pp. 25–26) therefore use the maximum number of arrows pointing at a construct, in the structural model as well as in the measurement models.</p>')
R('<span class="unitx">0 si tous vos construits sont réflectifs</span>', '<span class="unitx">0 if all your constructs are reflective</span>')
R('<h2>Effets attendus</h2>', '<h2>Expected effects</h2>')
R('<label class="lab" for="pminN">β min attendu</label>', '<label class="lab" for="pminN">Expected β min</label>')
R("<span class=\"sub\">Plus petit coefficient de chemin : le plus faible effet d'une variable sur une autre que vous voulez pouvoir détecter comme significatif</span>",
  '<span class="sub">Minimum path coefficient: the weakest effect of one variable on another that you want to be able to detect as significant.</span>')
R('aria-label="Diminuer de 0,01">', 'aria-label="Decrease by 0.01">', 3)
R('aria-label="Augmenter de 0,01">', 'aria-label="Increase by 0.01">', 3)
R('<div class="chips" data-chips="pmin"><button type="button" data-v="0.1">0,10</button><button type="button" data-v="0.15">0,15</button><button type="button" data-v="0.2">0,20</button><button type="button" data-v="0.3">0,30</button></div>',
  '<div class="chips" data-chips="pmin"><button type="button" data-v="0.1">0.10</button><button type="button" data-v="0.15">0.15</button><button type="button" data-v="0.2">0.20</button><button type="button" data-v="0.3">0.30</button></div>')
R('<label for="bGuide">Comment estimer β min ? (Hair et al., 2027)</label>', '<label for="bGuide">How to estimate β min? (Hair et al., 2027)</label>')
R("<option value=\"\">Choisissez votre situation…</option><option value=\"pilot\">J'ai réalisé une étude pilote</option><option value=\"prior\">Je m'appuie sur des études antérieures</option><option value=\"none\">Je n'ai aucune information</option>",
  '<option value="">Choose your situation…</option><option value="pilot">I conducted a pilot study</option><option value="prior">I rely on prior studies</option><option value="none">I have no information</option>')
R('<span class="lab">Effet visé</span>', '<span class="lab">Target effect</span>')
R('<span class="sub">Force de la relation à détecter dans la régression la plus complexe : la part de variance de la variable dépendante expliquée par ses prédicteurs. Exprimez-la en f² ou en R² minimum, au choix.</span>',
  '<span class="sub">Strength of the relationship to detect in the most complex regression: the share of the dependent variable’s variance explained by its predictors. Express it as f² or as a minimum R², as you prefer.</span>')
R("<button type=\"button\" data-v=\"f2\">Taille d'effet f²</button><button type=\"button\" data-v=\"r2\">R² minimum</button>",
  '<button type="button" data-v="f2">Effect size f²</button><button type="button" data-v="r2">Minimum R²</button>')
R('<div class="chips" data-chips="f2"><button type="button" data-v="0.02">0,02 faible</button><button type="button" data-v="0.15">0,15 moyen</button><button type="button" data-v="0.35">0,35 fort</button></div>',
  '<div class="chips" data-chips="f2"><button type="button" data-v="0.02">0.02 small</button><button type="button" data-v="0.15">0.15 medium</button><button type="button" data-v="0.35">0.35 large</button></div>')
R("<p class=\"hint\"><b>Seuils de Cohen (1988, 1992) :</b> 0,02 = effet faible, 0,15 = moyen, 0,35 = fort, soit environ 2 %, 13 % et 26 % de variance expliquée. Retenez l'effet que des études proches rendent plausible ; sans information, l'effet moyen (0,15) sert d'hypothèse intermédiaire.</p>",
  '<p class="hint"><b>Cohen’s thresholds (1988, 1992):</b> 0.02 = small, 0.15 = medium, 0.35 = large effect, i.e., about 2%, 13% and 26% of explained variance. Choose the effect that similar studies make plausible; without information, the medium effect (0.15) serves as an intermediate assumption.</p>')
R('<div class="chips" data-chips="r2"><button type="button" data-v="0.1">0,10</button><button type="button" data-v="0.25">0,25</button><button type="button" data-v="0.5">0,50</button><button type="button" data-v="0.75">0,75</button></div>',
  '<div class="chips" data-chips="r2"><button type="button" data-v="0.1">0.10</button><button type="button" data-v="0.25">0.25</button><button type="button" data-v="0.5">0.50</button><button type="button" data-v="0.75">0.75</button></div>')
R('<h2>Exigences statistiques</h2>', '<h2>Statistical requirements</h2>')
R('<span class="lab">Seuil de signification α</span>', '<span class="lab">Significance level α</span>')
R('<button type="button" data-v="0.01">1 %</button><button type="button" data-v="0.05">5 %</button><button type="button" data-v="0.1">10 %</button>',
  '<button type="button" data-v="0.01">1%</button><button type="button" data-v="0.05">5%</button><button type="button" data-v="0.1">10%</button>')
R('<p class="hint"><b>5 %</b> : seuil le plus courant. <b>10 %</b> : études exploratoires. <b>1 %</b> : plus strict, par exemple pour des expérimentations (Cohen, 1992 ; Hair et al., 2017).</p>',
  '<p class="hint"><b>5%</b>: the most common level. <b>10%</b>: exploratory studies. <b>1%</b>: stricter, e.g., for experiments (Cohen, 1992; Hair et al., 2017).</p>')
R('<span class="lab">Puissance statistique</span>', '<span class="lab">Statistical power</span>')
R('<button type="button" data-v="0.8">80 %</button><button type="button" data-v="0.9">90 %</button><button type="button" data-v="0.95">95 %</button>',
  '<button type="button" data-v="0.8">80%</button><button type="button" data-v="0.9">90%</button><button type="button" data-v="0.95">95%</button>')
R("<p class=\"hint\"><b>80 %</b> : niveau de référence (Cohen, 1992 ; Hair et al., 2017). 90 % ou 95 % réduisent le risque de manquer un effet réel, mais demandent plus d'observations.</p>",
  '<p class="hint"><b>80%</b>: the reference level (Cohen, 1992; Hair et al., 2017). 90% or 95% reduce the risk of missing a real effect but require more observations.</p>')
R('<span class="lab">Type de test</span>', '<span class="lab">Test type</span>')
R('<button type="button" data-v="1">Unilatéral</button><button type="button" data-v="2">Bilatéral</button>',
  '<button type="button" data-v="1">One-tailed</button><button type="button" data-v="2">Two-tailed</button>')
R("<p class=\"hint\"><b>Par défaut : unilatéral</b>, comme les constantes de Kock et Hadaya (2018) reprises par Hair et al. (2027). Le test unilatéral suppose des hypothèses orientées (sens de l'effet annoncé), formulées avant l'analyse. Sinon, choisissez <b>bilatéral</b>, comme dans les études de cas de Hair et al. (2017) : la taille requise augmente. Utilisez le même type de test que pour tester vos hypothèses.</p>",
  '<p class="hint"><b>Default: one-tailed</b>, like the constants of Kock and Hadaya (2018) adopted by Hair et al. (2027). A one-tailed test assumes directional hypotheses (the direction of the effect is stated), formulated before the analysis. Otherwise, choose <b>two-tailed</b>, as in the case studies of Hair et al. (2017); the required size increases. Use the same test type as for testing your hypotheses.</p>')

# ------------------------------------------------------------------ results column
R('aria-label="Méthodes"><button type="button" role="tab" data-view="all">Synthèse</button>', 'aria-label="Methods"><button type="button" role="tab" data-view="all">Summary</button>')
R('<span class="tl">Racine carrée</span><span class="ts">Racine</span>', '<span class="tl">Inverse square root</span><span class="ts">Root</span>')
R('<span class="tl">Analyse de puissance</span><span class="ts">Puissance</span>', '<span class="tl">Power analysis</span><span class="ts">Power</span>')
R('<span class="tl">Règle des 10 fois</span><span class="ts">10 fois</span>', '<span class="tl">10-times rule</span><span class="ts">10 times</span>')
R('<h2 id="resT">Taille minimale requise</h2><span id="resS">en observations exploitables</span>', '<h2 id="resT">Minimum required size</h2><span id="resS">in usable observations</span>')
R('<summary>Paragraphe de justification</summary>', '<summary>Justification paragraph</summary>')
R('<h2>Ce qui fait bouger les résultats</h2>', '<h2>What drives the results</h2>')
R("<p class=\"lead\">Choisissez un paramètre : chaque courbe montre la taille requise par une méthode. Une ligne plate signifie que la méthode n'en dépend pas. Survolez pour lire les valeurs ; cliquez pour appliquer une valeur.</p>",
  '<p class="lead">Choose a setting: each curve shows the size required by one method. A flat line means the method does not depend on it. Hover to read the values; click to apply a value.</p>')
R('<span>Paramètre :</span>', '<span>Setting:</span>')
R('<button type="button" data-v="pmin">β min</button><button type="button" data-v="k">Prédicteurs</button><button type="button" data-v="f2">Effet</button><button type="button" data-v="pw">Puissance</button>',
  '<button type="button" data-v="pmin">β min</button><button type="button" data-v="k">Predictors</button><button type="button" data-v="f2">Effect</button><button type="button" data-v="pw">Power</button>')
R('aria-label="Taille requise par méthode selon le paramètre choisi"', 'aria-label="Required size by method for the chosen setting"')
R('<i></i>Inverse de la racine carrée</span><span data-lm="pow" style="--c:var(--pow)"><i></i>Analyse de puissance</span><span data-lm="ten" style="--c:var(--ten)"><i></i>Règle des 10 fois (pointillés)</span>',
  '<i></i>Inverse square root</span><span data-lm="pow" style="--c:var(--pow)"><i></i>Power analysis</span><span data-lm="ten" style="--c:var(--ten)"><i></i>10-times rule (dashed)</span>')
R("<span><b>PLSize</b> v1.0 · © 2026 Pr. Moez Bellaaj, ISAAS, Université de Sfax · Développé avec l'assistance de l'IA</span>",
  '<span><b>PLSize</b> v1.0 · © 2026 Prof. Moez Bellaaj, ISAAS, University of Sfax · Developed with AI assistance</span>')
R('<button type="button" class="flink" id="aboutFoot">À propos</button>', '<button type="button" class="flink" id="aboutFoot">About</button>')

# ------------------------------------------------------------------ script: labels and formatting
R("const MN={isr:'Inverse de la racine carrée',pow:'Analyse de puissance',ten:'Règle des 10 fois'};", "const MN={isr:'Inverse square root',pow:'Power analysis',ten:'10-times rule'};")
R("const MS={isr:'Racine',pow:'Puissance',ten:'10 fois'};", "const MS={isr:'Root',pow:'Power',ten:'10 times'};")
R("const ML={isr:\"l'inverse de la racine carrée\",pow:\"l'analyse de puissance\",ten:'la règle des 10 fois'};", "const ML={isr:'the inverse square root method',pow:'the power analysis',ten:'the 10-times rule'};")
R("msg:'Entrez un nombre entier entre 10 et 100 000.'", "msg:'Enter a whole number between 10 and 100,000.'")
R("msg:'Entrez un nombre entier entre 1 et 40 (au moins un prédicteur).'", "msg:'Enter a whole number between 1 and 40 (at least one predictor).'")
R("msg:'Entrez un nombre entier entre 0 et 40.'", "msg:'Enter a whole number between 0 and 40.'")
R("msg:'Entrez un coefficient entre 0,01 et 0,99.'", "msg:'Enter a coefficient between 0.01 and 0.99.'")
R("msg:'Entrez une valeur de f² entre 0,01 et 1.'", "msg:'Enter an f² value between 0.01 and 1.'")
R("msg:'Entrez un R² entre 0,01 et 0,95.'", "msg:'Enter an R² between 0.01 and 0.95.'")
R("localStorage.getItem('plsCalc9')", "localStorage.getItem('plsCalc9en')")
R("localStorage.setItem('plsCalc9'", "localStorage.setItem('plsCalc9en'")
R("const fr=(v,d=2)=>v.toLocaleString('fr-FR',{minimumFractionDigits:d,maximumFractionDigits:d});", "const fr=(v,d=2)=>v.toLocaleString('en-US',{minimumFractionDigits:d,maximumFractionDigits:d});")
R("const fp=v=>v.toLocaleString('fr-FR',{minimumFractionDigits:2,maximumFractionDigits:3});", "const fp=v=>v.toLocaleString('en-US',{minimumFractionDigits:2,maximumFractionDigits:3});")
R("const pc=v=>v>0.999?'> 99,9 %':(Math.round(v*1000)/10).toLocaleString('fr-FR',{maximumFractionDigits:1})+' %';", "const pc=v=>v>0.999?'> 99.9%':(Math.round(v*1000)/10).toLocaleString('en-US',{maximumFractionDigits:1})+'%';")
R("const nb=v=>v.toLocaleString('fr-FR');", "const nb=v=>v.toLocaleString('en-US');")
R("const tst=()=>S.tails===1?'unilatéral':'bilatéral';", "const tst=()=>S.tails===1?'one-tailed':'two-tailed';")
R("""const SUJ={N:"la taille d'échantillon",pmin:'β min',alpha:'le seuil α',pw:'la puissance',f2:'f²',r2:'le R² minimum',k:'le nombre de prédicteurs',form:"le nombre d'indicateurs formatifs",tails:'le type de test',eff:"la mesure de l'effet"};""",
  """const SUJ={N:'the sample size',pmin:'β min',alpha:'the significance level α',pw:'the power',f2:'f²',r2:'the minimum R²',k:'the number of predictors',form:'the number of formative indicators',tails:'the test type',eff:'the effect measure'};""")
R("""const DE={N:"de la taille d'échantillon",pmin:'de β min',alpha:'du seuil α',pw:'de la puissance',f2:'de f²',r2:'du R² minimum',k:'du nombre de prédicteurs',form:"du nombre d'indicateurs formatifs",tails:'du type de test',eff:"de la mesure de l'effet"};""",
  """const DE={N:'the sample size',pmin:'β min',alpha:'the significance level α',pw:'the power',f2:'f²',r2:'the minimum R²',k:'the number of predictors',form:'the number of formative indicators',tails:'the test type',eff:'the effect measure'};""")
R("q.setAttribute('aria-label','Aide')", "q.setAttribute('aria-label','Help')")
# input parsing: thousands separators (1,000) and decimal comma tolerated
R("const parse=t=>{t=String(t).trim().replace(/[\\s\u202f]/g,'').replace(',','.');return /^\\d*\\.?\\d+$|^\\d+\\.$/.test(t)?parseFloat(t):NaN};",
  "const parse=t=>{t=String(t).trim().replace(/[\\s\\u00a0\\u202f]/g,'');if(/^\\d{1,3}(,\\d{3})+$/.test(t))t=t.replace(/,/g,'');else t=t.replace(',','.');return /^\\d*\\.?\\d+$|^\\d+\\.$/.test(t)?parseFloat(t):NaN};")
R("$(f.e).textContent=f.msg+' Les résultats restent calculés avec la dernière valeur valide.'", "$(f.e).textContent=f.msg+' Results are still computed with the last valid value.'")
# guide
R("""  pilot:'<b>Approche recommandée de préférence par Hair et al. (2027).</b> L\\'étude pilote est une petite collecte préalable auprès de la même population, qui teste aussi le questionnaire. Saisissez le plus petit coefficient de chemin qu\\'elle a produit.',""",
  """  pilot:'<b>The approach preferred by Hair et al. (2027).</b> A pilot study is a small preliminary data collection from the same population, which also tests the questionnaire. Enter the smallest path coefficient it produced.',""")
R("""  prior:'Reprenez le plus petit coefficient de chemin <b>significatif</b> publié pour un modèle au cadre conceptuel proche ou de complexité similaire (Hair et al., 2027).',""",
  """  prior:'Use the smallest <b>significant</b> path coefficient published for a model with a similar conceptual framework or of similar complexity (Hair et al., 2027).',""")
R("""  none:'Raisonnez par fourchette et retenez sa <b>borne haute</b> : la méthode étant légèrement conservatrice, c\\'est ce que recommandent Hair et al. (2027). Choisissez la fourchette d\\'effet que vous attendez :'""",
  """  none:'Think in ranges and use the <b>upper bound</b>: since the method is slightly conservative, this is what Hair et al. (2027) recommend. Choose the effect range you expect:'""")

# ------------------------------------------------------------------ script: notes, rows, paragraphs
R("return[`${d>0?'▲ +':'▼ −'}${nb(Math.abs(d))} après le changement ${DE[last]}`,d>0?'up':'down']",
  "return[`${d>0?'▲ +':'▼ −'}${nb(Math.abs(d))} after changing ${DE[last]}`,d>0?'up':'down']")
R("return[`Inchangée : ${SUJ[last]} n'intervient pas dans cette méthode.`,'same']", "return[`Unchanged: ${SUJ[last]} is not used by this method.`,'same']")
R("return[`Inchangée : seul le plus grand des deux nombres compte (prédicteurs ${S.k}, indicateurs formatifs ${S.form}).`,'same']",
  "return[`Unchanged: only the larger of the two numbers counts (predictors ${S.k}, formative indicators ${S.form}).`,'same']")
R("return['Inchangée : l\\'écart est trop faible pour modifier le nombre arrondi.','same']", "return['Unchanged: the difference is too small to change the rounded number.','same']")
R("${m==='ten'?'<small>repère approximatif</small>':''}", "${m==='ten'?'<small>rough benchmark</small>':''}")
R("$('r2c').innerHTML=`Équivaut à <b>f² = ${fp(fe)}</b> (f² = R² / (1 − R²)). Valeurs de l'Exhibit 1.7 de Hair et al. (2017) ; un R² de 0,25 correspond à f² = 0,333, proche du seuil d'un effet fort selon Cohen (0,35).`;",
  "$('r2c').innerHTML=`Equivalent to <b>f² = ${fp(fe)}</b> (f² = R² / (1 − R²)). Values from Exhibit 1.7 of Hair et al. (2017); an R² of 0.25 corresponds to f² = 0.333, close to Cohen’s threshold for a large effect (0.35).`;")
R("const used={isr:`β&nbsp;min&nbsp;<b>${fp(S.pmin)}</b> · α&nbsp;<b>${pc(S.alpha)}</b> · puissance&nbsp;<b>${pc(S.pw)}</b> · <span style=\"white-space:nowrap\">test <b>${tst()}</b></span>`,pow:`<b>${pl(kp,'prédicteur')}</b> · ${effTxt} · α&nbsp;<b>${pc(S.alpha)}</b> · puissance&nbsp;<b>${pc(S.pw)}</b>`,ten:`10 × <b>${kp}</b> (plus grand nombre de prédicteurs ou d'indicateurs formatifs)`};",
  "const used={isr:`β&nbsp;min&nbsp;<b>${fp(S.pmin)}</b> · α&nbsp;<b>${pc(S.alpha)}</b> · power&nbsp;<b>${pc(S.pw)}</b> · <span style=\"white-space:nowrap\"><b>${tst()}</b> test</span>`,pow:`<b>${pl(kp,'predictor')}</b> · ${effTxt} · α&nbsp;<b>${pc(S.alpha)}</b> · power&nbsp;<b>${pc(S.pw)}</b>`,ten:`10 × <b>${kp}</b> (largest number of predictors or formative indicators)`};")
R("$('resT').textContent='Taille minimale requise';$('resS').textContent='en observations exploitables';", "$('resT').textContent='Minimum required size';$('resS').textContent='in usable observations';")
R("val=m=>[nb(V[m]),'observations'];", "val=m=>[nb(V[m]),'observations'];")
R("$('resT').textContent=`Évaluation de N = ${nb(N)}`;$('resS').textContent='ce que votre échantillon permet';", "$('resT').textContent=`Evaluation of N = ${nb(N)}`;$('resS').textContent='what your sample allows';")
R("const v={isr:[fr(md),'plus petit β détectable'],pow:[pc(ach),'puissance atteinte'],ten:[nb(mk),mk>1?'prédicteurs au maximum':'prédicteur au maximum']};", "const v={isr:[fr(md),'smallest detectable β'],pow:[pc(ach),'power achieved'],ten:[nb(mk),mk>1?'predictors at most':'predictor at most']};")
R("[`✓ Votre β min (${fp(S.pmin)}) est détectable.`,'ok']:[`✗ Votre β min (${fp(S.pmin)}) est sous ce seuil : il faudrait ${nb(V.isr)} observations.`,'ko']",
  "[`✓ Your β min (${fp(S.pmin)}) is detectable.`,'ok']:[`✗ Your β min (${fp(S.pmin)}) is below this threshold: ${nb(V.isr)} observations would be needed.`,'ko']")
R("[`✓ Puissance visée (${pc(S.pw)}) atteinte.`,'ok']:[`✗ Puissance visée (${pc(S.pw)}) non atteinte : il faudrait ${nb(V.pow)} observations.`,'ko']",
  "[`✓ Target power (${pc(S.pw)}) reached.`,'ok']:[`✗ Target power (${pc(S.pw)}) not reached: ${nb(V.pow)} observations would be needed.`,'ko']")
R("[`✓ Respectée : ${nb(N)} ≥ ${nb(V.ten)}.`,'ok']:[`✗ Non respectée : il faudrait ${nb(V.ten)} observations.`,'ko']",
  "[`✓ Met: ${nb(N)} ≥ ${nb(V.ten)}.`,'ok']:[`✗ Not met: ${nb(V.ten)} observations would be needed.`,'ko']")
R("w.push(`β min inférieur à 0,10 : la méthode de la racine carrée exige ${nb(V.isr)} observations. Vérifiez qu'un effet aussi faible a un intérêt pratique.`);",
  "w.push(`β min below 0.10: the inverse square root method requires ${nb(V.isr)} observations. Check that such a small effect is of practical interest.`);")
R("w.push('Effet très faible : l\\'analyse de puissance demande beaucoup d\\'observations ; justifiez cette valeur par des études antérieures.');",
  "w.push('Very small effect: the power analysis requires many observations; justify this value with prior studies.');")
R("w.push('Construit formatif à nombreux indicateurs : contrôlez la colinéarité (VIF) après la collecte.');",
  "w.push('Formative construct with many indicators: check collinearity (VIF) after data collection.');")
R("const bi=S.tails===2?' en test bilatéral':'';", "const bi=S.tails===2?' (two-tailed test)':'';")
R("const effP=x=>S.eff==='r2'?`un R² minimum de ${fp(S.r2)} (f² = ${fp(fe)}) dans la régression la plus complexe du modèle (${pl(kp,'prédicteur')}${x})`:`un effet f² de ${fp(S.f2)} dans la régression la plus complexe du modèle (${pl(kp,'prédicteur')}${x})`;",
  "const effP=x=>S.eff==='r2'?`a minimum R² of ${fp(S.r2)} (f² = ${fp(fe)}) in the most complex regression of the model (${pl(kp,'predictor')}${x})`:`an effect size f² of ${fp(S.f2)} in the most complex regression of the model (${pl(kp,'predictor')}${x})`;")
R("src=S.eff==='r2'?'Cohen, 1992 ; Hair et al., 2017':'Cohen, 1992 ; Faul et al., 2009';", "src=S.eff==='r2'?'Cohen, 1992; Hair et al., 2017':'Cohen, 1992; Faul et al., 2009';")
R("$('para').textContent=`La taille minimale de l'échantillon a été estimée à ${nb(V.isr)} observations selon la méthode de l'inverse de la racine carrée (Kock et Hadaya, 2018 ; Hair et al., 2027), pour un coefficient de chemin minimal de ${fp(S.pmin)}${bi}, et à ${nb(V.pow)} observations selon l'analyse de puissance (${src}), pour ${S.eff==='r2'?`un R² minimum de ${fp(S.r2)} (f² = ${fp(fe)})`:`un effet f² de ${fp(S.f2)}`} avec ${pl(kp,'prédicteur')} (α = ${pc(S.alpha)}, puissance de ${pc(S.pw)}). À titre indicatif, la règle des 10 fois (Barclay et al., 1995) donne ${nb(V.ten)} observations.`;",
  "$('para').textContent=`The minimum sample size was estimated at ${nb(V.isr)} observations using the inverse square root method (Kock & Hadaya, 2018; Hair et al., 2027) for a minimum path coefficient of ${fp(S.pmin)}${bi}, and at ${nb(V.pow)} observations using power analysis (${src}) for ${S.eff==='r2'?`a minimum R² of ${fp(S.r2)} (f² = ${fp(fe)})`:`an effect size f² of ${fp(S.f2)}`} with ${pl(kp,'predictor')} (α = ${pc(S.alpha)}, power = ${pc(S.pw)}). As a rough guide, the 10-times rule (Barclay et al., 1995) yields ${nb(V.ten)} observations.`;")
R("$('para').textContent=`L'échantillon final compte ${nb(S.N)} observations. Selon la méthode de l'inverse de la racine carrée (Kock et Hadaya, 2018 ; Hair et al., 2027), cette taille permet de détecter des coefficients de chemin à partir de ${fr(R.md)}${bi} (α = ${pc(S.alpha)}, puissance de ${pc(S.pw)}). Selon l'analyse de puissance (${src}), la puissance atteinte pour détecter ${S.eff==='r2'?`un R² minimum de ${fp(S.r2)} (f² = ${fp(fe)})`:`un effet f² de ${fp(S.f2)}`} avec ${pl(kp,'prédicteur')} ${R.ach>0.999?'dépasse 99,9 %':'est de '+pc(R.ach)}. La règle des 10 fois (Barclay et al., 1995) ${S.N>=V.ten?'est respectée':'n\\'est pas respectée'} (${nb(S.N)} ${S.N>=V.ten?'≥':'<'} ${nb(V.ten)}).`;",
  "$('para').textContent=`The final sample comprises ${nb(S.N)} observations. According to the inverse square root method (Kock & Hadaya, 2018; Hair et al., 2027), this size allows detecting path coefficients of ${fr(R.md)} or larger (α = ${pc(S.alpha)}, power = ${pc(S.pw)}${S.tails===2?', two-tailed test':''}). According to power analysis (${src}), the power achieved to detect ${S.eff==='r2'?`a minimum R² of ${fp(S.r2)} (f² = ${fp(fe)})`:`an effect size f² of ${fp(S.f2)}`} with ${pl(kp,'predictor')} ${R.ach>0.999?'exceeds 99.9%':'is '+pc(R.ach)}. The 10-times rule (Barclay et al., 1995) ${S.N>=V.ten?'is met':'is not met'} (${nb(S.N)} ${S.N>=V.ten?'≥':'<'} ${nb(V.ten)}).`;")

# ------------------------------------------------------------------ script: method pages
R("<h2>${S.mode==='plan'?'Taille minimale requise':'Évaluation de N = '+nb(S.N)}</h2><span>${S.mode==='plan'?'en observations exploitables':'ce que votre échantillon permet'}</span>",
  "<h2>${S.mode==='plan'?'Minimum required size':'Evaluation of N = '+nb(S.N)}</h2><span>${S.mode==='plan'?'in usable observations':'what your sample allows'}</span>")
R('<p class="lead">Taille nécessaire pour que le plus petit coefficient de chemin attendu soit significatif. Elle dépend uniquement de β min, de α, de la puissance et du type de test.</p>',
  '<p class="lead">Size needed for the smallest expected path coefficient to be significant. It depends only on β min, α, the power and the test type.</p>')
R('<h3>Détail du calcul</h3>', '<h3>Calculation details</h3>', 3)
R('<p>n<sub>min</sub> &gt; (z / β<sub>min</sub>)², avec z = z<sub>α</sub> + z<sub>puissance</sub> (Kock et Hadaya, 2018).</p>',
  '<p>n<sub>min</sub> &gt; (z / β<sub>min</sub>)², with z = z<sub>α</sub> + z<sub>power</sub> (Kock &amp; Hadaya, 2018).</p>')
R("<p>Avec vos valeurs : z = ${fr(za,4)} + ${fr(zb,4)} = <b>${fr(z,3)}</b> ; (${fr(z,3)} / ${fp(S.pmin)})² = ${fr((z/S.pmin)**2,1)} ; n doit être strictement supérieur, soit <b>${nb(V.isr)}</b>.</p>",
  "<p>With your values: z = ${fr(za,4)} + ${fr(zb,4)} = <b>${fr(z,3)}</b>; (${fr(z,3)} / ${fp(S.pmin)})² = ${fr((z/S.pmin)**2,1)}; n must be strictly greater, hence <b>${nb(V.isr)}</b>.</p>")
R("${tref('isr',`Table de référence selon β min et α`,", "${tref('isr',`Reference table by β min and α`,")
R("<caption>Nombre minimal d'observations requis</caption>", '<caption>Minimum number of observations required</caption>', 2)
R('β min<span class="fsub">fourchette attendue</span></th><th scope="colgroup" colspan="3" class="gh">Seuil de signification α</th>',
  'β min<span class="fsub">expected range</span></th><th scope="colgroup" colspan="3" class="gh">Significance level α</th>')
R('aria-label="Appliquer β min ${fr(hi)} et α ${pc(a)}"', 'aria-label="Apply β min ${fr(hi)} and α ${pc(a)}"')
R("<p class=\"ex\"><i>Exemple de lecture.</i> ${(()=>{const r=RANGES.find(([lo,hi])=>S.pmin>=lo-1e-9&&S.pmin<=hi+1e-9)||RANGES[1];return`Vous attendez un β min entre ${fr(r[0])} et ${fr(r[1])} et testez au seuil de ${pc(S.alpha)} : ligne «&nbsp;${fr(r[0])} – ${fr(r[1])}&nbsp;», colonne «&nbsp;${pc(S.alpha)}&nbsp;» → au moins <b>${nb(isrN(r[1],S.alpha,S.tails,S.pw))} observations</b>.`})()}</p>",
  "<p class=\"ex\"><i>How to read it.</i> ${(()=>{const r=RANGES.find(([lo,hi])=>S.pmin>=lo-1e-9&&S.pmin<=hi+1e-9)||RANGES[1];return`You expect a β min between ${fr(r[0])} and ${fr(r[1])} and test at the ${pc(S.alpha)} level: row “${fr(r[0])} – ${fr(r[1])},” column “${pc(S.alpha)}” → at least <b>${nb(isrN(r[1],S.alpha,S.tails,S.pw))} observations</b>.`})()}</p>")
R("<p><i>Note.</i> Nombre minimal d'observations calculé à la borne haute de chaque fourchette (puissance de ${pc(S.pw)}, test ${tst()}). Colonne en gras : votre α ; ligne teintée : votre fourchette. Cliquez sur une valeur pour l'appliquer.</p>",
  "<p><i>Note.</i> Minimum number of observations computed at the upper bound of each range (power = ${pc(S.pw)}, ${tst()} test). Bold column: your α; shaded row: your range. Click a value to apply it.</p>")
R("<p><i>Source.</i> Méthode de Kock et Hadaya (2018). ${Math.abs(S.pw-0.8)<1e-9&&S.tails===1?'Avec une puissance de 80 % et un test unilatéral, les valeurs sont identiques à celles du tableau 1.5 de Hair et al. (2027).':'Le tableau 1.5 de Hair et al. (2027) suppose une puissance de 80 % et un test unilatéral : ces valeurs sont recalculées pour '+(S.tails===2?'le test bilatéral':'')+(S.tails===2&&Math.abs(S.pw-0.8)>1e-9?' et ':'')+(Math.abs(S.pw-0.8)>1e-9?'la puissance choisie':'')+'.'}</p>",
  "<p><i>Source.</i> Method of Kock and Hadaya (2018). ${Math.abs(S.pw-0.8)<1e-9&&S.tails===1?'With 80% power and a one-tailed test, the values are identical to those in Table 1.5 of Hair et al. (2027).':'Table 1.5 of Hair et al. (2027) assumes 80% power and a one-tailed test; these values are recalculated for '+(S.tails===2?'the two-tailed test':'')+(S.tails===2&&Math.abs(S.pw-0.8)>1e-9?' and ':'')+(Math.abs(S.pw-0.8)>1e-9?'the chosen power':'')+'.'}</p>")
R("<p class=\"lead\">Test F de la régression la plus complexe du modèle, c'est-à-dire celle qui a le plus de prédicteurs, structurels ou formatifs. Méthode de Cohen (1992) ; le modèle de calcul est le même que dans G*Power, régression multiple à modèle fixe (Faul et al., 2009 ; Memon et al., 2020). Ce test porte sur le R² global de cette régression, pas sur chaque coefficient de chemin pris isolément.</p>",
  '<p class="lead">F test of the most complex regression in the model, i.e., the one with the most predictors, structural or formative. Method of Cohen (1992); the computation model is the same as in G*Power, fixed-model multiple regression (Faul et al., 2009; Memon et al., 2020). This test concerns the overall R² of that regression, not each path coefficient taken individually.</p>')
R("<p>${S.eff==='r2'?`f² = R² / (1 − R²) = ${fp(S.r2)} / ${fp(1-S.r2)} = <b>${fp(fe)}</b>. `:''}On cherche le plus petit n pour lequel le test F (${pl(kp,'prédicteur')}, f² = ${fp(fe)}, α = ${pc(S.alpha)}) atteint une puissance de ${pc(S.pw)}, avec λ = f² × n.</p>",
  "<p>${S.eff==='r2'?`f² = R² / (1 − R²) = ${fp(S.r2)} / ${fp(1-S.r2)} = <b>${fp(fe)}</b>. `:''}We look for the smallest n at which the F test (${pl(kp,'predictor')}, f² = ${fp(fe)}, α = ${pc(S.alpha)}) reaches a power of ${pc(S.pw)}, with λ = f² × n.</p>")
R("<p>Avec vos valeurs : n = <b>${nb(n)}</b> donne une puissance de ${pc(pa)}${n-1>kp+1?` ; avec ${nb(n-1)}, elle n'est que de ${pc(pb)}`:''}.</p>",
  "<p>With your values: n = <b>${nb(n)}</b> gives a power of ${pc(pa)}${n-1>kp+1?`; with ${nb(n-1)}, it is only ${pc(pb)}`:''}.</p>")
R("${tref('pow',`Table de référence selon les prédicteurs et le R² minimum`,", "${tref('pow',`Reference table by predictors and minimum R²`,")
R('Prédicteurs<span class="fsub fl">nombre maximal de flèches vers une même variable</span><span class="fsub fs">max. par variable</span></th><th scope="colgroup" colspan="4" class="gh">R² minimum à détecter</th>',
  'Predictors<span class="fsub fl">maximum number of arrows pointing at a single variable</span><span class="fsub fs">max. per variable</span></th><th scope="colgroup" colspan="4" class="gh">Minimum R² to detect</th>')
R('aria-label="Appliquer ${k} prédicteurs et R² ${fr(r)}"', 'aria-label="Apply ${k} predictors and R² ${fr(r)}"')
R("<p class=\"ex\"><i>Exemple de lecture.</i> ${(()=>{const r=S.eff==='r2'&&R2.some(x=>Math.abs(x-S.r2)<1e-9)?S.r2:0.25;return`Au plus ${pl(kp,'flèche')} vers une même variable et un R² d'au moins ${fr(r)} à détecter : ligne «&nbsp;${kp}&nbsp;», colonne «&nbsp;${fr(r)}&nbsp;» → au moins <b>${nb(nPow(kp,r/(1-r),S.alpha,S.pw))} observations</b> (α = ${pc(S.alpha)}).`})()}</p>",
  "<p class=\"ex\"><i>How to read it.</i> ${(()=>{const r=S.eff==='r2'&&R2.some(x=>Math.abs(x-S.r2)<1e-9)?S.r2:0.25;return`At most ${pl(kp,'arrow')} pointing at a single variable and an R² of at least ${fr(r)} to detect: row “${kp},” column “${fr(r)}” → at least <b>${nb(nPow(kp,r/(1-r),S.alpha,S.pw))} observations</b> (α = ${pc(S.alpha)}).`})()}</p>")
R("<p><i>Note.</i> Nombre minimal d'observations pour détecter le R² indiqué (α = ${pc(S.alpha)}, puissance de ${pc(S.pw)}). Lignes : nombre maximal de flèches pointant vers une même variable latente, qu'il s'agisse de prédicteurs ou d'indicateurs formatifs. Ligne teintée : votre modèle (${kp}). Cliquez sur une valeur pour l'appliquer.</p>",
  "<p><i>Note.</i> Minimum number of observations to detect the R² shown (α = ${pc(S.alpha)}, power = ${pc(S.pw)}). Rows: maximum number of arrows pointing at a single latent variable, whether predictors or formative indicators. Shaded row: your model (${kp}). Click a value to apply it.</p>")
R("<p><i>Source.</i> Hair et al. (2017, p. 26), d'après Cohen (1992). ${Math.abs(S.pw-0.8)<1e-9?'Pour 2 à 10 flèches, les valeurs sont identiques à celles de l\\'Exhibit 1.7 ; les autres lignes sont calculées par la même méthode.':'L\\'Exhibit 1.7 suppose une puissance de 80 % : ces valeurs sont recalculées pour la puissance choisie.'} Les calculs utilisent le f² exact (par exemple 0,111 pour un R² de 0,10) : saisir un f² arrondi à 0,11 donne 104 observations au lieu de 103 (3 prédicteurs, α = 5 %).</p>",
  "<p><i>Source.</i> Hair et al. (2017, p. 26), based on Cohen (1992). ${Math.abs(S.pw-0.8)<1e-9?'For 2 to 10 arrows, the values are identical to those in Exhibit 1.7; the other rows are computed with the same method.':'Exhibit 1.7 assumes 80% power; these values are recalculated for the chosen power.'} The computations use the exact f² (e.g., 0.111 for an R² of 0.10): entering f² rounded to 0.11 gives 104 observations instead of 103 (3 predictors, α = 5%).</p>")
R('<p class="note">Selon Hair et al. (2017, p. 25), ces recommandations ne valent que si les modèles de mesure sont de qualité acceptable, c\'est-à-dire avec des loadings supérieurs à 0,70.</p>',
  '<p class="note">According to Hair et al. (2017, p. 25), these recommendations hold only if the measurement models are of acceptable quality, i.e., with loadings above 0.70.</p>')
R("<p class=\"lead\">Repère approximatif : 10 fois le plus grand nombre de flèches pointant vers une variable latente, qu'il s'agisse de prédicteurs dans le modèle structurel ou d'indicateurs formatifs dans le modèle de mesure (Barclay et al., 1995).</p>",
  '<p class="lead">Rough benchmark: 10 times the largest number of arrows pointing at a latent variable, whether predictors in the structural model or formative indicators in the measurement model (Barclay et al., 1995).</p>')
R('<p>n<sub>min</sub> = 10 × max(prédicteurs, indicateurs formatifs).</p><p>Avec vos valeurs : 10 × max(${S.k}, ${S.form}) = 10 × ${kp} = <b>${nb(V.ten)}</b>.</p>',
  '<p>n<sub>min</sub> = 10 × max(predictors, formative indicators).</p><p>With your values: 10 × max(${S.k}, ${S.form}) = 10 × ${kp} = <b>${nb(V.ten)}</b>.</p>')
R("<p class=\"note\">Cette règle ignore la puissance statistique et la taille des effets. Hair et al. (2017, 2027) la présentent comme un repère à compléter par l'analyse de puissance ou par la méthode de l'inverse de la racine carrée.</p>",
  '<p class="note">This rule ignores statistical power and effect size. Hair et al. (2017, 2027) present it as a benchmark to be complemented by power analysis or the inverse square root method.</p>')
R("TNOTE=`Indicateurs formatifs ramenés de ${S.form} à ${S.k} pour correspondre à la ligne choisie (le maximum de flèches est alors ${S.k}).`",
  "TNOTE=`Formative indicators reduced from ${S.form} to ${S.k} to match the chosen row (the maximum number of arrows is then ${S.k}).`")

# ------------------------------------------------------------------ script: chart
R("const XL={pmin:'β min',k:'Prédicteurs (le plus grand des deux nombres compte)',f2:'f²',r2:'R² minimum',pw:'Puissance'};",
  "const XL={pmin:'β min',k:'Predictors (the larger of the two numbers counts)',f2:'f²',r2:'Minimum R²',pw:'Power'};")
R("const XS={pmin:'β min',k:'Prédicteurs',f2:'f²',r2:'R² min',pw:'Puissance'};", "const XS={pmin:'β min',k:'Predictors',f2:'f²',r2:'Min R²',pw:'Power'};")
R("${S.mode==='eval'?'Observations':'Observations requises'}", "${S.mode==='eval'?'Observations':'Required observations'}")
R("${logy?' (échelle logarithmique)':''}", "${logy?' (log scale)':''}")
R('style="fill:var(--brand);font-weight:700">Votre N = ${nb(S.N)} ⇕</text>', 'style="fill:var(--brand);font-weight:700">Your N = ${nb(S.N)} ⇕</text>')
R("t.textContent=`Votre N = ${nb(S.N)} ⇕`", "t.textContent=`Your N = ${nb(S.N)} ⇕`")
R("$('cap').innerHTML=flat.length?`Ligne${flat.length>1?'s':''} plate${flat.length>1?'s':''} : <b>${flat.join('</b> et <b>')}</b> ne dépend${flat.length>1?'ent':''} pas ${DE[key]}.`:'';",
  "$('cap').innerHTML=flat.length?`Flat line${flat.length>1?'s':''}: <b>${flat.join('</b> and <b>')}</b> ${flat.length>1?'do':'does'} not depend on ${DE[key]}.`:'';")
R("'<small>Cliquez pour appliquer cette valeur</small>'", "'<small>Click to apply this value</small>'")
R("$('toast').textContent='Valeurs par défaut rétablies.'", "$('toast').textContent='Defaults restored.'")

# ------------------------------------------------------------------ code comments
for t in [
 ("/* Polices intégrées (sous-ensembles), aucune connexion externe :","/* Embedded fonts (subsets), no external connection:"),
 ("   Toutes deux sous licence SIL Open Font License 1.1","   Both under the SIL Open Font License 1.1"),
 ("/* aide repliable : colonnes équilibrées */","/* collapsible help: balanced columns */",1),
 ("/* ===== cohérence générale ===== */","/* ===== overall consistency ===== */"),
 ("/* surfaces : un seul rayon, une seule bordure */","/* surfaces: one radius, one border */",1),
 ("/* contrôles : même hauteur (42 px), même rayon (8 px) */","/* controls: same height (42 px), same radius (8 px) */",1),
 ("/* chiffres saillants */","/* key figures */"),
 ("/* infobulle et paragraphe */","/* tooltip and paragraph */"),
 ("/* en-tête */","/* header */"),
 ("/* ---------- statistiques ---------- */","/* ---------- statistics ---------- */"),
 ("/* plus petit entier strictement supérieur à (z/β)², calculé en arithmétique entière exacte (z au millième, β tel que saisi) */","/* smallest integer strictly greater than (z/β)², computed with exact integer arithmetic (z to three decimals, β as entered) */"),
 ("/* ---------- mise en forme ---------- */","/* ---------- formatting ---------- */"),
 ("/* noms avec les bons articles */","/* names with their articles */"),
 ("/* aide repliable sous chaque champ */","/* collapsible help under each field */"),
 ("/* étiquettes de méthode sur chaque champ */","/* method tags on each field */"),
 ("/* ---------- saisie ---------- */","/* ---------- input ---------- */"),
 ("/* surbrillance des dépendances */","/* dependency highlighting */"),
 ("/* onglets au clavier */","/* keyboard tabs */"),
 ("/* ---------- calcul et affichage ---------- */","/* ---------- computation and display ---------- */"),
 ("/* paragraphe de justification (une seule fois, avec recommandation) */","/* justification paragraph */"),
 ("/* ---------- pages par méthode ---------- */","/* ---------- method pages ---------- */"),
 ("/* ---------- ajustement des grands chiffres à leur colonne ---------- */","/* ---------- fit large figures to their column ---------- */"),
 ("/* ---------- graphique ---------- */","/* ---------- chart ---------- */"),
 ("/* ---------- réinitialisation ---------- */","/* ---------- reset ---------- */"),
]: R(*t)

R('${MS[m]} : ${nb(best.v[m])}','${MS[m]}: ${nb(best.v[m])}')
R("const effTxt=S.eff==='r2'?`R²&nbsp;min&nbsp;<b>${fp(S.r2)}</b> (f²&nbsp;${fp(fe)})`:`f²&nbsp;<b>${fp(S.f2)}</b>`;","const effTxt=S.eff==='r2'?`min&nbsp;R²&nbsp;<b>${fp(S.r2)}</b> (f²&nbsp;${fp(fe)})`:`f²&nbsp;<b>${fp(S.f2)}</b>`;")
open(OUT, 'w', encoding='utf-8').write(s)
print('OK', len(s))
