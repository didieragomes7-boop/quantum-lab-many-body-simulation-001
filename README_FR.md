# Quantum Lab — Simulation à plusieurs corps 001

**Auteur :** Didier Alves Gomes  
**Date :** Décembre 2026

## Présentation

Projet indépendant de physique computationnelle et
d'informatique quantique portant sur le modèle d'Ising
à champ transverse.

L'objectif est d'étudier un système de quatre spins
en interaction et de confronter les prédictions
mathématiques aux mesures d'un ordinateur quantique réel.

## Méthodologie

1. Construction de l'Hamiltonien.
2. Diagonalisation exacte.
3. Variation du champ transverse.
4. Calcul des observables physiques.
5. Evolution temporelle et intrication.
6. Décomposition de Trotter.
7. Simulation CPU et GPU.
8. Exécution sur IBM Quantum.
9. Analyse statistique des mesures.

## Résultats principaux

- Energie fondamentale : -3.42703409
- Gap énergétique : 0.09478759
- 61 configurations du champ transverse.
- 101 échantillons temporels.
- Entropie d'intrication maximale échantillonnée :
  0.85272273 bits.
- Fidélité maximale en simulation idéale : 99.853331%.
- 6144 tirs sur IBM Marrakesh.

## Résultats matériels

La configuration à cinq pas de Trotter présente
le plus faible écart absolu moyen parmi les trois
configurations expérimentales étudiées.

| Pas de Trotter | Ecart absolu moyen |
|---|---:|
| 2 | 0.077917 |
| 5 | 0.048512 |
| 10 | 0.077646 |

![Observables](figures/qpu_observables.png)

![Dynamique quantique](figures/entanglement_dynamics.png)

## Reproductibilité

Les données expérimentales sont archivées dans results/.

Après installation des dépendances, lancer :

    python src/analysis_007.py

Cette analyse ne nécessite aucun accès à IBM Quantum.

## Limites scientifiques

Le système étudié comporte seulement quatre spins.
Aucun avantage quantique ni transition de phase
thermodynamique ne sont démontrés.

La fidélité complète de l'état matériel n'a pas été mesurée.
Les incertitudes statistiques n'incluent pas les erreurs
systématiques du processeur.

La reproductibilité dans un environnement indépendant
reste à vérifier.

## Démarche de développement

Projet autodidacte réalisé avec l'assistance de ChatGPT
pour la formalisation mathématique, la programmation
et l'analyse scientifique.

Ce travail constitue un projet technique de portfolio,
et non une publication scientifique évaluée par les pairs.
