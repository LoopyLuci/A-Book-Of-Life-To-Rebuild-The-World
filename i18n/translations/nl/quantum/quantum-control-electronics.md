# Elektronica voor kwantumbesturing

> **Domain:** quantum | **Difficulty:** journeyman | **Safety:** green

*Alleen referentiemateriaal. Controleer deze informatie aan de hand van primaire bronnen en gekwalificeerde professionals voordat u erop handelt. Dit artikel is niet de enige bron van informatie.*

## Overview

Supergeleidende qubits worden aangestuurd met gevormde microgolfpulsen, en de besturingselektronica maakt die pulsen. Dit artikel laat de lezer het signaalpad volgen van een digitale instructie tot een puls op de qubitfrequentie, en benoemen in welke fase elk hardwareonderdeel thuishoort. Het NIST meldde in 2023 eenqubit-poortfideliteiten boven 99.5 procent, beperkt door de coherentie van de qubit, met besturingspulsen uit supergeleidende digitale schakelingen.

## Prerequisites

- Een basisidee van een sinusgolf, zijn amplitude en zijn fase.
- Het idee van een qubit als tweeniveau-kwantumsysteem.

## Materials & Tools

Geen. Dit artikel beschrijft principes en geeft geen bouw-, bedraad- of bedieningsstappen. De instrumenten die in de procedure worden genoemd zijn een arbitraire golfvormgenerator (AWG) en een microgolfbron die de draaggolffrequentie levert.

## Procedure

1. Begin met een digitale instructie. De hostprocessor stuurt een digitaal signaal of een bitreeks naar de laag voor besturing en meting.
2. Zet het digitale signaal om in een besturingsgolfvorm. De laag voor besturing en meting zet digitale signalen om in analoge of golfvormige besturingssignalen.
3. Bouw de omhullende van de golfvorm. Een AWG definieert de golfvorm als routepunten: spanningsdoelen op vaste tijdstippen. Hij springt tussen die punten of interpoleert ertussen.
4. Voeg de draaggolf toe. De maximale frequentie van een AWG is meestal enkele gigahertz, terwijl supergeleidende qubits werken op microgolffrequenties. Twee sinusgolven die 90 graden uit fase lopen, elk amplitudegemoduleerd met de I- en Q-gegevens en daarna opgeteld, leveren elke gewenste amplitude en fase op de draaggolffrequentie.
5. Stuur de puls via een resonator naar de qubit. Pulsen gaan door een microgolfresonator die capacitief aan de qubit is gekoppeld. De resonator is ontstemd ten opzichte van de qubit.
6. Pas de aansturing toe gedurende een vaste tijd. De natuurlijke evolutie van de qubit onder de aansturing voert na die tijd een eenqubit-poort uit.
7. Houd meerdere kanalen synchroon. Een AWG met meerdere kanalen kan zijn kanalen uitvoeren met nauwkeurig geregelde faseverschuivingen.
8. Lees de qubit uit met een kwantummeting. Dit artikel beschrijft niet hoe de uitleeshardware is gebouwd.
9. Controleer de uitvoer. Een AWG kan een te testen apparaat voeden en het resultaat analyseren om correcte werking te bevestigen of een fout te vinden. Gebruik dezelfde controle op de besturingsketen: als de gemeten uitvoer niet overeenkomt met de beoogde golfvorm, stop dan en zoek de fout voordat u de qubit laat werken.

## Safety Notes

- Cryogene trappen: supergeleidende qubits worden ver onder kamertemperatuur gekoeld. Het NIST-programma beschrijft een qubit op een trap van 10 mK. Alleen getraind personeel bedient cryostaten, volgens de procedures van de fabrikant.
- Microgolfbesturingshardware: dit artikel geeft geen bedraad-, voedings- of bedieningsstappen. Bouw of voed geen besturingselektronica op basis hiervan.
- Bekwaamheid: werk aan cryogene of microgolfhardware vereist training en toezicht die dit artikel niet biedt.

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
