# Algorithmique : exercices d'entretien

Ce dossier contient 16 exercices classiques pour pratiquer les bases souvent
évaluées en entretien. Essaie d'abord chaque fonction dans `exercices/`, puis
compare ton approche avec le fichier correspondant dans `sol/`.

## Exercices

| # | Sujet | Technique principale |
| --- | --- | --- |
| 01 | Recherche linéaire | Parcours |
| 02 | Recherche binaire | Diviser pour régner |
| 03 | Two Sum | Table de hachage |
| 04 | Palindrome | Deux pointeurs |
| 05 | Anagrammes | Comptage / table de hachage |
| 06 | Fusionner deux tableaux triés | Deux pointeurs |
| 07 | Parenthèses valides | Pile |
| 08 | Somme maximale d'un sous-tableau | Kadane / programmation dynamique |
| 09 | Supprimer les doublons d'un tableau trié | Deux pointeurs |
| 10 | Fusionner des intervalles | Tri et balayage |
| 11 | Plus longue sous-chaîne sans répétition | Fenêtre glissante |
| 12 | Inverser une liste chaînée | Pointeurs |
| 13 | Détecter un cycle dans une liste chaînée | Lièvre et tortue |
| 14 | Plus court chemin dans un graphe non pondéré | Parcours en largeur (BFS) |
| 15 | Escalier | Programmation dynamique |
| 16 | Fibonacci et coefficient binomial | Récursivité (bonus : itératif) |

## Méthodes classiques

### 1. Clarifier le problème avant de coder

Précise le format des entrées et sorties, les contraintes, les doublons,
l'ordre attendu et le comportement sur une entrée vide ou invalide. Écris un
ou deux exemples, puis identifie les cas limites.

### 2. Mesurer la complexité

Exprime le temps et la mémoire supplémentaires en fonction de la taille `n` :

- `O(1)` : mémoire ou travail constant.
- `O(log n)` : l'espace de recherche est réduit à chaque étape, comme en
  recherche binaire.
- `O(n)` : un ou quelques parcours linéaires.
- `O(n log n)` : souvent le coût d'un tri.
- `O(n²)` : souvent deux parcours imbriqués.

Évalue séparément le temps et la mémoire. Une table de hachage peut réduire le
temps d'une solution quadratique à `O(n)`, au prix de `O(n)` mémoire.

### 3. Partir d'une solution simple, puis l'améliorer

Une recherche exhaustive sert souvent de point de départ. Vérifie sa
correction, calcule sa complexité, puis cherche une structure ou un invariant
qui évite de refaire le même travail. Une optimisation ne vaut que si elle
préserve le comportement attendu.

### 4. Tableaux et chaînes

- **Deux pointeurs** : avancer depuis les deux extrémités, ou parcourir deux
  séquences triées. Utile pour les palindromes et les fusions.
- **Fenêtre glissante** : maintenir une fenêtre valide et la déplacer sans
  recalculer tout son contenu. Utile pour les sous-tableaux ou sous-chaînes
  contigus.
- **Table de hachage / ensemble** : compter des occurrences ou tester une
  appartenance en temps moyen `O(1)`. Utile pour Two Sum et les anagrammes.
- **Tri puis balayage** : trier les éléments, puis les parcourir une fois pour
  combiner des plages ou détecter des chevauchements.

### 5. Pile et file

- Une **pile** suit le principe dernier entré, premier sorti (LIFO). Elle
  convient aux parenthèses, à l'analyse d'expressions et aux parcours en
  profondeur itératifs.
- Une **file** suit le principe premier entré, premier sorti (FIFO). Avec une
  file, le parcours en largeur (BFS) visite un graphe par distance croissante
  et trouve un plus court chemin dans un graphe non pondéré.

Pour un parcours de graphe, garde un ensemble `visited` afin de ne pas visiter
un sommet plusieurs fois ni boucler sur un cycle.

### 6. Recherche binaire

Sur des données triées, compare l'élément du milieu à la cible et élimine
chaque fois la moitié impossible. L'algorithme prend `O(log n)` temps.
Maintiens clairement les bornes de recherche et vérifie les cas limites
(tableau vide, un élément, cible absente).

### 7. Listes chaînées et pointeurs

Conserve une référence vers le prochain nœud avant de modifier un lien.
Pour détecter un cycle, le pointeur lent avance d'un nœud et le rapide de deux :
ils se rencontrent s'il existe un cycle. Ces techniques utilisent `O(1)`
mémoire supplémentaire.

### 8. Diviser pour régner et récursion

Décompose le problème en sous-problèmes plus petits, résous-les, puis combine
les résultats. Définis toujours le cas de base et assure-toi que chaque appel
se rapproche de ce cas. Considère aussi la profondeur de pile.

### 9. Programmation dynamique

Quand des sous-problèmes se répètent, mémorise leurs résultats (mémoïsation)
ou calcule-les dans un ordre défini (tabulation). Identifie :

1. l'état qui décrit un sous-problème ;
2. la relation de récurrence ;
3. les cas de base ;
4. l'ordre de calcul et la mémoire nécessaire.

Pour l'escalier, le nombre de façons d'atteindre `n` dépend des résultats pour
`n - 1` et `n - 2`; seules les deux valeurs précédentes sont nécessaires.

## Conseils d'entretien

Explique l'idée avant l'implémentation, justifie l'invariant que tu maintiens,
puis donne la complexité. Après avoir codé, teste une entrée vide, un seul
élément, des doublons, des valeurs extrêmes et un cas où la réponse n'existe
pas. Les solutions fournies incluent de petites assertions exécutables.
