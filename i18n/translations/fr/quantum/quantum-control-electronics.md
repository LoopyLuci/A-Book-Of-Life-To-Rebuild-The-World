# Électronique de commande quantique

> **Domain:** quantum | **Difficulty:** journeyman | **Safety:** green

*Document de référence uniquement. Vérifiez ces informations auprès de sources primaires et de professionnels qualifiés avant d'agir. Cette entrée n'est pas une source unique d'information.*

## Overview

Les qubits supraconducteurs sont pilotés par des impulsions micro-ondes de forme définie, et c'est l'électronique de commande qui produit ces impulsions. Cette entrée permet de suivre le chemin du signal depuis une instruction numérique jusqu'à une impulsion à la fréquence du qubit, et de nommer l'étape à laquelle appartient chaque élément matériel. Le NIST a signalé en 2023 des fidélités de porte à un seul qubit supérieures à 99.5 pour cent, limitées par la cohérence du qubit, avec des impulsions de commande issues de circuits numériques supraconducteurs.

## Prerequisites

- Une notion de base de sinusoïde, d'amplitude et de phase.
- L'idée d'un qubit comme système quantique à deux niveaux.

## Materials & Tools

Aucun. Cette entrée décrit des principes et ne donne aucune étape de construction, de câblage ou d'utilisation. Les instruments cités dans la procédure sont un générateur de formes d'onde arbitraires (AWG) et une source micro-onde qui fournit la fréquence porteuse.

## Procedure

1. Partez d'une instruction numérique. Le processeur hôte envoie un signal numérique ou une séquence de bits à la couche de commande et de mesure.
2. Convertissez le signal numérique en forme d'onde de commande. La couche de commande et de mesure transforme les signaux numériques en signaux de commande analogiques ou ondulatoires.
3. Construisez l'enveloppe de la forme d'onde. Un AWG définit la forme d'onde par des points de passage : des valeurs de tension cibles à des instants fixes. Il passe d'un point à l'autre ou interpole entre eux.
4. Ajoutez la porteuse. La fréquence maximale d'un AWG est généralement de quelques gigahertz, alors que les qubits supraconducteurs fonctionnent aux fréquences micro-ondes. Deux sinusoïdes déphasées de 90 degrés, chacune modulée en amplitude par les données I et Q puis additionnées, donnent n'importe quelle amplitude et phase à la fréquence porteuse.
5. Envoyez l'impulsion au qubit par l'intermédiaire d'un résonateur. Les impulsions traversent un résonateur micro-onde couplé capacitivement au qubit. Le résonateur est désaccordé par rapport au qubit.
6. Appliquez la commande pendant une durée déterminée. L'évolution naturelle du qubit sous la commande réalise une porte à un seul qubit une fois ce temps écoulé.
7. Gardez plusieurs canaux synchronisés. Un AWG multicanal peut faire fonctionner ses canaux avec des décalages de phase précisément contrôlés.
8. Lisez l'état du qubit par une mesure quantique. Cette entrée ne décrit pas la construction du matériel de lecture.
9. Vérifiez la sortie. Un AWG peut alimenter un dispositif sous test et analyser le résultat pour confirmer son bon fonctionnement ou trouver une panne. Appliquez le même contrôle à la chaîne de commande : si la sortie mesurée ne correspond pas à la forme d'onde prévue, arrêtez-vous et trouvez la panne avant de faire fonctionner le qubit.

## Safety Notes

- Étages cryogéniques : les qubits supraconducteurs sont refroidis bien en dessous de la température ambiante. Le programme du NIST décrit un qubit monté sur un étage à 10 mK. Seul le personnel formé utilise les cryostats, selon les procédures du fabricant.
- Matériel de commande micro-onde : cette entrée ne donne aucune étape de câblage, d'alimentation ou d'utilisation. Ne construisez ni n'alimentez d'électronique de commande à partir de celle-ci.
- Compétence : le travail sur du matériel cryogénique ou micro-onde exige une formation et une supervision que cette entrée ne fournit pas.

## Verification

- **Status:** draft
- **Tested by:** —
- **Date:** —

## Sources

- Superconducting quantum computing (CC-BY-SA-4.0, en)
- Arbitrary waveform generator (CC-BY-SA-4.0, en)
- In-phase and quadrature components (CC-BY-SA-4.0, en)
- Quantencomputer (CC-BY-SA-4.0, de)
- Flux Quantum Electronics (public-domain, en)
