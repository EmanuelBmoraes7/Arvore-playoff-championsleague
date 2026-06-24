# Simulação de Mata-Mata da Champions League com Árvore Binária

Simulação de um torneio de futebol no formato eliminatório (mata-mata) usando uma **árvore binária** em Python puro. Cada partida é um nó da árvore: os dois times que se enfrentam são os filhos (esquerda e direita) e o vencedor fica armazenado no nó. A raiz da árvore, ao final, é o campeão.

## Como funciona

- Cada **time** é um dicionário com `nome` e `overall` (força de 0 a 100).
- Cada **partida** vira um `Node` da árvore, ligando os dois adversários.
- O **overall** influencia o placar: quanto maior a força, maior o teto de gols que o time pode marcar — mas o resultado é sorteado, então a zebra é possível.
- A árvore é montada **de baixo para cima**: as folhas (times) nascem primeiro; a raiz (a final) é o último nó criado.

## Estrutura da árvore

```
                 FINAL (raiz) = campeão
                /                      \
          Semifinal                 Semifinal
          /        \                /        \
       Quartas   Quartas        Quartas   Quartas
       /    \    /    \         /    \    /    \
     folhas = os 16 times iniciais
```

## Como executar

Requisito: Python 3 (não usa nenhuma biblioteca externa).

```bash
python mata_mata.py
```

A saída mostra cada partida, fase por fase (oitavas, quartas, semifinal, final), até anunciar o campeão.

## Recursos

- Adicionar um time novo com `adicionar_time(times, nome, overall)`
- Remover qualquer time pelo nome com `remover_time(times, nome)`
- Validação automática: o número de times precisa ser potência de 2 (2, 4, 8, 16...), senão a chave não fecha

## Conceitos de estrutura de dados aplicados

- Árvore binária (nós, folhas, raiz)
- Construção iterativa por níveis (fase a fase)
- Referências entre nós (`left`, `right`)

## Autor

Emanuel Borges Moraes — [@EmanuelBmoraes7](https://github.com/EmanuelBmoraes7)
