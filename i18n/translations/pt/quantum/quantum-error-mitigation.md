# Mitigação de erros quânticos

> **Domain:** quantum | **Difficulty:** master | **Safety:** green

*Apenas material de referência. Verifique estas informações em fontes primárias e com profissionais qualificados antes de agir. Esta entrada não é a única fonte de informação.*

## Overview

A mitigação de erros reduz o efeito do ruído nos resultados de um circuito quântico ruidoso. Ela executa um conjunto de circuitos e aplica pós-processamento aos dados medidos. Ela não corrige erros durante a execução, como faz a correção quântica de erros, por isso só pode usar o resultado dos circuitos ruidosos. O leitor poderá nomear os principais métodos de mitigação, dizer o que cada um pressupõe e dizer quanto cada um custa em medições adicionais.

## Prerequisites

- A entrada sobre correção quântica de erros, ou conhecimento prático dela.
- Uma noção prática de valor esperado e de algoritmo variacional, como o eigensolver quântico variacional.
- Formação em computação quântica e em estatística para dados amostrados. Esta entrada não oferece essa formação.

## Materials & Tools

Nenhum. Esta entrada descreve métodos e não traz etapas de software, hardware ou operação. As partes que os métodos usam são estas:

- Um processador quântico ruidoso, do tipo que o artigo sobre NISQ chama de dispositivo NISQ.
- Um processador clássico, para o pós-processamento e para o otimizador.
- Um conjunto de circuitos, executado no lugar de um único circuito.

## Procedure

1. Escolha um circuito cuja saída seja um valor esperado. Em um algoritmo variacional, o processador quântico calcula o valor esperado do sistema em relação a um observável, muitas vezes o hamiltoniano, e um otimizador clássico melhora a estimativa.
2. Execute um conjunto de circuitos, e não apenas um. Os métodos reduzem o efeito do ruído ao executar esse conjunto e pós-processar os dados medidos.
3. Escolha um método. O artigo sobre NISQ menciona três: extrapolação para ruído zero, verificação de simetria e cancelamento probabilístico de erros.
4. Na extrapolação para ruído zero, amplifique deliberadamente o ruído do circuito e extrapole os resultados até o limite de ruído zero. O método pressupõe que os erros escalam de forma previsível com o nível de ruído. Ajuste uma função polinomial ou exponencial aos dados ruidosos para inferir o resultado sem ruído.
5. Na verificação de simetria, compare cada resultado medido com uma lei de conservação do sistema, como o número de partículas ou o spin em um problema de química. Descarte um resultado que viole a simetria, ou corrija-o por pós-seleção.
6. No cancelamento probabilístico de erros, escreva as operações ideais como combinações lineares de operações ruidosas que possam ser executadas no hardware. O custo de amostragem geralmente cresce exponencialmente com a taxa de erro.
7. Planeje o custo. A mitigação exige mais medições do que o circuito não mitigado. Uma variante da extrapolação para ruído zero assistida por pureza alcança níveis de erro mais altos, onde a extrapolação convencional falha, ao custo de medições adicionais.

As fontes lidas para esta entrada não dão um número para o custo adicional de nenhum método, por isso nenhum é dado aqui. O leitor deve obter esse número em uma fonte primária.

## Safety Notes

- Nenhum perigo físico é descrito nesta entrada. O perigo é um resultado errado. Um valor mitigado pode parecer mais preciso do que é, e cada método vale apenas dentro das suas pressuposições.
- O cancelamento probabilístico de erros serve apenas para circuitos com ruído relativamente baixo, porque o seu custo de amostragem cresce exponencialmente com a taxa de erro.
- A escolha do método deve ser adequada ao problema e ao hardware. Confira o resultado com uma fonte primária antes de confiar nele.

## Verification

- **Status:** draft
- **Tested by:** —
- **Date:** —

## Sources

- Noisy intermediate-scale quantum computing (CC-BY-SA-4.0, en)
- Quantum error correction (CC-BY-SA-4.0, en)
- Quantenfehlerkorrektur (CC-BY-SA-4.0, de)
- Variational quantum eigensolver (CC-BY-SA-4.0, en)
