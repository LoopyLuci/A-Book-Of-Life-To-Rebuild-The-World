# Elettronica di controllo quantistica

> **Domain:** quantum | **Difficulty:** journeyman | **Safety:** green

*Solo materiale di riferimento. Verifica queste informazioni con fonti primarie e professionisti qualificati prima di agire. Questa voce non è l'unica fonte di informazione.*

## Overview

I qubit superconduttivi sono pilotati da impulsi a microonde di forma definita, e l'elettronica di controllo produce questi impulsi. Questa voce permette al lettore di seguire il percorso del segnale da un'istruzione digitale fino a un impulso alla frequenza del qubit, e di indicare lo stadio a cui appartiene ciascun componente hardware. Nel 2023 il NIST ha riferito fedeltà di porta a singolo qubit superiori al 99.5 per cento, limitate dalla coerenza del qubit, con impulsi di controllo provenienti da circuiti digitali superconduttivi.

## Prerequisites

- Un'idea di base di onda sinusoidale, della sua ampiezza e della sua fase.
- L'idea di un qubit come sistema quantistico a due livelli.

## Materials & Tools

Nessuno. Questa voce descrive principi e non fornisce passaggi di costruzione, cablaggio o funzionamento. Gli strumenti citati nella procedura sono un generatore di forme d'onda arbitrarie (AWG) e una sorgente a microonde che fornisce la frequenza portante.

## Procedure

1. Partire da un'istruzione digitale. Il processore host invia un segnale digitale o una sequenza di bit allo strato di controllo e misura.
2. Convertire il segnale digitale in una forma d'onda di controllo. Lo strato di controllo e misura trasforma i segnali digitali in segnali di controllo analogici o ondulatori.
3. Costruire l'inviluppo della forma d'onda. Un AWG definisce la forma d'onda come punti di riferimento: valori di tensione obiettivo a istanti fissati. Passa da un punto all'altro oppure interpola tra di essi.
4. Aggiungere la portante. La frequenza massima di un AWG è di solito di alcuni gigahertz, mentre i qubit superconduttivi operano a frequenze di microonde. Due onde sinusoidali sfasate di 90 gradi, ciascuna modulata in ampiezza dai dati I e Q e poi sommate, danno qualsiasi ampiezza e fase alla frequenza portante.
5. Inviare l'impulso al qubit attraverso un risonatore. Gli impulsi attraversano un risonatore a microonde accoppiato capacitivamente al qubit. Il risonatore è disaccordato rispetto al qubit.
6. Applicare il pilotaggio per un intervallo di tempo stabilito. L'evoluzione naturale del qubit sotto il pilotaggio realizza una porta a singolo qubit una volta trascorso quel tempo.
7. Mantenere sincronizzati più canali. Un AWG multicanale può far funzionare i propri canali con sfasamenti controllati con precisione.
8. Leggere il qubit mediante misura quantistica. Questa voce non descrive come è costruito l'hardware di lettura.
9. Verificare l'uscita. Un AWG può alimentare un dispositivo sotto prova e analizzare il risultato per confermare il funzionamento corretto o individuare un guasto. Applicare lo stesso controllo alla catena di controllo: se l'uscita misurata non corrisponde alla forma d'onda prevista, fermarsi e individuare il guasto prima di far funzionare il qubit.

## Safety Notes

- Stadi criogenici: i qubit superconduttivi sono raffreddati ben al di sotto della temperatura ambiente. Il programma del NIST descrive un qubit montato su uno stadio a 10 mK. Solo il personale addestrato opera i criostati, secondo le procedure del costruttore.
- Hardware di controllo a microonde: questa voce non fornisce passaggi di cablaggio, alimentazione o funzionamento. Non costruire né alimentare apparecchiature di controllo a partire da essa.
- Competenza: il lavoro su hardware criogenico o a microonde richiede formazione e supervisione che questa voce non fornisce.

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
