# Ausleseresonatoren

> **Domain:** quantum | **Difficulty:** journeyman | **Safety:** green

*Nur Referenzmaterial. Prüfen Sie diese Informationen anhand von Primärquellen und qualifizierten Fachleuten, bevor Sie danach handeln. Dieser Eintrag ist keine alleinige Informationsquelle.*

## Overview

Ein Ausleseresonator ist ein Mikrowellenresonator, der an ein supraleitendes Qubit gekoppelt ist. Der Zustand des Qubits verschiebt die Resonanzfrequenz des Resonators; das Messen dieser Frequenz verrät daher den Zustand. Lesende können danach diese dispersive Verschiebung erklären und die Resonatortypen nennen, die supraleitende Chips verwenden.

## Prerequisites

- Der Eintrag zur Quantenkontrollelektronik, der den Mikrowellen-Signalweg zum Qubit beschreibt.
- Eine Grundvorstellung von Resonanzfrequenz und von einem Mikrowellenresonator.

## Materials & Tools

Keine. Dieser Eintrag beschreibt Prinzipien und gibt keine Schritte zum Aufbau, zur Verkabelung oder zum Betrieb. Die darin genannten Teile sind:

- Ein Resonator: ein Koplanar-Wellenleiterresonator auf dem Chip, ein supraleitender LC-Resonator oder ein hochreiner Hohlraum.
- Supraleitendes Metall für den Resonator: überwiegend Aluminium, Niob und seit Kurzem Tantal.
- Ein Substrat: oberflächenoxidiertes Silizium oder Saphir.
- Filter und Verstärker zwischen dem Chip und der externen Ausrüstung.

## Procedure

1. Koppeln Sie das Qubit an einen Resonator. Supraleitende Qubits brauchen in der Regel einen Resonator, der sie vor Umgebungsrauschen schützt und sie miteinander koppelt.
2. Wählen Sie den Resonatortyp. Ein Koplanar-Wellenleiterresonator auf dem Chip ist üblich. Ein Halbwellenlängenresonator unterbricht den Innenleiter an zwei Stellen. Ein Viertelwellenlängenresonator ist an einem Ende mit Masse kurzgeschlossen und am anderen Ende kapazitiv an eine Zuleitung gekoppelt.
3. Passen Sie die Leitungsimpedanz an die 50 Ohm der Mikrowellenausrüstung an, damit das Signal an der Schnittstelle nicht teilweise reflektiert wird.
4. Lassen Sie das Qubit den Resonator verschieben. Die Resonanzfrequenz des Resonators wird durch den Zustand des Qubits dispersiv verschoben.
5. Bringen Sie Filter und Verstärker in die Kette ein, innerhalb des Verdünnungskryostaten, damit das Qubit von außen ausgelesen werden kann.
6. Lesen Sie den Zustand des Qubits aus, indem Sie den Resonator messen. Das Auslesen ist eine quantenmechanische Messung des Qubits.

Die für diesen Eintrag ausgewerteten Quellen nennen weder die Größe der Verschiebung noch die Bedingung, unter der sich die beiden Zustände unterscheiden lassen, oder wie das Auslesen fehlschlägt. Dieser Eintrag enthält daher keine Anleitung für Fehlerfälle. Lesende sollten diese Werte aus einer Primärquelle oder von einer qualifizierten Fachperson entnehmen.

## Safety Notes

- Kryogene Stufen: Das Flux-Quantum-Electronics-Programm des NIST beschreibt einen Qubit, der auf einer 10-mK-Stufe montiert ist. Kryostaten dürfen nur geschulte Fachkräfte nach den Verfahren des Herstellers betreiben.
- Mikrowellen-Ausleseelektronik: Dieser Eintrag enthält keine Schritte zu Verkabelung, Stromversorgung oder Betrieb. Bauen oder betreiben Sie keine Ausleseelektronik auf dieser Grundlage.
- Kompetenz: Arbeiten an kryogener oder Mikrowellen-Hardware erfordern Schulung und Aufsicht, die dieser Eintrag nicht bietet.

## Verification

- **Status:** draft
- **Tested by:** —
- **Date:** —

## Sources

- Superconducting quantum computing (CC-BY-SA-4.0, en)
- Circuit quantum electrodynamics (CC-BY-SA-4.0, en)
- Quantencomputer (CC-BY-SA-4.0, de)
- Flux Quantum Electronics (public-domain, en)
