# Génération quantique de nombres aléatoires

> **Domain:** quantum | **Difficulty:** apprentice | **Safety:** green

*Document de référence uniquement. Vérifiez ces informations auprès de sources primaires et de professionnels qualifiés avant d'agir. Cette entrée n'est pas une source unique d'information.*

## Overview

Un logiciel seul est déterministe ; des nombres aléatoires impossibles à prédire exigent donc une source physique d'entropie. Un processus quantique peut être une telle source. Cette entrée explique comment un générateur vrai de nombres aléatoires est construit à partir d'une source physique, comment sa sortie est conditionnée et testée, et pourquoi l'imprévisibilité de la source doit être démontrée plutôt que supposée. Le lecteur saura nommer chaque étape et le test qui lui correspond.

## Prerequisites

- Une idée de base des probabilités et d'un bit aléatoire.
- La différence entre un générateur pseudo-aléatoire, qui est déterministe, et un générateur vrai de nombres aléatoires, qui utilise un processus physique.

## Materials & Tools

Aucun. Cette entrée décrit des principes et ne donne aucune étape de construction, de câblage ou d'utilisation. Les éléments qu'utilise un générateur sont les suivants :

- Une source physique d'entropie. L'article sur les générateurs de nombres aléatoires matériels en recense quatre types : bruit électrique, oscillateurs libres, chaos et effets quantiques.
- Un numériseur, qui transforme la sortie analogique en représentation binaire.
- Un conditionneur, qui est un extracteur d'aléa.
- Des tests de santé, exécutés sur le flux de bits.
- Un générateur pseudo-aléatoire cryptographiquement sûr, initialisé à partir de la source.
- Les documents de test du NIST : SP 800-90B pour la source d'entropie, et SP 800-22 pour les tests statistiques.

## Procedure

1. Choisissez la source physique d'entropie. La source doit être un processus physique qui ne peut pas être entièrement contrôlé, calculé ni prédit. Un effet quantique est un type de source. Un processus de bruit classique en est un autre.
2. Établissez une borne inférieure du taux d'entropie de la source. L'article sur les extracteurs d'aléa indique qu'une telle borne peut être établie pour une source faiblement aléatoire, et que c'est sur cette borne que s'appuie l'extracteur.
3. Numérisez la sortie. La source est généralement analogique ; un numériseur la convertit donc en représentation binaire.
4. Conditionnez les bits avec un extracteur d'aléa. L'extracteur prend la source faiblement aléatoire et une graine courte et uniformément aléatoire, et fournit une sortie qui semble indépendante de la source et uniformément distribuée. La source est toujours plus longue que la sortie.
5. Exécutez les tests de santé sur le flux de bits, comme le décrit l'article sur les générateurs de nombres aléatoires matériels.
6. Validez la source d'entropie selon les tests NIST SP 800-90B, qui fixent les principes de conception et les tests de validation des sources d'entropie.
7. Testez la sortie pour l'aléa statistique avec la suite NIST SP 800-22. Cette suite constitue une étape distincte de la validation.
8. Utilisez les bits vraiment aléatoires pour initialiser un générateur pseudo-aléatoire cryptographiquement sûr. Une manière courante de satisfaire les exigences de secret de l'usage cryptographique consiste à initialiser un générateur pseudo-aléatoire à partir d'un générateur vrai de nombres aléatoires. Un générateur matériel ne produit en général qu'un nombre limité de bits aléatoires par seconde.

Les sources consultées pour cette entrée ne donnent ni débit de bits, ni taille d'échantillon, ni seuil pour les tests de santé, ni note de réussite pour la suite statistique. Cette entrée ne fournit donc aucun chiffre pour eux. Le lecteur doit reprendre ces chiffres des documents du NIST eux-mêmes, ou d'un professionnel qualifié.

## Safety Notes

- Une sortie à faible entropie est le principal danger. Les algorithmes cryptographiques qui dépendent de nombres aléatoires à faible entropie peuvent être entièrement cassés. La sortie d'un générateur non validé ne doit pas servir à des clés ni à des nonces.
- Les seuls tests statistiques ne valident pas une source d'entropie. La validation est une étape distincte, selon les tests NIST SP 800-90B. Vérifiez la source par rapport à cette norme avant de vous y fier.
- Cette entrée ne donne aucune étape matérielle. Ne construisez pas de générateur à partir d'elle.
- Compétence : un générateur à usage cryptographique exige une formation en cryptographie et en statistique, que cette entrée ne fournit pas.

## Verification

- **Status:** draft
- **Tested by:** —
- **Date:** —

## Sources

- Hardware random number generator (CC-BY-SA-4.0, en)
- Randomness extractor (CC-BY-SA-4.0, en)
- Random Bit Generation (public-domain, en)
- Zufallszahlengenerator (CC-BY-SA-4.0, de)
