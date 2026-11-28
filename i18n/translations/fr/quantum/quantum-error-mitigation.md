# Atténuation des erreurs quantiques

> **Domain:** quantum | **Difficulty:** master | **Safety:** green

*Document de référence uniquement. Vérifiez ces informations auprès de sources primaires et de professionnels qualifiés avant d'agir. Cette entrée n'est pas une source unique d'information.*

## Overview

L'atténuation des erreurs réduit l'effet du bruit sur les résultats d'un circuit quantique bruité. Elle exécute un ensemble de circuits et applique un post-traitement aux données mesurées. Elle ne corrige pas les erreurs pendant l'exécution, comme le fait la correction quantique d'erreurs ; elle ne peut donc utiliser que le résultat des circuits bruités. Le lecteur saura nommer les principales méthodes d'atténuation, dire ce que suppose chacune et dire ce que chacune coûte en mesures supplémentaires.

## Prerequisites

- L'entrée sur la correction quantique d'erreurs, ou une connaissance pratique de celle-ci.
- Une idée pratique de la valeur d'espérance et d'un algorithme variationnel, tel que le solveur quantique variationnel.
- Une formation en informatique quantique et en statistique pour les données échantillonnées. Cette entrée ne fournit pas cette formation.

## Materials & Tools

Aucun. Cette entrée décrit des méthodes et ne donne aucune étape logicielle, matérielle ou opérationnelle. Les éléments utilisés par les méthodes sont les suivants :

- Un processeur quantique bruité, du type que l'article sur le NISQ appelle dispositif NISQ.
- Un processeur classique, pour le post-traitement et pour l'optimiseur.
- Un ensemble de circuits, exécuté à la place d'un circuit unique.

## Procedure

1. Choisissez un circuit dont la sortie est une valeur d'espérance. Dans un algorithme variationnel, le processeur quantique calcule la valeur d'espérance du système par rapport à une observable, souvent l'hamiltonien, et un optimiseur classique améliore l'estimation.
2. Exécutez un ensemble de circuits, et non un seul. Les méthodes réduisent l'effet du bruit en exécutant cet ensemble et en post-traitant les données mesurées.
3. Choisissez une méthode. L'article sur le NISQ en cite trois : l'extrapolation à bruit nul, la vérification de symétrie et l'annulation probabiliste d'erreurs.
4. Pour l'extrapolation à bruit nul, amplifiez volontairement le bruit du circuit et extrapolez les résultats jusqu'à la limite de bruit nul. La méthode suppose que les erreurs évoluent de façon prévisible avec le niveau de bruit. Ajustez une fonction polynomiale ou exponentielle aux données bruitées pour inférer le résultat sans bruit.
5. Pour la vérification de symétrie, comparez chaque résultat mesuré à une loi de conservation du système, comme le nombre de particules ou le spin dans un problème de chimie. Écartez un résultat qui viole la symétrie, ou corrigez-le par post-sélection.
6. Pour l'annulation probabiliste d'erreurs, écrivez les opérations idéales comme des combinaisons linéaires d'opérations bruitées pouvant être exécutées sur le matériel. Le surcoût d'échantillonnage croît généralement de façon exponentielle avec le taux d'erreur.
7. Prévoyez le coût. L'atténuation demande plus de mesures que le circuit non atténué. Une variante de l'extrapolation à bruit nul assistée par la pureté atteint des niveaux d'erreur plus élevés, là où l'extrapolation classique échoue, au prix de mesures supplémentaires.

Les sources consultées pour cette entrée ne donnent aucun chiffre pour le surcoût d'une méthode ; aucun n'est donc donné ici. Le lecteur doit reprendre ce chiffre d'une source primaire.

## Safety Notes

- Cette entrée ne décrit aucun danger physique. Le danger est un résultat erroné. Une valeur atténuée peut paraître plus précise qu'elle ne l'est, et chaque méthode ne tient que dans ses hypothèses.
- L'annulation probabiliste d'erreurs ne convient qu'aux circuits relativement peu bruités, car son surcoût d'échantillonnage croît de façon exponentielle avec le taux d'erreur.
- Le choix de la méthode doit être adapté au problème et au matériel. Vérifiez le résultat auprès d'une source primaire avant de vous y fier.

## Verification

- **Status:** draft
- **Tested by:** —
- **Date:** —

## Sources

- Noisy intermediate-scale quantum computing (CC-BY-SA-4.0, en)
- Quantum error correction (CC-BY-SA-4.0, en)
- Quantenfehlerkorrektur (CC-BY-SA-4.0, de)
- Variational quantum eigensolver (CC-BY-SA-4.0, en)
