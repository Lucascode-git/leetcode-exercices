# Patterns LeetCode

Les techniques qui reviennent le plus souvent. Pour chacune : ce que c'est, le signal qui doit me la faire penser, un problème pour la pratiquer.
Je commence par la partie 1 (problèmes faciles). Les parties 2 et 3 viendront plus tard : je n'ai pas besoin de les connaître maintenant.

## L'échelle des complexités

Du plus rapide au plus lent, pour `n` éléments :

| Notation | En clair | Exemple |
|---|---|---|
| `O(1)` | toujours le même travail, quelle que soit la taille | lire `d["clé"]` dans un dictionnaire |
| `O(log n)` | on coupe le problème en deux à chaque étape | chercher un mot dans un dictionnaire papier |
| `O(n)` | un seul passage sur les données | compter les lettres d'un mot |
| `O(n log n)` | trier | `sorted(liste)` |
| `O(n²)` | une boucle dans une boucle | comparer chaque élément à tous les autres |

On parle aussi de complexité en **espace** : la mémoire en plus que le code utilise. Un dictionnaire qui stocke une entrée par lettre prend `O(n)` en espace.

## 1. Les bases (problèmes faciles, à faire maintenant)

**Hashmap count / lookup (dictionnaire ou ensemble)**
- Ce que c'est : ranger les éléments dans un `dict` ou un `set` pour compter, ou pour savoir en `O(1)` si un élément a déjà été vu.
- Signal : « compter », « déjà vu ? », « doublon », « trouver la paire qui fait… ».
- Pratique : 217 Contains Duplicate, 242 Valid Anagram, 383 Ransom Note, 1 Two Sum.
- Complexité typique : `O(n)`.

**Two pointers (deux pointeurs)**
- Ce que c'est : deux positions dans une liste ou une chaîne, souvent une au début et une à la fin, qui avancent l'une vers l'autre.
- Signal : liste triée, palindrome, « comparer les deux bouts ».
- Pratique : 125 Valid Palindrome, 167 Two Sum II.
- Complexité typique : `O(n)`.

**Stack (pile)**
- Ce que c'est : une liste où l'on ajoute et retire toujours par la fin (`append`, `pop`), comme une pile d'assiettes.
- Signal : parenthèses, « le dernier ouvert est le premier fermé », annuler une action.
- Pratique : 20 Valid Parentheses.
- Complexité typique : `O(n)`.

**Binary search (recherche dichotomique)**
- Ce que c'est : dans une liste triée, regarder le milieu, puis ne garder que la moitié où peut se trouver la réponse.
- Signal : liste triée, « trouver la position de… ».
- Pratique : 704 Binary Search.
- Complexité typique : `O(log n)`.

**Un seul passage avec mémoire (running min / max)**
- Ce que c'est : parcourir une fois en retenant le meilleur résultat vu jusqu'ici.
- Signal : « le meilleur moment pour… », « le maximum jusqu'ici ».
- Pratique : 121 Best Time to Buy and Sell Stock.
- Complexité typique : `O(n)`.

**Prefix sum (sommes cumulées)**
- Ce que c'est : précalculer la somme depuis le début jusqu'à chaque position, pour obtenir la somme de n'importe quel morceau en une soustraction.
- Signal : « somme entre la position i et la position j », plusieurs fois.
- Pratique : 303 Range Sum Query Immutable.
- Complexité typique : `O(n)` pour préparer, puis `O(1)` par question.

**Bit manipulation (opérations sur les bits)**
- Ce que c'est : utiliser les opérations binaires, comme `^` (ou exclusif), pour annuler les paires.
- Signal : « chaque élément apparaît deux fois sauf un ».
- Pratique : 136 Single Number.
- Complexité typique : `O(n)`.

## 2. La suite (problèmes moyens, plus tard)

**Sliding window (fenêtre glissante)**
- Ce que c'est : une portion de la liste qui s'agrandit à droite et se réduit à gauche, sans tout recalculer.
- Signal : « la plus longue sous-chaîne qui… », « sur k éléments consécutifs ».
- Pratique : 3 Longest Substring Without Repeating Characters.

**Intervals (intervalles)**
- Ce que c'est : trier des intervalles par leur début, puis fusionner ceux qui se chevauchent.
- Signal : réunions, plages horaires, « fusionner ».
- Pratique : 56 Merge Intervals.

**Linked list : fast and slow pointers (listes chaînées)**
- Ce que c'est : deux pointeurs qui avancent à des vitesses différentes dans une liste chaînée.
- Signal : « y a-t-il une boucle ? », « le milieu de la liste ».
- Pratique : 206 Reverse Linked List, 141 Linked List Cycle.

**Heap (tas, file de priorité)**
- Ce que c'est : une structure qui donne toujours le plus petit (ou le plus grand) élément rapidement (`heapq` en Python).
- Signal : « les k plus grands », « le k-ième plus grand ».
- Pratique : 703 Kth Largest Element in a Stream.

**Greedy (glouton)**
- Ce que c'est : faire à chaque étape le meilleur choix local, quand on peut prouver que ça mène au meilleur résultat global.
- Signal : « le minimum de… », « peut-on atteindre… ».
- Pratique : 55 Jump Game.

## 3. Plus tard encore (arbres, graphes, récursion)

**Trees : DFS et BFS (arbres)**
- DFS : descendre au fond d'une branche avant de passer à la suivante (souvent en récursion). BFS : visiter niveau par niveau (avec une file).
- Pratique : 104 Maximum Depth of Binary Tree (DFS), 102 Binary Tree Level Order Traversal (BFS).

**Graphs (graphes)**
- Ce que c'est : des points reliés entre eux ; on les parcourt en DFS ou en BFS en retenant ce qui a déjà été visité.
- Signal : grille, îles, réseau, dépendances.
- Pratique : 200 Number of Islands.

**Backtracking (retour sur trace)**
- Ce que c'est : essayer un choix, explorer, puis l'annuler pour essayer le suivant.
- Signal : « toutes les combinaisons », « tous les sous-ensembles ».
- Pratique : 78 Subsets.

**Dynamic programming (programmation dynamique)**
- Ce que c'est : découper le problème en sous-problèmes et garder leurs résultats pour ne jamais les recalculer.
- Signal : « de combien de façons… », « le minimum ou le maximum », avec des choix qui se répètent.
- Pratique : 70 Climbing Stairs.
