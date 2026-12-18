# Sistema bancário em Python

Projeto desenvolvido para o desafio da DIO **Criando um Sistema Bancário com Python**. O programa simula uma conta no terminal e registra cada depósito e saque em uma lista para gerar o extrato.

## Como executar

Com o Python 3.6 ou superior instalado, abra o terminal na pasta do projeto e execute:

```bash
python sistema_bancario.py
```

O programa usa apenas recursos do Python. Para informar centavos, use ponto decimal, como em `150.50`.

## Operações

| Tecla | Operação | Regra |
| --- | --- | --- |
| `d` | Depositar | Aceita valores positivos. |
| `s` | Sacar | Aceita valores positivos de até R$ 500,00, respeitando o saldo e o limite de três saques por execução. |
| `e` | Consultar extrato | Lista as movimentações em ordem e mostra o saldo, mesmo sem movimentações. |
| `q` | Sair | Encerra o programa. |

Tentativas de saque recusadas não consomem o limite de saques.

## Exemplo de teste

Deposite `1000`, saque `300`, deposite `150.50` e saque `200`. Ao digitar `e`, o extrato deve mostrar quatro movimentações e saldo de **R$ 650,50**.

## Como funciona o extrato

A lista guarda depósitos como valores positivos e saques como negativos. O laço `for` usa o sinal para identificar cada operação. A função `abs()` permite exibir o valor do saque sem o sinal negativo.

## Limitações da versão atual

O saldo, o extrato e o contador de saques ficam na memória e são reiniciados ao abrir o programa novamente. Entradas não numéricas nos campos de valor podem interromper a execução.
