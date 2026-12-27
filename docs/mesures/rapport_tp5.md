# Rapport de mesures · TP5

Binôme : pas de binome· Date : 2026-12-28· Machine : processeur Intel Core i5 , mémoire 8Go, Python 3.15

## 1. Prédictions (écrites AVANT de lancer le script, IA éteinte)

| Opération | Complexité prédite | Temps prédit pour n = 100 000 si n = 1 000 prend 1 unité |
|---|---|---|
| Filtre linéaire d'une fourchette de prix | O(n) | 100 unités |
| Recherche dans l'arbre binaire (prix aléatoires) | O(log n) | 1.6609 unités |
| Liste triée + bisect | O(log n) | 1.6609unités |
| Construction de l'arbre avec des prix déjà triés | O(n^2) | doubler n multiplie le temps par 4 |

## 2. Mesures

  n |    h |   linéaire |     arbre |    bisect   (ms/requête)
     1000 |   23 |     0.1963 |    0.0124 |    0.0031
    10000 |   30 |     2.1407 |    0.0052 |    0.0018
   100000 |   39 |    16.0828 |    0.0050 |    0.0024


![Courbe temps = f(n)](courbe_tp5.png)

## 3. Interprétation (trois phrases au minimum)

1. elles concordent pour le filtre lineaire, pour l’arbre et bisect, les temps varient trop pour confirmer. Pour l’arbre dégénéré, le temps est multiplié par 3,72 puis 3,98, proche de 4 prévu.


2. On constate une variation du temps : les causes peuvent etre le processeur et le calcul des decimals prennent aussi plus de temps

3. Je recommande un arbre binaire de recherche car Il permettra de trouver rapidement les produits entre 100 et 300 DH et à condition que les branches gauche et droite de l'arbre  doivent avoir des hauteurs proches.