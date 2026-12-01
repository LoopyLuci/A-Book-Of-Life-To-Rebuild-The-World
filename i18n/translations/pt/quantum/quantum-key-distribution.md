# Noções básicas de distribuição quântica de chaves

> **Domain:** quantum | **Difficulty:** journeyman | **Safety:** green

*Apenas material de referência. Verifique estas informações em fontes primárias e com profissionais qualificados antes de agir. Esta entrada não é a única fonte de informação.*

## Overview

A distribuição quântica de chaves (QKD) permite que duas partes produzam uma chave secreta aleatória compartilhada. Ela também permite que detectem um terceiro que tenha medido a chave, e descarta a chave quando isso acontece. A QKD produz apenas a chave. Ela não transporta dados de mensagens. O leitor será capaz de percorrer os passos do BB84, explicar a verificação de erros que revela um espião e declarar as condições que a chave deve cumprir antes de ser usada.

## Prerequisites

- Uma noção básica de criptografia simétrica e de one-time pad.
- Uma noção básica de polarização de fótons como sistema quântico de dois estados.
- Um canal clássico autenticado entre as duas partes. A QKD normalmente depende de um, e a entrada sobre a sua configuração não é tratada aqui.

## Materials & Tools

Nenhum. Esta entrada descreve o protocolo e não traz etapas de construção, fiação ou operação. As partes que um sistema de QKD usa são estas:

- Fótons únicos, cada um carregando um bit como um estado de polarização ortogonal.
- Cabo de fibra óptica como canal quântico.
- Rotadores de Faraday, que definem a base de medição girando a polarização em 0 ou 45 graus.
- Um divisor de feixe polarizador e detectores de fóton único no receptor.
- Um canal clássico público, que deve ser autenticado.
- Um algoritmo de criptografia simétrica, como o Advanced Encryption Standard, que usa a chave para cifrar mensagens.

## Procedure

1. Envie fótons únicos. O emissor codifica cada bit como um estado de polarização em uma de duas bases e envia os fótons pelo canal quântico.
2. Meça em uma base aleatória. O receptor escolhe uma base ao acaso para cada fóton. Um divisor de feixe polarizador e detectores de fóton único leem a saída.
3. Compare as bases. As duas partes anunciam as bases pelo canal público. Elas mantêm apenas os bits em que ambas usaram a mesma base.
4. Verifique a presença de um espião. O emissor escolhe ao acaso metade dos bits coincidentes e os divulga, para que a taxa de erro possa ser estimada. Um espião que meça a chave deve introduzir erros detectáveis.
5. Compare a taxa de erro com o limiar. Se o nível de espionagem estiver abaixo de um limiar, as partes podem produzir uma chave garantidamente segura. Se estiver acima do limiar, nenhuma chave segura é possível.
6. Descarte a chave acima do limiar. A chave é descartada e a geração e a transmissão da chave recomeçam. A comunicação é abortada quando nenhuma chave segura é possível.
7. Reconcilie e amplifique. Abaixo do limiar, as partes aplicam reconciliação de informação e amplificação de privacidade para criar a chave secreta compartilhada.
8. Use a chave somente com uma cifra segura. A QKD produz a chave. Em seguida, uma mensagem é cifrada com um algoritmo simétrico, ou com um one-time pad cuja chave seja aleatória, pelo menos tão longa quanto a mensagem, e nunca reutilizada.

As fontes lidas para esta entrada não dão um limiar de erro, um comprimento de chave nem uma distância. Por isso esta entrada não dá números para eles. O leitor deve obter esses números em uma fonte primária ou com um profissional qualificado.

## Safety Notes

- Reutilização de chave: uma chave de one-time pad nunca deve ser reutilizada, no todo ou em parte. A reutilização destrói a segurança do esquema.
- Aleatoriedade: uma chave de one-time pad deve ser verdadeiramente aleatória. Uma chave que não seja aleatória não é segura para este uso.
- Autenticação: a QKD normalmente depende de um canal clássico autenticado. Esse canal precisa de uma chave simétrica ou de chaves públicas já estabelecidas.
- Limiar: se a taxa de erro estiver acima do limiar, descarte a chave. Não use uma chave que a verificação tenha rejeitado.
- Esta entrada não traz etapas de hardware. Não construa um sistema de QKD a partir dela.
- Competência: uma implantação de QKD exige formação em criptografia e na física do canal, que esta entrada não oferece.

## Verification

- **Status:** draft
- **Tested by:** —
- **Date:** —

## Sources

- Quantum key distribution (CC-BY-SA-4.0, en)
- BB84 (CC-BY-SA-4.0, en)
- One-time pad (CC-BY-SA-4.0, en)
- Quantenschlüsselaustausch (CC-BY-SA-4.0, de)
