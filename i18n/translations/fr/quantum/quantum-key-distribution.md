# Bases de la distribution quantique de clés

> **Domain:** quantum | **Difficulty:** journeyman | **Safety:** green

*Document de référence uniquement. Vérifiez ces informations auprès de sources primaires et de professionnels qualifiés avant d'agir. Cette entrée n'est pas une source unique d'information.*

## Overview

La distribution quantique de clés (QKD) permet à deux parties de produire une clé secrète commune et aléatoire. Elle leur permet aussi de détecter un tiers qui aurait mesuré la clé, et elle rejette la clé lorsque cela se produit. La QKD ne produit que la clé ; elle ne transporte pas les données des messages. Le lecteur saura suivre les étapes du BB84, expliquer le contrôle d'erreurs qui révèle un espion et énoncer les conditions que la clé doit remplir avant d'être utilisée.

## Prerequisites

- Une idée de base du chiffrement symétrique et du masque jetable (one-time pad).
- Une idée de base de la polarisation des photons comme système quantique à deux états.
- Un canal classique authentifié entre les deux parties. La QKD en dépend généralement, et l'entrée consacrée à sa mise en place n'est pas traitée ici.

## Materials & Tools

Aucun. Cette entrée décrit le protocole et ne donne aucune étape de construction, de câblage ou d'utilisation. Les éléments qu'utilise un système QKD sont les suivants :

- Des photons uniques, chacun portant un bit sous la forme d'un état de polarisation orthogonal.
- Un câble à fibre optique comme canal quantique.
- Des rotateurs de Faraday, qui fixent la base de mesure en tournant la polarisation de 0 ou 45 degrés.
- Un séparateur de faisceau polarisant et des détecteurs de photon unique chez le récepteur.
- Un canal classique public, qui doit être authentifié.
- Un algorithme de chiffrement symétrique, comme l'Advanced Encryption Standard, qui utilise la clé pour chiffrer les messages.

## Procedure

1. Envoyez des photons uniques. L'émetteur code chaque bit comme un état de polarisation dans l'une de deux bases, et envoie les photons par le canal quantique.
2. Mesurez dans une base aléatoire. Le récepteur choisit une base au hasard pour chaque photon. Un séparateur de faisceau polarisant et des détecteurs de photon unique lisent la sortie.
3. Comparez les bases. Les deux parties annoncent leurs bases par le canal public. Elles ne conservent que les bits pour lesquels elles ont utilisé la même base.
4. Vérifiez la présence d'un espion. L'émetteur choisit au hasard la moitié des bits concordants et les divulgue, afin que le taux d'erreur puisse être estimé. Un espion qui mesure la clé doit introduire des erreurs détectables.
5. Comparez le taux d'erreur au seuil. Si le niveau d'écoute est inférieur à un seuil, les parties peuvent produire une clé dont la sécurité est garantie. S'il est supérieur au seuil, aucune clé sûre n'est possible.
6. Rejetez la clé au-dessus du seuil. La clé est rejetée et la génération et la transmission de clé recommencent. La communication est interrompue lorsqu'aucune clé sûre n'est possible.
7. Réconciliez et amplifiez. En dessous du seuil, les parties appliquent une réconciliation d'information et une amplification de confidentialité pour créer la clé secrète commune.
8. N'utilisez la clé qu'avec un chiffrement sûr. La QKD produit la clé. Un message est ensuite chiffré avec un algorithme symétrique, ou avec un masque jetable dont la clé est aléatoire, au moins aussi longue que le message, et jamais réutilisée.

Les sources consultées pour cette entrée ne donnent ni seuil d'erreur, ni longueur de clé, ni distance. Cette entrée ne fournit donc aucun chiffre pour eux. Le lecteur doit reprendre ces chiffres d'une source primaire ou auprès d'un professionnel qualifié.

## Safety Notes

- Réutilisation de la clé : une clé de masque jetable ne doit jamais être réutilisée, en totalité ou en partie. La réutilisation détruit la sécurité du système.
- Aléa : une clé de masque jetable doit être vraiment aléatoire. Une clé qui ne l'est pas n'est pas sûre pour cet usage.
- Authentification : la QKD dépend généralement d'un canal classique authentifié. Ce canal exige une clé symétrique ou des clés publiques déjà en place.
- Seuil : si le taux d'erreur est supérieur au seuil, rejetez la clé. N'utilisez pas une clé que le contrôle a rejetée.
- Cette entrée ne donne aucune étape matérielle. Ne construisez pas de système QKD à partir d'elle.
- Compétence : un déploiement de QKD exige une formation en cryptographie et en physique du canal, que cette entrée ne fournit pas.

## Verification

- **Status:** draft
- **Tested by:** —
- **Date:** —

## Sources

- Quantum key distribution (CC-BY-SA-4.0, en)
- BB84 (CC-BY-SA-4.0, en)
- One-time pad (CC-BY-SA-4.0, en)
- Quantenschlüsselaustausch (CC-BY-SA-4.0, de)
