# Projeto de qubits supercondutores

> **Domain:** quantum | **Difficulty:** master | **Safety:** green

*Apenas material de referência. Verifique estas informações em fontes primárias e com profissionais qualificados antes de agir. Esta entrada não é a única fonte de informação.*

## Overview

Um qubit supercondutor é um circuito LC não linear construído em torno de uma junção Josephson. O projeto define a razão entre a energia de Josephson e a energia de carga, a capacitância de derivação e o acoplamento ao ressonador. Essas escolhas determinam quão sensível o qubit é ao ruído de carga e com que facilidade ele pode ser endereçado. O leitor será capaz de explicar o compromisso do transmon e nomear as verificações de projeto das quais esse compromisso depende.

## Prerequisites

- As entradas sobre eletrônica de controle quântico e sobre ressonadores de leitura, ou a ideia equivalente de um ressonador de micro-ondas acoplado a um qubit.
- Conhecimento prático de sistemas quânticos de dois níveis e de circuitos LC.
- Formação em projeto de dispositivos supercondutores, que esta entrada não oferece.

## Materials & Tools

Nenhum. Esta entrada descreve princípios de projeto e não traz etapas de fabricação, fiação ou teste. As peças que o projeto usa são estas:

- Uma junção Josephson: dois supercondutores unidos por um elo fraco, como uma barreira isolante fina.
- Um capacitor de derivação grande, que faz o shunt da junção.
- Um ressonador: um guia de onda coplanar no chip, um ressonador LC supercondutor ou uma cavidade de alta pureza.
- Metal supercondutor: principalmente alumínio, nióbio e, mais recentemente, tântalo.
- Um substrato: silício com superfície oxidada ou safira.

## Procedure

1. Escolha a junção. Uma junção Josephson são dois supercondutores acoplados por um elo fraco. O elo pode ser uma barreira isolante fina, um metal curto não supercondutor ou um estreitamento físico.
2. Faça a energia de Josephson grande em relação à energia de carga. Transmons têm uma razão EJ/EC bem acima de 1. A razão é elevada colocando a junção em derivação com um capacitor adicional grande.
3. Aceite o custo da razão grande. Os níveis de energia tornam-se insensíveis à carga de deslocamento, e assim o tempo de defasagem se prolonga. A anarmonicidade, alpha = (E21 - E10) / E10, é reduzida. O espaçamento entre os níveis de energia ainda precisa ser suficientemente não uniforme para endereçar seletivamente os dois primeiros níveis.
4. Construa o qubit como um circuito LC não linear. Um capacitor e uma junção Josephson dão níveis de energia desigualmente espaçados, de modo que os dois primeiros níveis podem ser endereçados individualmente.
5. Acople o qubit a um ressonador. Qubits supercondutores geralmente precisam de um ressonador para protegê-los do ruído ambiente e para acoplá-los entre si.
6. Escolha os metais e o substrato. Os supercondutores são principalmente alumínio, nióbio e, mais recentemente, tântalo. Os substratos são silício ou safira.
7. Exija elementos idênticos. O comportamento ideal exige que a dispersão de parâmetros entre elementos de circuito nominalmente idênticos seja nula. Dispositivos reais nem sempre atendem a esse ideal.

As fontes lidas para esta entrada não dão as metas de coerência, as dispersões de parâmetros nem os rendimentos de fabricação que um projeto deve atingir. Por isso esta entrada não traz números para eles. O leitor deve obter esses valores em uma fonte primária ou com um profissional qualificado.

## Safety Notes

- Operação criogênica: qubits supercondutores precisam ser resfriados a temperaturas ultrabaixas. Somente pessoal treinado opera criostatos, seguindo os procedimentos do fabricante.
- Fabricação e teste: esta entrada não traz etapas de fabricação, fiação ou teste. Não construa nem alimente hardware de qubits a partir dela.
- Risco de projeto: um projeto com razão pequena entre energia de Josephson e energia de carga é sensível ao ruído de carga. Um projeto com anarmonicidade insuficiente não pode ser endereçado seletivamente. Verifique o projeto em uma fonte primária.
- Competência: projeto de dispositivos supercondutores exige treinamento que esta entrada não oferece.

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
