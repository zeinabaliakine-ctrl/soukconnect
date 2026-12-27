# Prédictions · TP4 (IA éteinte)

| Besoin de SoukConnect | Structure choisie | Opération dominante | Complexité prédite |
|---|---|---|---|
| Annuler la dernière modification du panier | pile | pop()| O(1) |
| Préparer les commandes dans l'ordre d'arrivée |file  | popleft()| O(1) |
| Retrouver un produit par sa référence (SKU) |Table de hachage  | recherche par cle| O(1) |
| Retirer le premier élément d'une liste Python (`list.pop(0)`) | — | | O(n) |

Prédiction : si la recherche linéaire prend 1 unité pour 1 000 produits, elle prendra 100 unités pour 100 000.


note_personnelle : je n'ai jamais etudié les structures de donnees, j'ai donc demandé à une IA de m'expliquer les fondamentaux et les idees derrieres; et j'ai ensuite utilisé ces explications pour repondre

LES RESULTATS OBTENUS :
   n | linéaire (ms) |    index (ms) |   pop(0) (ms) |  popleft (ms)
 1000|       0.08394 |       0.00014 |       0.12908 |       0.06504
10000|       1.46622 |       0.00015 |      13.21847 |       1.37580
100000|       8.98780|       0.00014 |    1386.23409 |       7.80275


Quand n est multiplié par 10, la recherche par index reste à peu près constante  : O(1)
La recherche linéaire et popleft sont environ multipliés par 10 : O(n)
pop(0) est multiplié par environ 100 : O(n²).

Les complexites de popleft et pop ne sont pas conformes aux miennes

un seul pop est rapide mais pour vide une liste avec pop(0) il doit a chaque fois decaler tous les autres elements pour eviter les trous donc plus la liste est grande plus ca prend du temps