# Diseño de qubits superconductores

> **Domain:** quantum | **Difficulty:** master | **Safety:** green

*Solo material de referencia. Verifique esta información con fuentes primarias y profesionales cualificados antes de actuar. Esta entrada no es la única fuente de información.*

## Overview

Un qubit superconductor es un circuito LC no lineal construido en torno a una unión de Josephson. Su diseño fija la relación entre la energía de Josephson y la energía de carga, la capacitancia en derivación y el acoplamiento al resonador. Estas decisiones determinan cuán sensible es el qubit al ruido de carga y con cuánta eficacia puede manipularse. El lector podrá explicar el compromiso del transmón y nombrar las comprobaciones de diseño de las que depende ese compromiso.

## Prerequisites

- Las entradas sobre electrónica de control cuántico y sobre resonadores de lectura, o la idea equivalente de un resonador de microondas acoplado a un qubit.
- Conocimientos prácticos de sistemas cuánticos de dos niveles y de circuitos LC.
- Formación en diseño de dispositivos superconductores, que esta entrada no proporciona.

## Materials & Tools

Ninguno. Esta entrada describe principios de diseño y no ofrece pasos de fabricación, cableado ni prueba. Las piezas que usa el diseño son estas:

- Una unión de Josephson: dos superconductores unidos por un enlace débil, como una barrera aislante delgada.
- Un condensador de derivación grande, que pone en derivación la unión.
- Un resonador: una guía de onda coplanar en el chip, un resonador LC superconductor o una cavidad de alta pureza.
- Metal superconductor: sobre todo aluminio, niobio y, más recientemente, tantalio.
- Un sustrato: silicio con superficie oxidada o zafiro.

## Procedure

1. Elija la unión. Una unión de Josephson son dos superconductores acoplados por un enlace débil. El enlace puede ser una barrera aislante delgada, un metal corto no superconductor o una constricción física.
2. Haga que la energía de Josephson sea grande en comparación con la energía de carga. Los transmones tienen una relación EJ/EC muy superior a 1. Esa relación se eleva al poner la unión en derivación con un condensador adicional grande.
3. Acepte el coste de la relación grande. Los niveles de energía se vuelven insensibles a la carga de desplazamiento, así que se prolonga el tiempo de desfase. La anarmonicidad, alpha = (E21 - E10) / E10, se reduce. El espaciado de los niveles de energía debe seguir siendo lo bastante no uniforme como para dirigirse selectivamente a los dos primeros niveles.
4. Construya el qubit como un circuito LC no lineal. Un condensador y una unión de Josephson dan niveles de energía desigualmente espaciados, de modo que los dos primeros niveles pueden manipularse individualmente.
5. Acople el qubit a un resonador. Los qubits superconductores necesitan en general un resonador que los proteja del ruido ambiental y que los acople entre sí.
6. Elija los metales y el sustrato. Los superconductores son sobre todo aluminio, niobio y, recientemente, tantalio. Los sustratos son silicio o zafiro.
7. Exija elementos idénticos. El comportamiento ideal requiere que la dispersión de parámetros entre elementos de circuito nominalmente idénticos sea nula. Los dispositivos reales no siempre cumplen ese ideal.

Las fuentes consultadas para esta entrada no dan los objetivos de coherencia, las dispersiones de parámetros ni los rendimientos de fabricación que debe cumplir un diseño. Por eso esta entrada no ofrece cifras para ellos. El lector debe tomar esas cifras de una fuente primaria o de un profesional cualificado.

## Safety Notes

- Funcionamiento criogénico: los qubits superconductores deben enfriarse a temperaturas ultrabajas. Solo el personal capacitado opera los criostatos, siguiendo los procedimientos del fabricante.
- Fabricación y prueba: esta entrada no ofrece pasos de fabricación, cableado ni prueba. No construya ni alimente hardware de qubits a partir de ella.
- Riesgo de diseño: un diseño con una relación pequeña entre energía de Josephson y energía de carga es sensible al ruido de carga. Un diseño con muy poca anarmonicidad no puede dirigirse de forma selectiva. Compruebe el diseño con una fuente primaria.
- Competencia: el diseño de dispositivos superconductores requiere una formación que esta entrada no proporciona.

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
