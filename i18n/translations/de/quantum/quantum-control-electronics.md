# Quantenkontrollelektronik

> **Domain:** quantum | **Difficulty:** journeyman | **Safety:** green

*Nur Referenzmaterial. Prüfen Sie diese Informationen anhand von Primärquellen und qualifizierten Fachleuten, bevor Sie danach handeln. Dieser Eintrag ist keine alleinige Informationsquelle.*

## Overview

Supraleitende Qubits werden mit geformten Mikrowellenimpulsen angesteuert, und die Steuerelektronik erzeugt diese Impulse. Dieser Eintrag zeigt den Signalweg von einer digitalen Anweisung bis zu einem Impuls bei der Qubit-Frequenz und ordnet jedem Hardwareteil seine Stufe zu. Das NIST berichtete 2023 von Einzelqubit-Gatterfidelitäten über 99.5 Prozent, begrenzt durch die Kohärenz des Qubits, mit Steuerimpulsen aus supraleitenden Digitalschaltungen.

## Prerequisites

- Eine Grundvorstellung von einer Sinuswelle, ihrer Amplitude und ihrer Phase.
- Die Vorstellung eines Qubits als quantenmechanisches Zweizustandssystem.

## Materials & Tools

Keine. Dieser Eintrag beschreibt Prinzipien und gibt keine Schritte zum Aufbau, zur Verkabelung oder zum Betrieb. Die im Verfahren genannten Geräte sind ein Arbiträr-Wellenformgenerator (AWG) und eine Mikrowellenquelle, die die Trägerfrequenz liefert.

## Procedure

1. Ausgangspunkt ist eine digitale Anweisung. Der Host-Prozessor sendet ein digitales Signal oder eine Bitfolge an die Steuer- und Messschicht.
2. Das digitale Signal wird in eine Steuerwellenform umgewandelt. Die Steuer- und Messschicht macht aus digitalen Signalen analoge oder wellenförmige Steuersignale.
3. Die Hüllkurve der Wellenform wird aufgebaut. Ein AWG beschreibt die Wellenform durch Stützpunkte: Spannungszielwerte zu festen Zeitpunkten. Er springt zwischen ihnen oder interpoliert.
4. Der Träger wird hinzugefügt. Die Maximalfrequenz eines AWG liegt meist bei einigen Gigahertz, während supraleitende Qubits bei Mikrowellenfrequenzen arbeiten. Zwei Sinuswellen mit 90 Grad Phasenversatz, jede mit den I- und Q-Daten amplitudenmoduliert und dann addiert, ergeben jede gewünschte Amplitude und Phase bei der Trägerfrequenz.
5. Der Impuls wird über einen Resonator zum Qubit geschickt. Die Impulse laufen durch einen Mikrowellenresonator, der kapazitiv an das Qubit gekoppelt ist. Der Resonator ist gegenüber dem Qubit verstimmt.
6. Der Antrieb wird für eine festgelegte Dauer angelegt. Die natürliche Entwicklung des Qubits unter dem Antrieb realisiert nach Ablauf dieser Zeit ein Einzelqubit-Gatter.
7. Mehrere Kanäle werden synchron gehalten. Ein Mehrkanal-AWG kann seine Kanäle mit genau kontrollierten Phasenversätzen betreiben.
8. Das Qubit wird durch quantenmechanische Messung ausgelesen. Dieser Eintrag beschreibt nicht, wie die Ausleseelektronik aufgebaut ist.
9. Die Ausgabe wird überprüft. Ein AWG kann ein Prüfobjekt speisen und das Ergebnis auswerten, um den korrekten Betrieb zu bestätigen oder einen Fehler zu finden. Dieselbe Prüfung gilt für die Steuerkette: Stimmt die gemessene Ausgabe nicht mit der beabsichtigten Wellenform überein, anhalten und den Fehler finden, bevor das Qubit betrieben wird.

## Safety Notes

- Kryogene Stufen: Supraleitende Qubits werden weit unter Raumtemperatur gekühlt. Das NIST-Programm beschreibt ein Qubit auf einer 10-mK-Stufe. Kryostaten dürfen nur geschulte Fachkräfte nach den Verfahren des Herstellers betreiben.
- Mikrowellen-Steuerhardware: Dieser Eintrag enthält keine Schritte zu Verkabelung, Stromversorgung oder Betrieb. Bauen oder betreiben Sie keine Steuerelektronik auf dieser Grundlage.
- Kompetenz: Arbeiten an kryogener oder Mikrowellen-Hardware erfordern Schulung und Aufsicht, die dieser Eintrag nicht bietet.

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
