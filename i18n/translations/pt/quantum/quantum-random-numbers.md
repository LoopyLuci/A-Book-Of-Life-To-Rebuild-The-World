# Geração quântica de números aleatórios

> **Domain:** quantum | **Difficulty:** apprentice | **Safety:** green

*Apenas material de referência. Verifique estas informações em fontes primárias e com profissionais qualificados antes de agir. Esta entrada não é a única fonte de informação.*

## Overview

Sozinho, o software é determinístico; por isso, números aleatórios que não podem ser previstos precisam de uma fonte física de entropia. Um processo quântico pode ser essa fonte. Esta entrada explica como um gerador verdadeiro de números aleatórios é construído a partir de uma fonte física, como a sua saída é condicionada e testada, e por que a imprevisibilidade da fonte deve ser demonstrada, e não presumida. O leitor será capaz de nomear cada etapa e o teste que lhe corresponde.

## Prerequisites

- Uma noção básica de probabilidade e de bit aleatório.
- A diferença entre um gerador pseudoaleatório, que é determinístico, e um gerador verdadeiro de números aleatórios, que usa um processo físico.

## Materials & Tools

Nenhum. Esta entrada descreve princípios e não traz etapas de construção, fiação ou operação. As partes que um gerador usa são estas:

- Uma fonte física de entropia. O artigo sobre geradores de números aleatórios de hardware lista quatro tipos: ruído elétrico, osciladores de funcionamento livre, caos e efeitos quânticos.
- Um digitalizador, que converte a saída analógica em uma representação binária.
- Um condicionador, que é um extrator de aleatoriedade.
- Testes de saúde, executados sobre o fluxo de bits.
- Um gerador pseudoaleatório criptograficamente seguro, semeado a partir da fonte.
- Os documentos de teste do NIST: SP 800-90B para a fonte de entropia e SP 800-22 para os testes estatísticos.

## Procedure

1. Escolha a fonte física de entropia. A fonte deve ser um processo físico que não possa ser totalmente controlado, calculado ou previsto. Um efeito quântico é um tipo de fonte. Um processo de ruído clássico é outro.
2. Estabeleça um limite inferior para a taxa de entropia da fonte. O artigo sobre extratores de aleatoriedade observa que esse limite pode ser estabelecido para uma fonte fracamente aleatória, e que é nele que o extrator se apoia.
3. Digitalize a saída. A fonte geralmente é analógica, por isso um digitalizador a converte em uma representação binária.
4. Condicione os bits com um extrator de aleatoriedade. O extrator recebe a fonte fracamente aleatória e uma semente curta e uniformemente aleatória, e entrega uma saída que parece independente da fonte e uniformemente distribuída. A fonte é sempre mais longa que a saída.
5. Execute os testes de saúde sobre o fluxo de bits, como descreve o artigo sobre geradores de números aleatórios de hardware.
6. Valide a fonte de entropia pelos testes NIST SP 800-90B, que estabelecem os princípios de projeto e os testes de validação para fontes de entropia.
7. Teste a saída quanto à aleatoriedade estatística com o conjunto NIST SP 800-22. Esse conjunto é uma etapa separada da validação.
8. Use os bits verdadeiramente aleatórios para semear um gerador pseudoaleatório criptograficamente seguro. Uma forma comum de atender aos requisitos de sigilo do uso criptográfico é semear um gerador pseudoaleatório a partir de um gerador verdadeiro de números aleatórios. Um gerador de hardware geralmente produz apenas um número limitado de bits aleatórios por segundo.

As fontes lidas para esta entrada não dão uma taxa de bits, um tamanho de amostra, um limiar para os testes de saúde nem uma nota de aprovação para o conjunto estatístico. Por isso esta entrada não dá números para eles. O leitor deve obter esses números nos próprios documentos do NIST ou com um profissional qualificado.

## Safety Notes

- Saída de baixa entropia é o principal perigo. Algoritmos criptográficos que dependem de números aleatórios de baixa entropia podem ser totalmente quebrados. A saída de um gerador não validado não deve ser usada para chaves ou nonces.
- Testes estatísticos, por si sós, não validam uma fonte de entropia. A validação é uma etapa separada, segundo os testes NIST SP 800-90B. Verifique a fonte contra esse padrão antes de confiar nela.
- Esta entrada não traz etapas de hardware. Não construa um gerador a partir dela.
- Competência: um gerador para uso criptográfico exige formação em criptografia e em estatística, que esta entrada não oferece.

## Verification

- **Status:** draft
- **Tested by:** —
- **Date:** —

## Sources

- Hardware random number generator (CC-BY-SA-4.0, en)
- Randomness extractor (CC-BY-SA-4.0, en)
- Random Bit Generation (public-domain, en)
- Zufallszahlengenerator (CC-BY-SA-4.0, de)
