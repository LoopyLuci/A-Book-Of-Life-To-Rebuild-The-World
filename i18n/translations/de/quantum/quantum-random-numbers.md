# Quantenbasierte Zufallszahlenerzeugung

> **Domain:** quantum | **Difficulty:** apprentice | **Safety:** green

*Nur Referenzmaterial. Prüfen Sie diese Informationen anhand von Primärquellen und qualifizierten Fachleuten, bevor Sie danach handeln. Dieser Eintrag ist keine alleinige Informationsquelle.*

## Overview

Software allein ist deterministisch; nicht vorhersagbare Zufallszahlen brauchen daher eine physikalische Entropiequelle. Ein Quantenprozess kann eine solche Quelle sein. Dieser Eintrag erklärt, wie ein echter Zufallszahlengenerator aus einer physikalischen Quelle aufgebaut wird, wie seine Ausgabe aufbereitet und geprüft wird und warum die Unvorhersagbarkeit der Quelle nachgewiesen statt vorausgesetzt werden muss. Lesende können danach jede Stufe und den zu ihr gehörenden Test benennen.

## Prerequisites

- Eine Grundvorstellung von Wahrscheinlichkeit und von einem Zufallsbit.
- Der Unterschied zwischen einem Pseudozufallsgenerator, der deterministisch arbeitet, und einem echten Zufallszahlengenerator, der einen physikalischen Prozess nutzt.

## Materials & Tools

Keine. Dieser Eintrag beschreibt Prinzipien und gibt keine Schritte zum Aufbau, zur Verkabelung oder zum Betrieb. Die Teile, die ein Generator verwendet, sind:

- Eine physikalische Entropiequelle. Der Artikel zu Hardware-Zufallszahlengeneratoren nennt vier Arten: elektrisches Rauschen, frei laufende Oszillatoren, Chaos und Quanteneffekte.
- Ein Digitalisierer, der die analoge Ausgabe in eine binäre Darstellung umwandelt.
- Ein Konditionierer, der ein Zufallsextraktor ist.
- Gesundheitstests, die auf dem Bitstrom laufen.
- Ein kryptografisch sicherer Pseudozufallsgenerator, der aus der Quelle initialisiert wird.
- Die Prüfdokumente des NIST: SP 800-90B für die Entropiequelle und SP 800-22 für statistische Tests.

## Procedure

1. Wählen Sie die physikalische Entropiequelle. Die Quelle muss ein physikalischer Prozess sein, der nicht vollständig kontrolliert, berechnet oder vorhergesagt werden kann. Ein Quanteneffekt ist eine Art von Quelle. Ein klassischer Rauschprozess ist eine andere.
2. Legen Sie eine untere Schranke für die Entropierate der Quelle fest. Der Artikel zu Zufallsextraktoren weist darauf hin, dass eine solche Schranke für eine schwach zufällige Quelle festgelegt werden kann und dass sich der Extraktor auf diese Schranke stützt.
3. Digitalisieren Sie die Ausgabe. Die Quelle ist meist analog, daher wandelt ein Digitalisierer sie in eine binäre Darstellung um.
4. Konditionieren Sie die Bits mit einem Zufallsextraktor. Der Extraktor nimmt die schwach zufällige Quelle und einen kurzen, gleichverteilten Zufallsstartwert (Seed) und liefert eine Ausgabe, die unabhängig von der Quelle und gleichverteilt erscheint. Die Quelle ist stets länger als die Ausgabe.
5. Führen Sie die Gesundheitstests auf dem Bitstrom aus, wie es der Artikel zu Hardware-Zufallszahlengeneratoren beschreibt.
6. Validieren Sie die Entropiequelle nach den NIST-Tests SP 800-90B, die die Entwurfsprinzipien und die Validierungstests für Entropiequellen festlegen.
7. Prüfen Sie die Ausgabe mit der NIST-Testsammlung SP 800-22 auf statistische Zufälligkeit. Diese Sammlung ist ein eigenständiger Schritt neben der Validierung.
8. Verwenden Sie die echten Zufallsbits, um einen kryptografisch sicheren Pseudozufallsgenerator zu initialisieren. Eine übliche Möglichkeit, die Geheimhaltungsanforderungen kryptografischer Anwendungen zu erfüllen, besteht darin, einen Pseudozufallsgenerator aus einem echten Zufallszahlengenerator zu initialisieren. Ein Hardwaregenerator liefert in der Regel nur eine begrenzte Anzahl Zufallsbits pro Sekunde.

Die für diesen Eintrag ausgewerteten Quellen nennen weder eine Bitrate noch eine Stichprobengröße, eine Schwelle für die Gesundheitstests oder eine Bestehensgrenze für die statistische Testsammlung. Dieser Eintrag gibt daher keine Zahlen dafür an. Lesende sollten diese Werte den NIST-Dokumenten selbst oder einer qualifizierten Fachperson entnehmen.

## Safety Notes

- Ausgabe mit niedriger Entropie ist die Hauptgefahr. Kryptografische Verfahren, die auf Zufallszahlen mit niedriger Entropie angewiesen sind, können vollständig gebrochen werden. Die Ausgabe eines nicht validierten Generators darf nicht für Schlüssel oder Nonces verwendet werden.
- Statistische Tests allein validieren keine Entropiequelle. Die Validierung ist ein eigener Schritt nach den NIST-Tests SP 800-90B. Prüfen Sie die Quelle anhand dieses Standards, bevor Sie sich auf sie verlassen.
- Dieser Eintrag enthält keine Hardwareschritte. Bauen Sie aus ihm keinen Generator.
- Kompetenz: Ein Generator für kryptografische Anwendungen braucht Schulung in Kryptografie und Statistik, die dieser Eintrag nicht bietet.

## Verification

- **Status:** draft
- **Tested by:** —
- **Date:** —

## Sources

- Hardware random number generator (CC-BY-SA-4.0, en)
- Randomness extractor (CC-BY-SA-4.0, en)
- Random Bit Generation (public-domain, en)
- Zufallszahlengenerator (CC-BY-SA-4.0, de)
