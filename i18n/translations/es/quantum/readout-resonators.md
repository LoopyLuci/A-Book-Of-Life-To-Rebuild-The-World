# Resonadores de lectura

> **Domain:** quantum | **Difficulty:** journeyman | **Safety:** green

*Solo material de referencia. Verifique esta información con fuentes primarias y profesionales cualificados antes de actuar. Esta entrada no es la única fuente de información.*

## Overview

Un resonador de lectura es un resonador de microondas acoplado a un qubit superconductor. El estado del qubit desplaza la frecuencia de resonancia del resonador, así que medir esa frecuencia revela el estado. El lector podrá explicar este desplazamiento dispersivo y nombrar los tipos de resonador que usan los chips superconductores.

## Prerequisites

- La entrada sobre electrónica de control cuántico, que cubre la ruta de la señal de microondas hasta el qubit.
- Una idea básica de la frecuencia de resonancia y de un resonador de microondas.

## Materials & Tools

Ninguno. Esta entrada describe principios y no ofrece pasos de construcción, cableado ni operación. Las partes que nombra son estas:

- Un resonador: un resonador de guía de onda coplanar integrado en el chip, un resonador LC superconductor o una cavidad de alta pureza.
- Metal superconductor para el resonador: sobre todo aluminio, niobio y, más recientemente, tantalio.
- Un sustrato: silicio con superficie oxidada o zafiro.
- Filtros y amplificadores entre el chip y el equipo externo.

## Procedure

1. Acople el qubit a un resonador. Los qubits superconductores suelen necesitar un resonador que los proteja del ruido ambiental y que los acople entre sí.
2. Elija el tipo de resonador. Es habitual un resonador de guía de onda coplanar en el chip. Un resonador de media longitud de onda interrumpe el conductor central en dos puntos. Un resonador de cuarto de longitud de onda está cortocircuitado a tierra en un extremo y acoplado capacitivamente a una línea de alimentación en el otro.
3. Adapte la impedancia de la línea a los 50 ohmios del equipo de microondas, de modo que la señal no se refleje en parte en la interfaz.
4. Deje que el qubit desplace el resonador. La frecuencia de resonancia del resonador se desplaza de forma dispersiva según el estado del qubit.
5. Coloque filtros y amplificadores en la cadena, dentro del refrigerador de dilución, de modo que el qubit pueda leerse desde fuera.
6. Lea el estado del qubit midiendo el resonador. La lectura es una medición cuántica del qubit.

Las fuentes consultadas para esta entrada no dan el tamaño del desplazamiento, la condición para distinguir los dos estados ni la forma en que falla la lectura. Por eso esta entrada no ofrece ningún procedimiento de fallo. El lector debe tomar esas cifras de una fuente primaria o de un profesional cualificado.

## Safety Notes

- Etapas criogénicas: el programa de electrónica cuántica de flujo del NIST describe un qubit montado en una etapa de 10 mK. Solo el personal capacitado opera los criostatos, siguiendo los procedimientos del fabricante.
- Hardware de lectura de microondas: esta entrada no ofrece pasos de cableado, alimentación ni funcionamiento. No construya ni alimente electrónica de lectura a partir de ella.
- Competencia: el trabajo con hardware criogénico o de microondas requiere formación y supervisión que esta entrada no proporciona.

## Verification

- **Status:** draft
- **Tested by:** —
- **Date:** —

## Sources

- Superconducting quantum computing (CC-BY-SA-4.0, en)
- Circuit quantum electrodynamics (CC-BY-SA-4.0, en)
- Quantencomputer (CC-BY-SA-4.0, de)
- Flux Quantum Electronics (public-domain, en)
