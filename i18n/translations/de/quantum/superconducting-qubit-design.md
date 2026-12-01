# Design supraleitender Qubits

> **Domain:** quantum | **Difficulty:** master | **Safety:** green

*Nur Referenzmaterial. Prüfen Sie diese Informationen anhand von Primärquellen und qualifizierten Fachleuten, bevor Sie danach handeln. Dieser Eintrag ist keine alleinige Informationsquelle.*

## Overview

Ein supraleitendes Qubit ist ein nichtlinearer LC-Schwingkreis, der um einen Josephson-Kontakt herum aufgebaut ist. Sein Design legt das Verhältnis von Josephson-Energie zu Ladungsenergie, die Shunt-Kapazität und die Kopplung an den Resonator fest. Diese Entscheidungen bestimmen, wie empfindlich das Qubit auf Ladungsrauschen reagiert und wie gut es sich ansteuern lässt. Lesende können danach den Zielkonflikt beim Transmon erklären und die Design-Prüfungen nennen, von denen dieser Zielkonflikt abhängt.

## Prerequisites

- Der Eintrag zur Quantenkontrollelektronik und der Eintrag zu Ausleseresonatoren oder die gleichwertige Vorstellung eines an ein Qubit gekoppelten Mikrowellenresonators.
- Praktische Kenntnisse über Quantensysteme mit zwei Zuständen und über LC-Schwingkreise.
- Ausbildung im Design supraleitender Bauelemente, die dieser Eintrag nicht bietet.

## Materials & Tools

Keine. Dieser Eintrag beschreibt Designprinzipien und gibt keine Schritte zur Fertigung, Verkabelung oder Prüfung. Die im Design verwendeten Teile sind:

- Ein Josephson-Kontakt: zwei Supraleiter, die durch eine schwache Verbindung gekoppelt sind, etwa eine dünne isolierende Barriere.
- Ein großer Shunt-Kondensator, der den Kontakt überbrückt.
- Ein Resonator: ein Koplanar-Wellenleiter auf dem Chip, ein supraleitender LC-Resonator oder ein hochreiner Hohlraum.
- Supraleitendes Metall: überwiegend Aluminium, Niob und seit Kurzem Tantal.
- Ein Substrat: oberflächenoxidiertes Silizium oder Saphir.

## Procedure

1. Wählen Sie den Josephson-Kontakt. Ein Josephson-Kontakt besteht aus zwei Supraleitern, die durch eine schwache Verbindung gekoppelt sind. Die Verbindung kann eine dünne isolierende Barriere, ein kurzes nicht supraleitendes Metall oder eine physische Verengung sein.
2. Machen Sie die Josephson-Energie groß gegenüber der Ladungsenergie. Transmons haben ein Verhältnis EJ/EC deutlich über 1. Das Verhältnis wird erhöht, indem der Kontakt mit einem großen zusätzlichen Kondensator überbrückt wird.
3. Akzeptieren Sie den Preis des großen Verhältnisses. Die Energieniveaus werden unempfindlich gegenüber der Offset-Ladung, daher verlängert sich die Dephasierungszeit. Die Anharmonizität, alpha = (E21 - E10) / E10, wird verringert. Der Abstand der Energieniveaus muss trotzdem ungleichmäßig genug bleiben, um die ersten beiden Niveaus gezielt anzusteuern.
4. Bauen Sie das Qubit als nichtlinearen LC-Schwingkreis. Ein Kondensator und ein Josephson-Kontakt ergeben ungleich verteilte Energieniveaus, sodass die ersten beiden Niveaus einzeln angesteuert werden können.
5. Koppeln Sie das Qubit an einen Resonator. Supraleitende Qubits brauchen in der Regel einen Resonator, der sie vor Umgebungsrauschen schützt und sie miteinander koppelt.
6. Wählen Sie die Metalle und das Substrat. Die Supraleiter sind überwiegend Aluminium, Niob und seit Kurzem Tantal. Die Substrate sind Silizium oder Saphir.
7. Fordern Sie identische Elemente. Das ideale Verhalten setzt voraus, dass die Parameterstreuung zwischen nominell identischen Schaltungselementen verschwindet. Reale Bauelemente erfüllen dieses Ideal nicht immer.

Die für diesen Eintrag ausgewerteten Quellen nennen weder die Kohärenzziele, die Parameterstreuungen noch die Fertigungsausbeuten, die ein Design erreichen muss. Dieser Eintrag enthält daher keine Zahlen dazu. Lesende sollten diese Werte aus einer Primärquelle oder von einer qualifizierten Fachperson entnehmen.

## Safety Notes

- Kryogener Betrieb: supraleitende Qubits müssen auf ultratiefe Temperaturen gekühlt werden. Kryostaten dürfen nur geschulte Fachkräfte nach den Verfahren des Herstellers betreiben.
- Fertigung und Prüfung: Dieser Eintrag enthält keine Schritte zu Fertigung, Verkabelung oder Prüfung. Bauen oder betreiben Sie keine Qubit-Hardware auf dieser Grundlage.
- Designrisiko: Ein Design mit einem kleinen Verhältnis von Josephson- zu Ladungsenergie ist anfällig für Ladungsrauschen. Ein Design mit zu geringer Anharmonizität lässt sich nicht gezielt ansteuern. Prüfen Sie das Design anhand einer Primärquelle.
- Kompetenz: Das Design supraleitender Bauelemente erfordert eine Ausbildung, die dieser Eintrag nicht bietet.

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
