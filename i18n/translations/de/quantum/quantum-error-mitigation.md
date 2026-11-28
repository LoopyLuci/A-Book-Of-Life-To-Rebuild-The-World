# Quantenfehlerminderung

> **Domain:** quantum | **Difficulty:** master | **Safety:** green

*Nur Referenzmaterial. Prüfen Sie diese Informationen anhand von Primärquellen und qualifizierten Fachleuten, bevor Sie danach handeln. Dieser Eintrag ist keine alleinige Informationsquelle.*

## Overview

Die Quantenfehlerminderung verringert die Wirkung von Rauschen auf die Ergebnisse einer verrauschten Quantenschaltung. Sie führt eine Gruppe von Schaltungen aus und wendet eine Nachbearbeitung auf die gemessenen Daten an. Sie korrigiert Fehler nicht während des Laufs, wie es die Quantenfehlerkorrektur tut, und kann daher nur das Ergebnis der verrauschten Schaltungen verwenden. Lesende können danach die wichtigsten Minderungsverfahren nennen, angeben, was jedes voraussetzt, und sagen, was jedes an zusätzlichen Messungen kostet.

## Prerequisites

- Der Eintrag zur Quantenfehlerkorrektur oder praktische Kenntnisse davon.
- Eine praktische Vorstellung vom Erwartungswert und von einem variationellen Algorithmus, etwa dem variationellen Quanten-Eigensolver.
- Ausbildung in Quanteninformatik und in Statistik für gesampelte Daten. Dieser Eintrag liefert diese Ausbildung nicht.

## Materials & Tools

Keine. Dieser Eintrag beschreibt Verfahren und gibt keine Software-, Hardware- oder Betriebsschritte. Die Bestandteile, die die Verfahren nutzen, sind:

- Ein verrauschter Quantenprozessor, wie ihn der NISQ-Artikel als NISQ-Gerät bezeichnet.
- Ein klassischer Prozessor, für die Nachbearbeitung und für den Optimierer.
- Eine Gruppe von Schaltungen, die anstelle einer einzelnen Schaltung ausgeführt wird.

## Procedure

1. Wählen Sie eine Schaltung, deren Ausgabe ein Erwartungswert ist. In einem variationellen Algorithmus berechnet der Quantenprozessor den Erwartungswert des Systems bezüglich einer Observablen, häufig des Hamiltonoperators, und ein klassischer Optimierer verbessert die Schätzung.
2. Führen Sie eine Gruppe von Schaltungen aus, nicht nur eine. Die Verfahren verringern die Wirkung des Rauschens, indem sie diese Gruppe ausführen und die gemessenen Daten nachbearbeiten.
3. Wählen Sie ein Verfahren. Der NISQ-Artikel nennt drei: Extrapolation auf Nullrauschen, Symmetrieverifikation und probabilistische Fehlerauslöschung.
4. Bei der Extrapolation auf Nullrauschen verstärken Sie das Schaltungsrauschen absichtlich und extrapolieren die Ergebnisse auf den Grenzwert ohne Rauschen. Das Verfahren setzt voraus, dass die Fehler vorhersagbar mit dem Rauschpegel skalieren. Passen Sie eine Polynom- oder Exponentialfunktion an die verrauschten Daten an, um das rauschfreie Ergebnis zu erschließen.
5. Bei der Symmetrieverifikation vergleichen Sie jedes gemessene Ergebnis mit einem Erhaltungssatz des Systems, etwa der Teilchenzahl oder dem Spin bei einem chemischen Problem. Verwerfen Sie ein Ergebnis, das die Symmetrie verletzt, oder korrigieren Sie es durch Postselektion.
6. Bei der probabilistischen Fehlerauslöschung schreiben Sie die idealen Operationen als Linearkombinationen verrauschter Operationen, die auf der Hardware ausgeführt werden können. Der Sampling-Mehraufwand wächst typischerweise exponentiell mit der Fehlerrate.
7. Planen Sie die Kosten ein. Die Minderung braucht mehr Messungen als die ungeminderte Schaltung. Eine reinheitsgestützte Variante der Extrapolation auf Nullrauschen erreicht höhere Fehlerpegel, bei denen die übliche Extrapolation versagt, allerdings auf Kosten zusätzlicher Messungen.

Die für diesen Eintrag ausgewerteten Quellen geben für keines der Verfahren eine Zahl für den Mehraufwand an, daher wird hier keine genannt. Die Zahl sollte aus einer Primärquelle entnommen werden.

## Safety Notes

- In diesem Eintrag wird keine physische Gefahr beschrieben. Die Gefahr ist ein falsches Ergebnis. Ein geminderter Wert kann präziser wirken, als er ist, und jedes Verfahren gilt nur innerhalb seiner Voraussetzungen.
- Die probabilistische Fehlerauslöschung eignet sich nur für Schaltungen mit relativ geringem Rauschen, weil ihr Sampling-Mehraufwand exponentiell mit der Fehlerrate wächst.
- Die Wahl des Verfahrens sollte auf das Problem und die Hardware zugeschnitten sein. Prüfen Sie das Ergebnis anhand einer Primärquelle, bevor Sie sich darauf verlassen.

## Verification

- **Status:** draft
- **Tested by:** —
- **Date:** —

## Sources

- Noisy intermediate-scale quantum computing (CC-BY-SA-4.0, en)
- Quantum error correction (CC-BY-SA-4.0, en)
- Quantenfehlerkorrektur (CC-BY-SA-4.0, de)
- Variational quantum eigensolver (CC-BY-SA-4.0, en)
