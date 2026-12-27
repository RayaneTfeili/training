# Optimisation de portefeuille multi-période et méthodes proximales

## Objectif de cette note

Cette note met en perspective la section **7.3 « Multi-period portfolio optimization »** de *Proximal Algorithms* avec un article récent sur la prévision des rendements et la construction de portefeuilles. Elle présente les idées nécessaires pour comprendre le lien entre prévisions, coûts de transaction et optimisation proximale, puis propose un projet reproductible.

> **À retenir :** le proximal gradient est une méthode importante pour les objectifs composés, mais la section 7.3 de Parikh et Boyd exploite surtout **ADMM** et la structure séparable du problème. Il ne faut donc pas confondre l’introduction générale au proximal gradient avec l’algorithme effectivement utilisé dans cet exemple.

## 1. Introduction : du gradient au gradient proximal

En optimisation, on cherche souvent à minimiser une somme de deux fonctions :

```text
minimize over x:  F(x) + G(x)
```

où `F` est différentiable (par exemple, une perte quadratique ou un terme de risque) et `G` peut être non différentiable ou représenter des contraintes (par exemple, un coût de transaction en norme L1, une pénalité de parcimonie ou l’indicatrice d’un ensemble admissible).

La descente de gradient classique traite directement une fonction lisse. Pour garder une étape simple sur `F` tout en traitant exactement `G`, le **gradient proximal** utilise :

```text
x_(k+1) = prox_(eta G)(x_k - eta * grad F(x_k))

prox_(eta G)(v) = argmin_x [ G(x) + ||x - v||_2^2 / (2 * eta) ]
```

Si `grad(F)` est L-Lipschitz et que le pas `eta` est choisi dans un intervalle approprié, par exemple `0 < eta <= 1/L`, cette méthode converge sous les hypothèses convexes usuelles. L’étape de gradient fait avancer la solution pour la partie lisse ; l’opérateur proximal applique ensuite la régularisation ou projette sur les contraintes.

### Pourquoi cette idée est utile en finance

Un portefeuille réaliste combine naturellement des termes de types différents :

- un **terme de rendement et de risque**, généralement lisse et quadratique ;
- des **coûts de transaction**, qui peuvent être non lisses ;
- des **contraintes** de budget, de positions longues seulement ou de bornes sur les poids.

Le cadre proximal permet de séparer ces composantes plutôt que de les approximer toutes par un seul gradient. Lorsque plusieurs termes ont une structure exploitable, des méthodes de **splitting** comme ADMM permettent en plus de les traiter séparément, parfois en parallèle.

## 2. Section 7.3 — Multi-period portfolio optimization

### 2.1 Modélisation

On note `x_t` les positions sur `n` actifs à la période `t` (donc `x_t` appartient à `R^n`), et `x_0` le portefeuille initial connu. Le changement de portefeuille à la période `t` est `x_t - x_(t-1)`. Le problème décrit par Parikh et Boyd est :

```text
minimize over x_1, ..., x_T:
    sum_(t=1)^T f_t(x_t) + sum_(t=1)^T g_t(x_t - x_(t-1))
```

- `f_t(x_t)` est le **coût de période** : typiquement risque, rendement espéré négatif et contraintes sur les positions.
- `g_t(x_t - x_(t-1))` est le **coût de transaction** pour passer de l’ancien portefeuille au nouveau.
- Les fonctions sont supposées convexes ; les coûts de transaction sont supposés séparables par actif dans l’exemple du livre.

Une contrainte peut être encodée par une fonction indicatrice, de valeur nulle si la contrainte est respectée et `+infinity` sinon. Par exemple, `x_t >= 0` encode une contrainte « long only ».

### 2.2 Pourquoi une optimisation sur plusieurs périodes ?

Une optimisation statique choisit une allocation sans représenter explicitement la trajectoire nécessaire pour l’atteindre. La formulation multi-période peut, au contraire, équilibrer le portefeuille cible avec le coût de l’ajustement :

- elle peut éviter des changements trop brusques ou trop fréquents ;
- elle permet de représenter une liquidation progressive ou une contrainte de position terminale ;
- elle formalise le compromis entre le portefeuille souhaité et le coût de trading.

Dans l’exemple numérique du livre, les coûts de période sont quadratiques en risque et comprennent un terme de rendement négatif, avec des contraintes long-only et de budget. Le portefeuille commence à zéro, doit être liquidé à la dernière période, et les transactions sont pénalisées par une fonction en puissance `3/2`. L’exemple montre ainsi une montée progressive vers le portefeuille cible, puis une liquidation graduelle.

### 2.3 Décomposition proximale et rôle d’ADMM

En posant `X = [x_1, ..., x_T]`, on regroupe les termes :

```text
f(X) = sum_(t=1)^T f_t(x_t)
g(X) = sum_(t=1)^T g_t(x_t - x_(t-1))
```

La structure est intéressante :

- le proximal de `f` se décompose en `T` petits problèmes, un par période ;
- si les coûts `g_t` sont séparables par actif, le proximal de `g` se décompose en `n` problèmes de trajectoire temporelle, un par actif ;
- ces sous-problèmes peuvent être calculés indépendamment, et celui d’un actif possède une structure temporelle locale exploitable.

Le livre propose **ADMM** pour cette décomposition. Sous forme consensuelle générique, on introduit deux copies de la variable, `X` et `Z`, avec `X = Z`, puis on alterne des évaluations de prox et une mise à jour duale :

```text
X_(k+1) = prox_(lambda f)(Z_k - U_k)
Z_(k+1) = prox_(lambda g)(X_(k+1) + U_k)
U_(k+1) = U_k + X_(k+1) - Z_(k+1)
```

Ici, `U` est le multiplicateur dual mis à l’échelle et `lambda > 0` est le paramètre de pénalisation dans cette convention. La mise à jour duale pousse les deux copies vers l’accord. Le détail de l’implémentation peut employer des variables et une convention de paramètre différentes ; il faut alors adapter les équations de façon cohérente.

Le proximal gradient est une autre possibilité lorsqu’une partie de l’objectif est lisse et l’autre admet un proximal efficace. **Pour la structure précise de 7.3, l’intérêt mis en avant est la séparation période/actif via ADMM**, pas l’application directe d’une seule étape de gradient proximal à tout le problème.

### 2.4 Schéma de la décomposition

Les schémas sont en Mermaid pour être rendus directement par l’aperçu Markdown de VS Code. PlantUML nécessite une extension dédiée et sinon s’affiche comme du texte.

```mermaid
flowchart LR
    Data["Données<br/>x₀, rendements, covariances,<br/>contraintes et coûts"]
    Stage["Coûts de période<br/>fₜ(xₜ)<br/>Risque + rendement + contraintes"]
    Trade["Coûts de transaction<br/>gₜ(xₜ − xₜ₋₁)"]
    ADMM["ADMM<br/>copies X, Z et variable duale U"]
    ProxF["Prox de f<br/>T sous-problèmes<br/>(par période)"]
    ProxG["Prox de g<br/>n problèmes de trajectoire<br/>(par actif)"]
    Output["Trajectoire optimale<br/>x₁, …, xₜ"]

    Data --> Stage
    Data --> Trade
    Stage --> ADMM
    Trade --> ADMM
    ADMM --> ProxF
    ADMM --> ProxG
    ProxF -->|mise à jour X| ADMM
    ProxG -->|mise à jour Z| ADMM
    ADMM -->|consensus atteint| Output
```

## 3. Résumé de l’article de recherche

### Référence

Mahdi Ashrafzadeh, Mohammad Sadrani et Sarfaraz Hashemkhani Zolfani, **“Deep learning and machine learning models for portfolio optimization: Enhancing return prediction with stock clustering”**, *Results in Engineering*, vol. 27 (2025), article 106263. DOI : [10.1016/j.rineng.2025.106263](https://doi.org/10.1016/j.rineng.2025.106263). Article en accès ouvert sous licence CC BY.

### Question étudiée et méthode

Les auteurs cherchent à améliorer la prévision des rendements tout en réduisant le coût d’entraînement de modèles distincts pour chaque action. Leur expérience porte sur 17 grandes capitalisations cotées à la NYSE, à partir de données 2013–2022.

Le pipeline comporte deux grandes phases :

1. **Prévision des rendements**
   - Regrouper les actions à l’aide de trois méthodes : Dynamic Time Warping (DTW), K-Means ou DBSCAN.
   - Construire, pour chaque groupe, des séries représentatives en moyennant les caractéristiques et les rendements des actions du groupe.
   - Entraîner un modèle par groupe parmi LSTM, CNN, Random Forest et XGBoost, puis utiliser ce modèle pour prédire les rendements des actions du groupe.
   - Les variables d’entrée incluent des indicateurs techniques (notamment MACD, PPO, ATR, RSI, oscillateur stochastique et moyenne mobile simple) ainsi que des retards de rendement.

2. **Sélection et allocation**
   - Préselectionner les titres présentant les rendements prédits les plus élevés.
   - Allouer les poids avec un modèle « Mean-Variance with Forecasting » (MVF), qui utilise les rendements prévus et une matrice de covariance récente, sous contraintes de budget et de positions long-only.
   - Simuler un rééquilibrage quotidien et évaluer également des coûts de transaction de 10 et 20 points de base.

La formulation MVF donnée dans l’article est :

```text
minimize over x:
    sum_(i,j=1)^N x_i * x_j * sigma_(i,j)
    - sum_(i=1)^N x_i * r_hat_i
    - sum_(i=1)^N x_i * e_i

subject to:
    sum_(i=1)^N x_i = 1
    0 <= x_i <= 1
```

Ici, `r_hat_i` est le rendement prévu, `sigma_(i,j)` la covariance estimée et `e_i` l’erreur de prévision moyenne récente décrite par les auteurs sur les 20 jours précédant la date de décision (`e_i = r_i - r_hat_i` selon leur notation). Pour une reproduction fidèle, il faut préciser comment cette erreur est agrégée sur la fenêtre et garder la même convention de signe.

Le protocole est temporel : l’étude rapporte six périodes de test couvrant 2017–2022, avec clustering recalculé et modèles réentraînés pour chaque période. Les données sont traitées avec des fenêtres glissantes d’entraînement, de validation et de test.

### Résultats rapportés

- Les modèles avec clustering obtiennent globalement de meilleurs scores de prévision que les versions entraînées indépendamment sur chaque action, et nécessitent moins de temps d’exécution dans l’expérience.
- La combinaison **K-Means + LSTM** obtient le meilleur MSE moyen rapporté parmi les méthodes comparées : **0,00042**, contre **0,00070** pour le LSTM sans clustering.
- Le test de Diebold–Mariano indique que les différences de prévision sont statistiquement significatives pour une majorité des comparaisons/actions, mais pas toutes.
- Dans les simulations de portefeuille, **K-Means + LSTM + MVF** est présenté comme la meilleure combinaison globale, notamment après coûts de transaction. Les résultats rapportés montrent que ces coûts dégradent fortement plusieurs stratégies concurrentes.
- À titre de résultats rapportés par l’article, le rendement espéré annualisé de cette combinaison est de **59,72 %** avec un coût de 10 points de base et de **47,68 %** avec 20 points de base (Sharpe indiqués : 1,89 et 1,51). Ces chiffres sont propres au protocole et à l’échantillon étudiés ; ils ne sont pas une prévision de performance future.

Ces conclusions décrivent **les résultats de cette expérience**, et ne garantissent pas qu’une stratégie identique sera rentable dans une autre période, avec d’autres titres ou après des frais réels.

### Limites et précautions de lecture

- L’échantillon est restreint à 17 actions ; les auteurs signalent eux-mêmes qu’une validation sur davantage d’actifs serait utile.
- Les résultats dépendent du choix des titres, des indicateurs, des hyperparamètres, des coûts et de la période de test.
- En séries financières, toute normalisation, sélection de variables, détermination des clusters ou estimation de covariance doit être ajustée uniquement avec les données disponibles à la date considérée afin d’éviter la fuite d’information.
- Le protocole résumé dans l’article mentionne à la fois des périodes d’entraînement/test de 750/250 jours et une validation annuelle ; il faut vérifier précisément le calendrier d’évaluation avant de reproduire les expériences.
- Une erreur de prévision faible ne garantit pas une bonne performance financière : turnover, risque extrême, drawdown et coûts doivent aussi être mesurés.

## 4. Lien entre l’article, 7.3 et les méthodes proximales

Les deux textes traitent des composantes complémentaires :

- L’article utilise le clustering et le ML/DL pour produire des estimations de rendement, puis un MVF pour choisir des poids à chaque date.
- La section 7.3 du livre optimise explicitement une **trajectoire** de portefeuilles, avec des coûts de transaction portant sur `x_t - x_(t-1)`.
- Le rendement prévu par le modèle de l’article peut servir de terme linéaire dans chaque coût de période `f_t`.
- Le risque quadratique et les contraintes peuvent former la partie de période ; les coûts de transaction forment la partie temporelle.
- Une formulation multi-période utilisant ces prévisions peut donc être résolue par un algorithme proximal/splitting, notamment ADMM lorsque les prox des deux blocs peuvent être calculés efficacement.

Exemple de formulation de projet, pour des poids `x_t` et des prévisions `mu_hat_t` :

```text
minimize over x_1, ..., x_T:
    sum_(t=1)^T [
        (gamma / 2) * x_t^T * Sigma_t * x_t
        - mu_hat_t^T * x_t
        + I_C_t(x_t)
    ]
    + sum_(t=1)^T kappa_t * ||x_t - x_(t-1)||_1
```

`C_t` peut contenir les contraintes `x_t >= 0` et `sum_i x_(t,i) = 1`. Le terme en norme L1 pénalise le turnover et possède un proximal connu ; les projections sur un simplexe ou une boîte sont également des opérations proximales usuelles. La formulation est convexe si `Sigma_t` est positive semi-définie, `gamma >= 0` et les autres composantes sont convexes.

Cette expression est une **proposition de modélisation pour le projet**, et non la formulation exacte de l’article ou la fonction de coût en puissance `3/2` utilisée dans l’exemple du livre.

```mermaid
flowchart TD
    A["Charger les prix et rendements historiques"]
    B["Calculer les indicateurs<br/>sans utiliser le futur"]
    C["Former les clusters<br/>sur la fenêtre d'entraînement"]
    D["Entraîner un modèle par cluster"]
    E["Prévoir les rendements<br/>disponibles à la date t"]
    F["Optimiser la trajectoire de poids<br/>(risque + rendement + turnover)"]
    G["Résoudre avec ADMM<br/>ou une méthode proximale"]
    H["Rééquilibrer et appliquer<br/>les coûts de transaction"]
    I["Calculer les métriques<br/>hors échantillon"]

    A --> B --> C --> D --> E --> F --> G --> H --> I
```

## 5. Idée de projet à implémenter

### Titre proposé

**Optimisation de portefeuille multi-période guidée par des prévisions groupées et résolue par ADMM**

### Version minimale réalisable

1. **Données** : sélectionner un univers modeste d’actions liquides et récupérer des cours ajustés. Calculer les rendements journaliers et quelques indicateurs techniques.
2. **Découpage temporel** : utiliser un backtest walk-forward ; réserver strictement chaque période de test aux évaluations. Calculer les scalers, clusters, modèles et covariances à partir du passé uniquement.
3. **Référence de prévision** : commencer par une moyenne historique ou une régression simple, puis comparer au K-Means + LSTM. Ajouter DTW ou DBSCAN seulement après avoir obtenu un pipeline de référence fonctionnel.
4. **Référence d’allocation** : comparer une allocation équipondérée, un MVF à un seul jour, puis la formulation multi-période ci-dessus.
5. **Optimisation** : implémenter ADMM en séparant les coûts de période et les coûts de transaction. Vérifier la convergence à l’aide des résidus primal et dual ; comparer les poids et la valeur de l’objectif à un solveur convexe de référence sur de petits cas.
6. **Backtest** : décaler l’exécution d’un pas pour ne jamais trader au prix ayant servi à construire la prévision. Déduire explicitement les coûts de transaction du rendement réalisé.
7. **Évaluation** : comparer rendement annualisé, volatilité, Sharpe, Sortino, drawdown maximal, turnover, coûts cumulés, MSE/MAE et stabilité des résultats sur plusieurs fenêtres.

### Expérience centrale

Comparer, avec les mêmes données et le même protocole :

| Variante | Prévision | Allocation |
|---|---|---|
| A — référence | moyenne historique | MVF sur une période |
| B — prévision groupée | K-Means + modèle prédictif | MVF sur une période |
| C — multi-période | même prévision que B | risque + coûts de transaction sur plusieurs périodes, résolus par ADMM |

Cette comparaison permet d’isoler l’apport du clustering/prédicteur (A contre B), puis l’apport de l’optimisation multi-période (B contre C). Il est important de ne pas attribuer à ADMM un gain venant en réalité du modèle prédictif, ou inversement.

### Schéma d’architecture

```mermaid
flowchart LR
    subgraph Données
        Prices["Prix ajustés"] --> Returns["Rendements et indicateurs"]
    end
    subgraph Prévision
        Returns --> Clusters["Clustering temporel"]
        Clusters --> Models["Modèle par cluster"]
        Models --> Forecasts["Rendements prévus"]
    end
    subgraph Optimisation
        Forecasts --> Costs["Coûts de période"]
        Forecasts --> Covariance["Covariances estimées"]
        Costs --> Optimizer["Optimiseur multi-période"]
        Covariance --> Optimizer
        Constraints["Contraintes et coûts de transaction"] --> Optimizer
        Optimizer --> Weights["Poids cibles"]
    end
    subgraph Évaluation
        Weights --> Backtest["Backtest avec frais"]
        Realized["Rendements réalisés"] --> Backtest
        Backtest --> Metrics["Métriques et graphiques"]
    end
```

## 6. Références

1. N. Parikh et S. Boyd, *Proximal Algorithms*, **Foundations and Trends in Optimization**, vol. 1, no. 3, 2013, pp. 123–231. Ressources et code associés : [Stanford — Proximal Algorithms](https://web.stanford.edu/~boyd/papers/prox_algs.html).
2. M. Ashrafzadeh, M. Sadrani et S. H. Zolfani, “Deep learning and machine learning models for portfolio optimization: Enhancing return prediction with stock clustering,” *Results in Engineering*, vol. 27, 2025, article 106263. [https://doi.org/10.1016/j.rineng.2025.106263](https://doi.org/10.1016/j.rineng.2025.106263).
3. S. Boyd et al., “Distributed optimization and statistical learning via the alternating direction method of multipliers,” *Foundations and Trends in Machine Learning*, vol. 3, no. 1, 2011, pp. 1–122.
