# Conception de qubits supraconducteurs

> **Domain:** quantum | **Difficulty:** master | **Safety:** green

*Document de référence uniquement. Vérifiez ces informations auprès de sources primaires et de professionnels qualifiés avant d'agir. Cette entrée n'est pas une source unique d'information.*

## Overview

Un qubit supraconducteur est un circuit LC non linéaire construit autour d'une jonction Josephson. Sa conception fixe le rapport entre l'énergie de Josephson et l'énergie de charge, la capacité de shunt et le couplage au résonateur. Ces choix déterminent la sensibilité du qubit au bruit de charge et la facilité avec laquelle on peut le piloter. Le lecteur saura expliquer le compromis du transmon et nommer les vérifications de conception dont dépend ce compromis.

## Prerequisites

- L'entrée sur l'électronique de commande quantique et l'entrée sur les résonateurs de lecture, ou l'idée équivalente d'un résonateur micro-onde couplé à un qubit.
- Une bonne connaissance des systèmes quantiques à deux niveaux et des circuits LC.
- Une formation à la conception de dispositifs supraconducteurs, que cette entrée ne fournit pas.

## Materials & Tools

Aucun. Cette entrée décrit des principes de conception et ne donne aucune étape de fabrication, de câblage ou de test. Les éléments utilisés par la conception sont les suivants :

- Une jonction Josephson : deux supraconducteurs reliés par un lien faible, tel qu'une fine barrière isolante.
- Un grand condensateur de shunt, qui met la jonction en dérivation.
- Un résonateur : un guide d'onde coplanaire sur la puce, un résonateur LC supraconducteur ou une cavité de haute pureté.
- Métal supraconducteur : principalement l'aluminium, le niobium et, plus récemment, le tantale.
- Un substrat : silicium à surface oxydée ou saphir.

## Procedure

1. Choisissez la jonction. Une jonction Josephson est constituée de deux supraconducteurs couplés par un lien faible. Ce lien peut être une fine barrière isolante, un court métal non supraconducteur ou un étranglement physique.
2. Rendez l'énergie de Josephson grande par rapport à l'énergie de charge. Les transmons ont un rapport EJ/EC nettement supérieur à 1. Ce rapport est augmenté en mettant la jonction en dérivation avec un condensateur supplémentaire de grande taille.
3. Acceptez le coût du grand rapport. Les niveaux d'énergie deviennent insensibles à la charge de décalage, ce qui allonge le temps de déphasage. L'anharmonicité, alpha = (E21 - E10) / E10, est réduite. L'écart entre niveaux d'énergie doit rester suffisamment non uniforme pour adresser sélectivement les deux premiers niveaux.
4. Construisez le qubit comme un circuit LC non linéaire. Un condensateur et une jonction Josephson donnent des niveaux d'énergie inégalement espacés, de sorte que les deux premiers niveaux peuvent être adressés individuellement.
5. Couplez le qubit à un résonateur. Les qubits supraconducteurs ont généralement besoin d'un résonateur pour les protéger du bruit ambiant et pour les coupler entre eux.
6. Choisissez les métaux et le substrat. Les supraconducteurs sont principalement l'aluminium, le niobium et, plus récemment, le tantale. Les substrats sont le silicium ou le saphir.
7. Exigez des éléments identiques. Le comportement idéal exige que la dispersion des paramètres entre des éléments de circuit nominalement identiques soit nulle. Les dispositifs réels n'atteignent pas toujours cet idéal.

Les sources consultées pour cette entrée ne donnent ni les objectifs de cohérence, ni les dispersions de paramètres, ni les rendements de fabrication qu'une conception doit atteindre. Cette entrée ne donne donc aucun chiffre à ce sujet. Le lecteur doit reprendre ces valeurs d'une source primaire ou auprès d'un professionnel qualifié.

## Safety Notes

- Fonctionnement cryogénique : les qubits supraconducteurs doivent être refroidis à des températures ultra-basses. Seul le personnel formé utilise les cryostats, selon les procédures du fabricant.
- Fabrication et test : cette entrée ne donne aucune étape de fabrication, de câblage ou de test. Ne construisez ni n'alimentez de matériel à qubits à partir d'elle.
- Risque de conception : une conception au faible rapport énergie de Josephson / énergie de charge est sensible au bruit de charge. Une conception à trop faible anharmonicité ne peut pas être adressée sélectivement. Vérifiez la conception auprès d'une source primaire.
- Compétence : la conception de dispositifs supraconducteurs exige une formation que cette entrée ne fournit pas.

## Verification

- **Status:** draft
- **Tested by:** —
- **Date:** —

## Sources

- Transmon (CC-BY-SA-4.0, en)
- Josephson effect (CC-BY-SA-4.0, en)
- Josephson-Effekt (CC-BY-SA-4.0, de)
- Circuit quantum electrodynamics (CC-BY-SA-4.0, en)
- Superconducting quantum computing (CC-BY-SA-4.0, en)
