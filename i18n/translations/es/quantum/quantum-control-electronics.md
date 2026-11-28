# Electrónica de control cuántico

> **Domain:** quantum | **Difficulty:** journeyman | **Safety:** green

*Solo material de referencia. Verifique esta información con fuentes primarias y profesionales cualificados antes de actuar. Esta entrada no es la única fuente de información.*

## Overview

Los qubits superconductores se controlan con pulsos de microondas de forma definida, y la electrónica de control es la que genera esos pulsos. Esta entrada permite seguir la ruta de la señal desde una instrucción digital hasta un pulso a la frecuencia del qubit, y nombrar la etapa a la que pertenece cada pieza de hardware. El NIST informó en 2023 de fidelidades de puerta de un solo qubit superiores al 99.5 por ciento, limitadas por la coherencia del qubit, con pulsos de control procedentes de circuitos digitales superconductores.

## Prerequisites

- Una idea básica de una onda sinusoidal, su amplitud y su fase.
- La idea de un qubit como sistema cuántico de dos niveles.

## Materials & Tools

Ninguno. Esta entrada describe principios y no ofrece pasos de construcción, cableado ni funcionamiento. Los instrumentos citados en el procedimiento son un generador de forma de onda arbitraria (AWG) y una fuente de microondas que proporciona la frecuencia portadora.

## Procedure

1. Parta de una instrucción digital. El procesador anfitrión envía una señal digital o una secuencia de bits a la capa de control y medición.
2. Convierta la señal digital en una forma de onda de control. La capa de control y medición transforma las señales digitales en señales de control analógicas u ondulatorias.
3. Construya la envolvente de la forma de onda. Un AWG define la forma de onda como puntos de referencia: valores de tensión objetivo en instantes fijos. Salta entre ellos o interpola entre ellos.
4. Añada la portadora. La frecuencia máxima de un AWG suele ser de unos pocos gigahercios, mientras que los qubits superconductores funcionan a frecuencias de microondas. Dos ondas sinusoidales desfasadas 90 grados, cada una modulada en amplitud por los datos I y Q y luego sumadas, dan cualquier amplitud y fase a la frecuencia portadora.
5. Envíe el pulso al qubit a través de un resonador. Los pulsos atraviesan un resonador de microondas acoplado de forma capacitiva al qubit. El resonador está desintonizado respecto del qubit.
6. Aplique el accionamiento durante un tiempo determinado. La evolución normal del qubit bajo el accionamiento realiza una puerta de un solo qubit una vez transcurrido ese tiempo.
7. Mantenga varios canales sincronizados. Un AWG multicanal puede ejecutar sus canales con desfases de fase controlados con precisión.
8. Lea el qubit mediante medición cuántica. Esta entrada no describe cómo se construye el hardware de lectura.
9. Compruebe la salida. Un AWG puede alimentar un dispositivo bajo prueba y analizar el resultado para confirmar que funciona correctamente o para encontrar una avería. Use la misma comprobación en la cadena de control: si la salida medida no coincide con la forma de onda prevista, deténgase y localice la avería antes de ejecutar el qubit.

## Safety Notes

- Etapas criogénicas: los qubits superconductores se enfrían muy por debajo de la temperatura ambiente. El programa del NIST describe un qubit montado en una etapa de 10 mK. Solo el personal capacitado opera los criostatos, siguiendo los procedimientos del fabricante.
- Hardware de control de microondas: esta entrada no ofrece pasos de cableado, alimentación ni funcionamiento. No construya ni alimente equipos de control a partir de ella.
- Competencia: el trabajo con hardware criogénico o de microondas requiere formación y supervisión que esta entrada no proporciona.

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
