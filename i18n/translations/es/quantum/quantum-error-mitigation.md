# Mitigación de errores cuánticos

> **Domain:** quantum | **Difficulty:** master | **Safety:** green

*Solo material de referencia. Verifique esta información con fuentes primarias y profesionales cualificados antes de actuar. Esta entrada no es la única fuente de información.*

## Overview

La mitigación de errores reduce el efecto del ruido en los resultados de un circuito cuántico ruidoso. Ejecuta un conjunto de circuitos y aplica un posprocesado a los datos medidos. No corrige los errores durante la ejecución, como sí hace la corrección cuántica de errores, así que solo puede usar el resultado de los circuitos ruidosos. El lector podrá nombrar los principales métodos de mitigación, decir qué supone cada uno y decir cuánto cuesta cada uno en mediciones adicionales.

## Prerequisites

- La entrada sobre corrección cuántica de errores, o un conocimiento práctico de ella.
- Una idea práctica de valor esperado y de algoritmo variacional, como el eigensolver cuántico variacional.
- Formación en computación cuántica y en estadística para datos muestreados. Esta entrada no proporciona esa formación.

## Materials & Tools

Ninguno. Esta entrada describe métodos y no ofrece pasos de software, hardware ni operación. Las partes que usan los métodos son estas:

- Un procesador cuántico ruidoso, del tipo que el artículo sobre NISQ llama dispositivo NISQ.
- Un procesador clásico, para el posprocesado y para el optimizador.
- Un conjunto de circuitos, ejecutado en lugar de un único circuito.

## Procedure

1. Elija un circuito cuya salida sea un valor esperado. En un algoritmo variacional, el procesador cuántico calcula el valor esperado del sistema respecto de un observable, a menudo el hamiltoniano, y un optimizador clásico mejora la estimación.
2. Ejecute un conjunto de circuitos, no uno solo. Los métodos reducen el efecto del ruido ejecutando ese conjunto y posprocesando los datos medidos.
3. Elija un método. El artículo sobre NISQ menciona tres: extrapolación a ruido cero, verificación de simetría y cancelación probabilística de errores.
4. En la extrapolación a ruido cero, amplifique a propósito el ruido del circuito y extrapole los resultados hasta el límite de ruido cero. El método supone que los errores escalan de forma predecible con el nivel de ruido. Ajuste una función polinómica o exponencial a los datos ruidosos para inferir el resultado libre de ruido.
5. En la verificación de simetría, compare cada resultado medido con una ley de conservación del sistema, como el número de partículas o el espín en un problema de química. Descarte un resultado que viole la simetría, o corríjalo mediante postselección.
6. En la cancelación probabilística de errores, escriba las operaciones ideales como combinaciones lineales de operaciones ruidosas que puedan ejecutarse en el hardware. El sobrecoste de muestreo suele crecer de forma exponencial con la tasa de error.
7. Planifique el coste. La mitigación necesita más mediciones que el circuito sin mitigar. Una variante de la extrapolación a ruido cero asistida por pureza alcanza niveles de error más altos, donde la extrapolación convencional falla, a costa de mediciones adicionales.

Las fuentes consultadas para esta entrada no dan una cifra para el sobrecoste de ningún método, así que aquí no se da ninguna. El lector debe tomar esa cifra de una fuente primaria.

## Safety Notes

- En esta entrada no se describe ningún peligro físico. El peligro es un resultado erróneo. Un valor mitigado puede parecer más preciso de lo que es, y cada método solo se sostiene dentro de sus supuestos.
- La cancelación probabilística de errores solo es adecuada para circuitos de ruido relativamente bajo, porque su sobrecoste de muestreo crece de forma exponencial con la tasa de error.
- La elección del método debe adaptarse al problema y al hardware. Compruebe el resultado con una fuente primaria antes de confiar en él.

## Verification

- **Status:** draft
- **Tested by:** —
- **Date:** —

## Sources

- Noisy intermediate-scale quantum computing (CC-BY-SA-4.0, en)
- Quantum error correction (CC-BY-SA-4.0, en)
- Quantenfehlerkorrektur (CC-BY-SA-4.0, de)
- Variational quantum eigensolver (CC-BY-SA-4.0, en)
