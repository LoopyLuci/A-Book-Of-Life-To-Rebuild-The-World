# Grundlagen der Quantenschlüsselverteilung

> **Domain:** quantum | **Difficulty:** journeyman | **Safety:** green

*Nur Referenzmaterial. Prüfen Sie diese Informationen anhand von Primärquellen und qualifizierten Fachleuten, bevor Sie danach handeln. Dieser Eintrag ist keine alleinige Informationsquelle.*

## Overview

Die Quantenschlüsselverteilung (QKD) ermöglicht es zwei Parteien, einen gemeinsamen geheimen Zufallsschlüssel zu erzeugen. Sie erlaubt ihnen außerdem, einen Dritten zu erkennen, der den Schlüssel gemessen hat, und verwirft den Schlüssel, wenn dies geschieht. QKD erzeugt nur den Schlüssel. Sie überträgt keine Nachrichtendaten. Lesende können danach die Schritte von BB84 durchgehen, die Fehlerprüfung erklären, die einen Lauscher aufdeckt, und die Bedingungen nennen, die der Schlüssel erfüllen muss, bevor er verwendet wird.

## Prerequisites

- Eine Grundvorstellung von symmetrischer Verschlüsselung und vom One-Time-Pad.
- Eine Grundvorstellung von der Photonenpolarisation als quantenmechanischem Zweizustandssystem.
- Ein authentifizierter klassischer Kanal zwischen den beiden Parteien. QKD setzt in der Regel einen solchen voraus; der Eintrag zu seiner Einrichtung wird hier nicht behandelt.

## Materials & Tools

Keine. Dieser Eintrag beschreibt das Protokoll und gibt keine Schritte zum Aufbau, zur Verkabelung oder zum Betrieb. Die Teile, die ein QKD-System verwendet, sind:

- Einzelphotonen, die jeweils ein Bit als orthogonalen Polarisationszustand tragen.
- Glasfaserkabel als Quantenkanal.
- Faraday-Rotatoren, die die Messbasis festlegen, indem sie die Polarisation um 0 oder 45 Grad drehen.
- Ein polarisierender Strahlteiler und Einzelphotonendetektoren beim Empfänger.
- Ein öffentlicher klassischer Kanal, der authentifiziert sein muss.
- Ein symmetrischer Verschlüsselungsalgorithmus, etwa der Advanced Encryption Standard, der den Schlüssel zur Verschlüsselung von Nachrichten verwendet.

## Procedure

1. Einzelphotonen senden. Der Sender kodiert jedes Bit als Polarisationszustand in einer von zwei Basen und sendet die Photonen über den Quantenkanal.
2. In zufälliger Basis messen. Der Empfänger wählt für jedes Photon zufällig eine Basis. Ein polarisierender Strahlteiler und Einzelphotonendetektoren lesen das Ergebnis aus.
3. Die Basen vergleichen. Die beiden Parteien teilen ihre Basen über den öffentlichen Kanal mit. Sie behalten nur die Bits, bei denen beide dieselbe Basis verwendet haben.
4. Auf einen Lauscher prüfen. Der Sender wählt zufällig die Hälfte der übereinstimmenden Bits aus und gibt sie preis, sodass die Fehlerrate geschätzt werden kann. Wer den Schlüssel misst, muss nachweisbare Fehler verursachen.
5. Die Fehlerrate mit dem Schwellenwert vergleichen. Liegt das Ausmaß des Abhörens unter einem Schwellenwert, können die Parteien einen nachweislich sicheren Schlüssel erzeugen. Liegt es darüber, ist kein sicherer Schlüssel möglich.
6. Schlüssel oberhalb des Schwellenwerts verwerfen. Der Schlüssel wird verworfen, und Schlüsselerzeugung und Übertragung beginnen von vorn. Die Kommunikation wird abgebrochen, wenn kein sicherer Schlüssel möglich ist.
7. Abgleichen und verstärken. Unterhalb des Schwellenwerts wenden die Parteien Informationsabgleich und Datenschutzverstärkung an, um den gemeinsamen geheimen Schlüssel zu erzeugen.
8. Den Schlüssel nur mit einer sicheren Chiffre verwenden. QKD erzeugt den Schlüssel. Eine Nachricht wird danach mit einem symmetrischen Algorithmus verschlüsselt oder mit einem One-Time-Pad, dessen Schlüssel zufällig ist, mindestens so lang wie die Nachricht und niemals wiederverwendet wird.

Die für diesen Eintrag ausgewerteten Quellen nennen weder einen Fehlerschwellenwert noch eine Schlüssellänge oder eine Distanz. Dieser Eintrag gibt daher keine Zahlen dafür an. Lesende sollten diese Werte aus einer Primärquelle oder von einer qualifizierten Fachperson entnehmen.

## Safety Notes

- Schlüsselwiederverwendung: Ein One-Time-Pad-Schlüssel darf niemals wiederverwendet werden, weder ganz noch teilweise. Wiederverwendung zerstört die Sicherheit des Verfahrens.
- Zufälligkeit: Ein One-Time-Pad-Schlüssel muss wirklich zufällig sein. Ein nicht zufälliger Schlüssel ist für diesen Zweck nicht sicher.
- Authentifizierung: QKD setzt in der Regel einen authentifizierten klassischen Kanal voraus. Dieser Kanal braucht bereits vorhandene symmetrische Schlüssel oder öffentliche Schlüssel.
- Schwellenwert: Liegt die Fehlerrate über dem Schwellenwert, verwerfen Sie den Schlüssel. Verwenden Sie keinen Schlüssel, den die Prüfung abgelehnt hat.
- Dieser Eintrag enthält keine Hardwareschritte. Bauen Sie kein QKD-System auf dieser Grundlage.
- Kompetenz: Ein QKD-Einsatz erfordert Schulung in Kryptografie und in der Physik des Kanals, die dieser Eintrag nicht bietet.

## Verification

- **Status:** draft
- **Tested by:** —
- **Date:** —

## Sources

- Quantum key distribution (CC-BY-SA-4.0, en)
- BB84 (CC-BY-SA-4.0, en)
- One-time pad (CC-BY-SA-4.0, en)
- Quantenschlüsselaustausch (CC-BY-SA-4.0, de)
