# Résonateurs de lecture

> **Domain:** quantum | **Difficulty:** journeyman | **Safety:** green

*Document de référence uniquement. Vérifiez ces informations auprès de sources primaires et de professionnels qualifiés avant d'agir. Cette entrée n'est pas une source unique d'information.*

## Overview

Un résonateur de lecture est un résonateur micro-onde couplé à un qubit supraconducteur. L'état du qubit décale la fréquence de résonance du résonateur ; mesurer cette fréquence révèle donc l'état. Le lecteur saura expliquer ce décalage dispersif et nommer les types de résonateurs qu'utilisent les puces supraconductrices.

## Prerequisites

- L'entrée sur l'électronique de commande quantique, qui décrit le trajet du signal micro-onde jusqu'au qubit.
- Une idée de base de la fréquence de résonance et d'un résonateur micro-onde.

## Materials & Tools

Aucun. Cette entrée décrit des principes et ne donne aucune étape de construction, de câblage ou d'utilisation. Les éléments qu'elle cite sont les suivants :

- Un résonateur : un résonateur à guide d'onde coplanaire intégré à la puce, un résonateur LC supraconducteur ou une cavité de haute pureté.
- Un métal supraconducteur pour le résonateur : principalement l'aluminium, le niobium et, plus récemment, le tantale.
- Un substrat : silicium à surface oxydée ou saphir.
- Des filtres et des amplificateurs entre la puce et l'équipement extérieur.

## Procedure

1. Couplez le qubit à un résonateur. Les qubits supraconducteurs ont généralement besoin d'un résonateur pour les protéger du bruit ambiant et pour les coupler entre eux.
2. Choisissez le type de résonateur. Un résonateur à guide d'onde coplanaire sur la puce est courant. Un résonateur demi-onde coupe le conducteur central en deux points. Un résonateur quart d'onde est court-circuité à la masse à une extrémité et couplé capacitivement à une ligne d'alimentation à l'autre.
3. Adaptez l'impédance de la ligne aux 50 ohms de l'équipement micro-onde, afin que le signal ne soit pas partiellement réfléchi à l'interface.
4. Laissez le qubit décaler le résonateur. La fréquence de résonance du résonateur est décalée de façon dispersive par l'état du qubit.
5. Placez des filtres et des amplificateurs dans la chaîne, à l'intérieur du réfrigérateur à dilution, pour que le qubit puisse être lu depuis l'extérieur.
6. Lisez l'état du qubit en mesurant le résonateur. La lecture est une mesure quantique du qubit.

Les sources consultées pour cette entrée ne donnent ni l'ampleur du décalage, ni la condition permettant de distinguer les deux états, ni la manière dont la lecture échoue. Cette entrée ne donne donc aucune procédure en cas d'échec. Le lecteur doit reprendre ces chiffres d'une source primaire ou auprès d'un professionnel qualifié.

## Safety Notes

- Étages cryogéniques : le programme d'électronique à quanta de flux du NIST décrit un qubit monté sur un étage à 10 mK. Seul le personnel formé utilise les cryostats, selon les procédures du fabricant.
- Matériel de lecture micro-onde : cette entrée ne donne aucune étape de câblage, d'alimentation ou d'utilisation. Ne construisez ni n'alimentez d'électronique de lecture à partir d'elle.
- Compétence : le travail sur du matériel cryogénique ou micro-onde exige une formation et une supervision que cette entrée ne fournit pas.

## Verification

- **Status:** draft
- **Tested by:** —
- **Date:** —

## Sources

- Superconducting quantum computing (CC-BY-SA-4.0, en)
- Circuit quantum electrodynamics (CC-BY-SA-4.0, en)
- Quantencomputer (CC-BY-SA-4.0, de)
- Flux Quantum Electronics (public-domain, en)
