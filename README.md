# leetcode-exercices

Suivi de mes exercices LeetCode : un problème par fichier (`0242_valid_anagram.py`), mon raisonnement en français à côté (`0242_valid_anagram.md`).
Les techniques à reconnaître sont dans [PATTERNS.md](PATTERNS.md).

## Suivi

| # | Problem | Difficulty | Date | Status | Time (min) | Pattern | Complexity |
|---|---|---|---|---|---|---|---|
| 242 | Valid Anagram | Easy | 2026-12-17 | solo | 10 | Hashmap count | O(n) |

## Les colonnes

**Status : comment j'ai résolu le problème.**
- `solo` : trouvé seul, sans aide.
- `hint` : il m'a fallu un indice (Claude, l'onglet Hints de LeetCode, une recherche).
- `failed` : pas trouvé, ou j'ai regardé la solution.

Le samedi, je refais d'abord les `failed`, puis les `hint`.

**Time (min) : mes minutes**, de la lecture de l'énoncé à la solution acceptée. Si ce temps baisse sur un même pattern, je progresse.

**Pattern : la technique utilisée**, en deux ou trois mots (voir [PATTERNS.md](PATTERNS.md)).
Exemple, 242 : compter les lettres de chaque mot dans un dictionnaire, puis comparer les comptes → `hashmap count`.
Devant un nouveau problème, je me demande quel pattern lui ressemble.

**Complexity : la vitesse de mon code quand les données grossissent.**
On ne compte pas des secondes : on regarde combien d'opérations le code fait selon la taille de l'entrée, notée `n`.
- `O(n)` : je parcours chaque élément une fois. Deux fois plus de données, deux fois plus de travail.
- `O(n²)` : une boucle dans une boucle. Deux fois plus de données, quatre fois plus de travail.

Exemple, 242 avec un dictionnaire : chaque mot est parcouru une fois → `O(n)`.
En entretien, la question qui suit presque toujours le code : « quelle est la complexité de ta solution ? ».