# Ressonadores de leitura

> **Domain:** quantum | **Difficulty:** journeyman | **Safety:** green

*Apenas material de referência. Verifique estas informações em fontes primárias e com profissionais qualificados antes de agir. Esta entrada não é a única fonte de informação.*

## Overview

Um ressonador de leitura é um ressonador de micro-ondas acoplado a um qubit supercondutor. O estado do qubit desloca a frequência de ressonância do ressonador, então medir essa frequência revela o estado. O leitor será capaz de explicar esse deslocamento dispersivo e nomear os tipos de ressonador que os chips supercondutores usam.

## Prerequisites

- A entrada sobre eletrônica de controle quântico, que trata do caminho do sinal de micro-ondas até o qubit.
- Uma noção básica de frequência de ressonância e de ressonador de micro-ondas.

## Materials & Tools

Nenhum. Esta entrada descreve princípios e não traz etapas de construção, fiação ou operação. As partes que ela menciona são estas:

- Um ressonador: um ressonador de guia de onda coplanar no chip, um ressonador LC supercondutor ou uma cavidade de alta pureza.
- Metal supercondutor para o ressonador: principalmente alumínio, nióbio e, mais recentemente, tântalo.
- Um substrato: silício com superfície oxidada ou safira.
- Filtros e amplificadores entre o chip e o equipamento externo.

## Procedure

1. Acople o qubit a um ressonador. Qubits supercondutores geralmente precisam de um ressonador para protegê-los do ruído ambiente e para acoplá-los entre si.
2. Escolha o tipo de ressonador. É comum um ressonador de guia de onda coplanar no chip. Um ressonador de meia onda interrompe o condutor central em dois pontos. Um ressonador de um quarto de onda é curto-circuitado ao terra em uma extremidade e acoplado de forma capacitiva a uma linha de alimentação na outra.
3. Iguale a impedância da linha aos 50 ohms do equipamento de micro-ondas, para que o sinal não seja parcialmente refletido na interface.
4. Deixe o qubit deslocar o ressonador. A frequência de ressonância do ressonador é deslocada de forma dispersiva pelo estado do qubit.
5. Coloque filtros e amplificadores na cadeia, dentro do refrigerador de diluição, para que o qubit possa ser lido a partir do lado de fora.
6. Leia o estado do qubit medindo o ressonador. A leitura é uma medição quântica do qubit.

As fontes lidas para esta entrada não dão o tamanho do deslocamento, a condição para distinguir os dois estados nem a forma como a leitura falha. Por isso esta entrada não traz nenhum procedimento de falha. O leitor deve obter esses números em uma fonte primária ou com um profissional qualificado.

## Safety Notes

- Estágios criogênicos: o programa de eletrônica quântica de fluxo do NIST descreve um qubit montado em um estágio de 10 mK. Somente pessoal treinado opera criostatos, seguindo os procedimentos do fabricante.
- Hardware de leitura de micro-ondas: esta entrada não traz etapas de fiação, alimentação ou operação. Não construa nem alimente eletrônica de leitura a partir dela.
- Competência: trabalhar com hardware criogênico ou de micro-ondas exige treinamento e supervisão que esta entrada não oferece.

## Verification

- **Status:** draft
- **Tested by:** —
- **Date:** —

## Sources

- Superconducting quantum computing (CC-BY-SA-4.0, en)
- Circuit quantum electrodynamics (CC-BY-SA-4.0, en)
- Quantencomputer (CC-BY-SA-4.0, de)
- Flux Quantum Electronics (public-domain, en)
