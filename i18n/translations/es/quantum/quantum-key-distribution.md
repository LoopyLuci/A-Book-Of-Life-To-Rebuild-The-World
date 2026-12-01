# Fundamentos de la distribución cuántica de claves

> **Domain:** quantum | **Difficulty:** journeyman | **Safety:** green

*Solo material de referencia. Verifique esta información con fuentes primarias y profesionales cualificados antes de actuar. Esta entrada no es la única fuente de información.*

## Overview

La distribución cuántica de claves (QKD) permite a dos partes producir una clave secreta aleatoria compartida. También les permite detectar a un tercero que haya medido la clave, y descarta la clave cuando eso ocurre. La QKD produce solo la clave. No transporta datos de mensajes. El lector podrá recorrer los pasos del BB84, explicar la comprobación de errores que revela a un espía y enunciar las condiciones que debe cumplir la clave antes de usarse.

## Prerequisites

- Una idea básica del cifrado simétrico y del cifrado de una sola vez (one-time pad).
- Una idea básica de la polarización de fotones como sistema cuántico de dos estados.
- Un canal clásico autenticado entre las dos partes. La QKD suele depender de uno, y la entrada sobre su configuración no se trata aquí.

## Materials & Tools

Ninguno. Esta entrada describe el protocolo y no ofrece pasos de construcción, cableado ni operación. Las partes que usa un sistema QKD son estas:

- Fotones individuales, cada uno con un bit codificado como un estado de polarización ortogonal.
- Cable de fibra óptica como canal cuántico.
- Rotadores de Faraday, que fijan la base de medida girando la polarización 0 o 45 grados.
- Un divisor de haz polarizador y detectores de fotón único en el receptor.
- Un canal clásico público, que debe estar autenticado.
- Un algoritmo de cifrado simétrico, como el Advanced Encryption Standard, que usa la clave para cifrar los mensajes.

## Procedure

1. Envíe fotones individuales. El emisor codifica cada bit como un estado de polarización en una de dos bases y envía los fotones por el canal cuántico.
2. Mida en una base aleatoria. El receptor elige al azar una base para cada fotón. Un divisor de haz polarizador y detectores de fotón único leen la salida.
3. Compare las bases. Las dos partes anuncian las bases por el canal público. Conservan solo los bits en los que ambas usaron la misma base.
4. Compruebe si hay un espía. El emisor elige al azar la mitad de los bits coincidentes y los revela, de modo que se pueda estimar la tasa de error. Un espía que mida la clave debe introducir errores detectables.
5. Compare la tasa de error con el umbral. Si el nivel de espionaje está por debajo de un umbral, las partes pueden producir una clave que se garantiza segura. Si está por encima del umbral, no es posible ninguna clave segura.
6. Descarte la clave por encima del umbral. La clave se descarta y la generación y la transmisión de la clave vuelven a empezar. La comunicación se aborta cuando no es posible ninguna clave segura.
7. Concilie y amplifique. Por debajo del umbral, las partes aplican la reconciliación de información y la amplificación de privacidad para crear la clave secreta compartida.
8. Use la clave solo con un cifrado seguro. La QKD produce la clave. Después, un mensaje se cifra con un algoritmo simétrico, o con un cifrado de una sola vez cuya clave sea aleatoria, tenga al menos la longitud del mensaje y nunca se reutilice.

Las fuentes consultadas para esta entrada no dan un umbral de error, una longitud de clave ni una distancia. Por eso esta entrada no da cifras para ellos. El lector debe tomar esas cifras de una fuente primaria o de un profesional cualificado.

## Safety Notes

- Reutilización de la clave: una clave de cifrado de una sola vez nunca debe reutilizarse, ni en su totalidad ni en parte. La reutilización destruye la seguridad del esquema.
- Aleatoriedad: una clave de cifrado de una sola vez debe ser verdaderamente aleatoria. Una clave que no sea aleatoria no es segura para este uso.
- Autenticación: la QKD suele depender de un canal clásico autenticado. Ese canal necesita una clave simétrica o unas claves públicas ya establecidas.
- Umbral: si la tasa de error supera el umbral, descarte la clave. No use una clave que la comprobación haya rechazado.
- Esta entrada no ofrece pasos de hardware. No construya un sistema QKD a partir de ella.
- Competencia: un despliegue de QKD necesita formación en criptografía y en la física del canal, que esta entrada no proporciona.

## Verification

- **Status:** draft
- **Tested by:** —
- **Date:** —

## Sources

- Quantum key distribution (CC-BY-SA-4.0, en)
- BB84 (CC-BY-SA-4.0, en)
- One-time pad (CC-BY-SA-4.0, en)
- Quantenschlüsselaustausch (CC-BY-SA-4.0, de)
