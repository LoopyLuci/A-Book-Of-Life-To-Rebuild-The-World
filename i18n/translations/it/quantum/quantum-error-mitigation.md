# Mitigazione degli errori quantistici

> **Domain:** quantum | **Difficulty:** master | **Safety:** green

*Solo materiale di riferimento. Verifica queste informazioni con fonti primarie e professionisti qualificati prima di agire. Questa voce non è l'unica fonte di informazione.*

## Overview

La mitigazione degli errori riduce l'effetto del rumore sui risultati di un circuito quantistico rumoroso. Esegue un insieme di circuiti e applica una post-elaborazione ai dati misurati. Non corregge gli errori durante l'esecuzione, come fa la correzione quantistica degli errori, quindi può utilizzare solo il risultato dei circuiti rumorosi. Il lettore saprà indicare i principali metodi di mitigazione, dire che cosa presuppone ciascuno e dire che cosa costa ciascuno in misure aggiuntive.

## Prerequisites

- La voce sulla correzione quantistica degli errori, o una conoscenza pratica di essa.
- Un'idea pratica del valore di aspettazione e di un algoritmo variazionale, come il risolutore quantistico variazionale degli autovalori.
- Una formazione in informatica quantistica e in statistica per i dati campionati. Questa voce non fornisce tale formazione.

## Materials & Tools

Nessuno. Questa voce descrive metodi e non fornisce passaggi software, hardware o operativi. Le parti che i metodi utilizzano sono queste:

- Un processore quantistico rumoroso, del tipo che l'articolo sul NISQ chiama dispositivo NISQ.
- Un processore classico, per la post-elaborazione e per l'ottimizzatore.
- Un insieme di circuiti, eseguito al posto di un singolo circuito.

## Procedure

1. Scegliere un circuito il cui output sia un valore di aspettazione. In un algoritmo variazionale, il processore quantistico calcola il valore di aspettazione del sistema rispetto a un osservabile, spesso l'Hamiltoniano, e un ottimizzatore classico migliora la stima.
2. Eseguire un insieme di circuiti, non uno solo. I metodi riducono l'effetto del rumore eseguendo quell'insieme e post-elaborando i dati misurati.
3. Scegliere un metodo. L'articolo sul NISQ ne cita tre: estrapolazione a rumore zero, verifica della simmetria e cancellazione probabilistica degli errori.
4. Per l'estrapolazione a rumore zero, amplificare di proposito il rumore del circuito ed estrapolare i risultati fino al limite di rumore zero. Il metodo presuppone che gli errori crescano in modo prevedibile con il livello di rumore. Adattare una funzione polinomiale o esponenziale ai dati rumorosi per inferire il risultato privo di rumore.
5. Per la verifica della simmetria, confrontare ogni risultato misurato con una legge di conservazione del sistema, come il numero di particelle o lo spin in un problema di chimica. Scartare un risultato che viola la simmetria, oppure correggerlo mediante post-selezione.
6. Per la cancellazione probabilistica degli errori, scrivere le operazioni ideali come combinazioni lineari di operazioni rumorose eseguibili sull'hardware. L'overhead di campionamento cresce in genere in modo esponenziale con il tasso di errore.
7. Pianificare il costo. La mitigazione richiede più misure del circuito non mitigato. Una variante dell'estrapolazione a rumore zero assistita dalla purezza raggiunge livelli di errore più elevati, dove l'estrapolazione convenzionale fallisce, al costo di misure aggiuntive.

Le fonti consultate per questa voce non danno un valore per l'overhead di nessun metodo, quindi qui non ne viene indicato alcuno. Il lettore dovrebbe ricavare tale valore da una fonte primaria.

## Safety Notes

- In questa voce non è descritto alcun pericolo fisico. Il pericolo è un risultato errato. Un valore mitigato può sembrare più preciso di quanto non sia, e ogni metodo vale solo entro le sue ipotesi.
- La cancellazione probabilistica degli errori è adatta solo a circuiti relativamente poco rumorosi, perché il suo overhead di campionamento cresce in modo esponenziale con il tasso di errore.
- La scelta del metodo deve essere adattata al problema e all'hardware. Verifica il risultato con una fonte primaria prima di farvi affidamento.

## Verification

- **Status:** draft
- **Tested by:** —
- **Date:** —

## Sources

- Noisy intermediate-scale quantum computing (CC-BY-SA-4.0, en)
- Quantum error correction (CC-BY-SA-4.0, en)
- Quantenfehlerkorrektur (CC-BY-SA-4.0, de)
- Variational quantum eigensolver (CC-BY-SA-4.0, en)
