# Mitigatie van kwantumfouten

> **Domain:** quantum | **Difficulty:** master | **Safety:** green

*Alleen referentiemateriaal. Controleer deze informatie aan de hand van primaire bronnen en gekwalificeerde professionals voordat u erop handelt. Dit artikel is niet de enige bron van informatie.*

## Overview

Foutmitigatie vermindert het effect van ruis op de resultaten van een ruisachtig kwantumcircuit. Het voert een reeks circuits uit en past nabewerking toe op de gemeten gegevens. Het corrigeert fouten niet tijdens de uitvoering, zoals kwantumfoutcorrectie dat wel doet, dus het kan alleen het resultaat van de ruisachtige circuits gebruiken. De lezer kan de belangrijkste mitigatiemethoden noemen, zeggen wat elke methode veronderstelt, en zeggen wat elke methode aan extra metingen kost.

## Prerequisites

- Het artikel over kwantumfoutcorrectie, of een werkende kennis ervan.
- Een werkend idee van een verwachtingswaarde en van een variatieel algoritme, zoals de variationele kwantum-eigensolver.
- Opleiding in kwantumcomputing en in statistiek voor bemonsterde gegevens. Dit artikel biedt die opleiding niet.

## Materials & Tools

Geen. Dit artikel beschrijft methoden en geeft geen software-, hardware- of bedieningsstappen. De onderdelen die de methoden gebruiken zijn:

- Een ruisachtige kwantumprocessor, van het type dat het NISQ-artikel een NISQ-apparaat noemt.
- Een klassieke processor, voor de nabewerking en voor de optimalisator.
- Een reeks circuits, uitgevoerd in plaats van één enkel circuit.

## Procedure

1. Kies een circuit waarvan de uitvoer een verwachtingswaarde is. In een variatieel algoritme berekent de kwantumprocessor de verwachtingswaarde van het systeem ten opzichte van een observabele, vaak de Hamiltoniaan, en een klassieke optimalisator verbetert de schatting.
2. Voer een reeks circuits uit, niet één. De methoden verminderen het effect van ruis door die reeks uit te voeren en de gemeten gegevens na te bewerken.
3. Kies een methode. Het NISQ-artikel noemt er drie: nulruisextrapolatie, symmetrieverificatie en probabilistische foutannulering.
4. Voor nulruisextrapolatie versterk je de circuitruis opzettelijk en extrapoleer je de resultaten terug naar de nulruisgrens. De methode veronderstelt dat fouten voorspelbaar schalen met het ruisniveau. Pas een polynoom- of exponentiële functie aan de ruisachtige gegevens aan om het ruisvrije resultaat af te leiden.
5. Voor symmetrieverificatie vergelijk je elk gemeten resultaat met een behoudswet van het systeem, zoals het aantal deeltjes of de spin in een scheikundig probleem. Verwerp een resultaat dat de symmetrie schendt, of corrigeer het door postselectie.
6. Voor probabilistische foutannulering schrijf je de ideale bewerkingen als lineaire combinaties van ruisachtige bewerkingen die op de hardware kunnen worden uitgevoerd. De bemonsteringskosten groeien doorgaans exponentieel met het foutpercentage.
7. Houd rekening met de kosten. Mitigatie vraagt meer metingen dan het niet-gemitigeerde circuit. Een zuiverheidsondersteunde variant van nulruisextrapolatie bereikt hogere foutniveaus, waar gewone extrapolatie faalt, tegen de prijs van extra metingen.

De bronnen die voor dit artikel zijn gelezen geven geen getal voor de extra kosten van een methode, dus hier wordt geen getal gegeven. De lezer moet dat getal uit een primaire bron halen.

## Safety Notes

- In dit artikel wordt geen fysiek gevaar beschreven. Het gevaar is een onjuist resultaat. Een gemitigeerde waarde kan preciezer lijken dan ze is, en elke methode geldt alleen binnen haar veronderstellingen.
- Probabilistische foutannulering is alleen geschikt voor circuits met relatief weinig ruis, omdat de bemonsteringskosten exponentieel groeien met het foutpercentage.
- De keuze van de methode moet worden afgestemd op het probleem en op de hardware. Controleer het resultaat aan een primaire bron voordat je erop vertrouwt.

## Verification

- **Status:** draft
- **Tested by:** —
- **Date:** —

## Sources

- Noisy intermediate-scale quantum computing (CC-BY-SA-4.0, en)
- Quantum error correction (CC-BY-SA-4.0, en)
- Quantenfehlerkorrektur (CC-BY-SA-4.0, de)
- Variational quantum eigensolver (CC-BY-SA-4.0, en)
