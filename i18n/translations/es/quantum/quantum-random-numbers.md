# Generación cuántica de números aleatorios

> **Domain:** quantum | **Difficulty:** apprentice | **Safety:** green

*Solo material de referencia. Verifique esta información con fuentes primarias y profesionales cualificados antes de actuar. Esta entrada no es la única fuente de información.*

## Overview

El software por sí solo es determinista, así que los números aleatorios que no pueden predecirse necesitan una fuente física de entropía. Un proceso cuántico puede ser una fuente así. Esta entrada explica cómo se construye un generador verdadero de números aleatorios a partir de una fuente física, cómo se acondicionan y se prueban sus salidas, y por qué la impredecibilidad de la fuente debe demostrarse y no suponerse. El lector podrá nombrar cada etapa y la prueba que le corresponde.

## Prerequisites

- Una idea básica de probabilidad y de bit aleatorio.
- La diferencia entre un generador pseudoaleatorio, que es determinista, y un generador verdadero de números aleatorios, que usa un proceso físico.

## Materials & Tools

Ninguno. Esta entrada describe principios y no ofrece pasos de construcción, cableado ni operación. Las partes que usa un generador son estas:

- Una fuente física de entropía. El artículo sobre generadores de números aleatorios por hardware enumera cuatro tipos: ruido eléctrico, osciladores de funcionamiento libre, caos y efectos cuánticos.
- Un digitalizador, que convierte la salida analógica en una representación binaria.
- Un acondicionador, que es un extractor de aleatoriedad.
- Pruebas de salud, que se ejecutan sobre el flujo de bits.
- Un generador pseudoaleatorio criptográficamente seguro, inicializado a partir de la fuente.
- Los documentos de prueba del NIST: SP 800-90B para la fuente de entropía, y SP 800-22 para las pruebas estadísticas.

## Procedure

1. Elija la fuente física de entropía. La fuente debe ser un proceso físico que no pueda controlarse, calcularse ni predecirse por completo. Un efecto cuántico es un tipo de fuente. Un proceso de ruido clásico es otro.
2. Establezca una cota inferior para la tasa de entropía de la fuente. El artículo sobre extractores de aleatoriedad señala que puede establecerse una cota así para una fuente débilmente aleatoria, y que esa cota es en lo que se apoya el extractor.
3. Digitalice la salida. La fuente suele ser analógica, así que un digitalizador la convierte en una representación binaria.
4. Acondicione los bits con un extractor de aleatoriedad. El extractor toma la fuente débilmente aleatoria y una semilla corta y uniformemente aleatoria, y da una salida que parece independiente de la fuente y distribuida uniformemente. La fuente es siempre más larga que la salida.
5. Ejecute las pruebas de salud sobre el flujo de bits, como describe el artículo sobre generadores de números aleatorios por hardware.
6. Valide la fuente de entropía con las pruebas NIST SP 800-90B, que fijan los principios de diseño y las pruebas de validación para las fuentes de entropía.
7. Pruebe la salida para comprobar la aleatoriedad estadística con el conjunto NIST SP 800-22. Este conjunto es un paso aparte de la validación.
8. Use los bits verdaderamente aleatorios para inicializar un generador pseudoaleatorio criptográficamente seguro. Una forma habitual de cumplir los requisitos de secreto del uso criptográfico es inicializar un generador pseudoaleatorio a partir de un generador verdadero de números aleatorios. Un generador de hardware suele producir solo un número limitado de bits aleatorios por segundo.

Las fuentes consultadas para esta entrada no dan una tasa de bits, un tamaño de muestra, un umbral para las pruebas de salud ni una nota de aprobado para el conjunto estadístico. Por eso esta entrada no da cifras para ellos. El lector debe tomar esas cifras de los propios documentos del NIST o de un profesional cualificado.

## Safety Notes

- La salida de baja entropía es el principal peligro. Los algoritmos criptográficos que dependen de números aleatorios de baja entropía pueden romperse por completo. La salida de un generador no validado no debe usarse para claves ni nonces.
- Las pruebas estadísticas por sí solas no validan una fuente de entropía. La validación es un paso aparte, según las pruebas NIST SP 800-90B. Compruebe la fuente frente a esa norma antes de confiar en ella.
- Esta entrada no ofrece pasos de hardware. No construya un generador a partir de ella.
- Competencia: un generador para uso criptográfico necesita formación en criptografía y en estadística, que esta entrada no proporciona.

## Verification

- **Status:** draft
- **Tested by:** —
- **Date:** —

## Sources

- Hardware random number generator (CC-BY-SA-4.0, en)
- Randomness extractor (CC-BY-SA-4.0, en)
- Random Bit Generation (public-domain, en)
- Zufallszahlengenerator (CC-BY-SA-4.0, de)
