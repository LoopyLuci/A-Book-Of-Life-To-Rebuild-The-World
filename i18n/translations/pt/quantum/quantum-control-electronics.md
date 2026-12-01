# Eletrônica de controle quântico

> **Domain:** quantum | **Difficulty:** journeyman | **Safety:** green

*Apenas material de referência. Verifique estas informações em fontes primárias e com profissionais qualificados antes de agir. Esta entrada não é a única fonte de informação.*

## Overview

Qubits supercondutores são controlados por pulsos de micro-ondas de forma definida, e a eletrônica de controle gera esses pulsos. Esta entrada permite acompanhar o caminho do sinal desde uma instrução digital até um pulso na frequência do qubit e identificar a etapa a que pertence cada peça de hardware. O NIST relatou em 2023 fidelidades de portas de um único qubit acima de 99.5 por cento, limitadas pela coerência do qubit, com pulsos de controle vindos de circuitos digitais supercondutores.

## Prerequisites

- Uma noção básica de onda senoidal, sua amplitude e sua fase.
- A ideia de um qubit como sistema quântico de dois níveis.

## Materials & Tools

Nenhum. Esta entrada descreve princípios e não traz etapas de construção, fiação ou operação. Os instrumentos citados no procedimento são um gerador de forma de onda arbitrária (AWG) e uma fonte de micro-ondas que fornece a frequência portadora.

## Procedure

1. Parta de uma instrução digital. O processador hospedeiro envia um sinal digital ou uma sequência de bits para a camada de controle e medição.
2. Converta o sinal digital em uma forma de onda de controle. A camada de controle e medição transforma sinais digitais em sinais de controle analógicos ou ondulatórios.
3. Construa a envoltória da forma de onda. Um AWG define a forma de onda como pontos de referência: valores de tensão alvo em instantes fixos. Ele salta entre os pontos ou interpola entre eles.
4. Adicione a portadora. A frequência máxima de um AWG costuma ser de alguns gigahertz, enquanto qubits supercondutores operam em frequências de micro-ondas. Duas ondas senoidais defasadas em 90 graus, cada uma modulada em amplitude pelos dados I e Q e depois somadas, produzem qualquer amplitude e fase na frequência portadora.
5. Envie o pulso ao qubit por meio de um ressonador. Os pulsos passam por um ressonador de micro-ondas acoplado de forma capacitiva ao qubit. O ressonador está dessintonizado em relação ao qubit.
6. Aplique o acionamento por um tempo determinado. A evolução normal do qubit sob o acionamento realiza uma porta de um único qubit depois que esse tempo passa.
7. Mantenha vários canais sincronizados. Um AWG multicanal pode executar seus canais com defasagens de fase precisamente controladas.
8. Leia o qubit por medição quântica. Esta entrada não descreve como o hardware de leitura é construído.
9. Verifique a saída. Um AWG pode alimentar um dispositivo sob teste e analisar o resultado para confirmar o funcionamento correto ou encontrar uma falha. Use a mesma verificação na cadeia de controle: se a saída medida não corresponder à forma de onda pretendida, pare e encontre a falha antes de operar o qubit.

## Safety Notes

- Estágios criogênicos: qubits supercondutores são resfriados muito abaixo da temperatura ambiente. O programa do NIST descreve um qubit montado em um estágio de 10 mK. Somente pessoal treinado opera criostatos, seguindo os procedimentos do fabricante.
- Hardware de controle de micro-ondas: esta entrada não traz etapas de fiação, alimentação ou operação. Não construa nem alimente equipamentos de controle a partir dela.
- Competência: trabalhar com hardware criogênico ou de micro-ondas exige treinamento e supervisão que esta entrada não oferece.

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
