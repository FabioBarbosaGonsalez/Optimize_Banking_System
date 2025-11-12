# 🤖 Sistema Bancário Otimizado em Python

Projeto desenvolvido como parte do desafio da Digital Innovation One (DIO)

## Desafio Original

A proposta inicial do desafio era refatorar um script simples para que ele utilizasse funções. O código-base fornecido foi o seguinte:

```python
menu = """

[d] Depositar
[s] Sacar
[e] Extrato
[q] Sair

=> """

saldo = 0
limite = 500
extrato = ""
numero_saques = 0
LIMITE_SAQUES = 3

while True:

    opcao = input(menu)

    if opcao == "d":
        valor = float(input("Informe o valor do depósito: "))

        if valor > 0:
            saldo += valor
            extrato += f"Depósito: R$ {valor:.2f}\n"

        else:
            print("Operação falhou! O valor informado é inválido.")

    elif opcao == "s":
        valor = float(input("Informe o valor do saque: "))

        excedeu_saldo = valor > saldo

        excedeu_limite = valor > limite

        excedeu_saques = numero_saques >= LIMITE_SAQUES

        if excedeu_saldo:
            print("Operação falhou! Você não tem saldo suficiente.")

        elif excedeu_limite:
            print("Operação falhou! O valor do saque excede o limite.")

        elif excedeu_saques:
            print("Operação falhou! Número máximo de saques excedido.")

        elif valor > 0:
            saldo -= valor
            extrato += f"Saque: R$ {valor:.2f}\n"
            numero_saques += 1

        else:
            print("Operação falhou! O valor informado é inválido.")

    elif opcao == "e":
        print("\n================ EXTRATO ================")
        print("Não foram realizadas movimentações." if not extrato else extrato)
        print(f"\nSaldo: R$ {saldo:.2f}")
        print("==========================================")

    elif opcao == "q":
        break

    else:
        print("Operação inválida, por favor selecione novamente a operação desejada.")
```

## 🚀 Evolução do Projeto (Minha Solução)

Embora a refatoração para funções fosse o objetivo principal, identifiquei que o sistema ainda seria "simples" e não simularia um ambiente bancário real, pois:
* Não havia separação entre usuários
* Não existia o conceito de "conta" (apenas um saldo global)
* Qualquer pessoa executando o script teria acesso aos mesmos dados

Por isso, decidi expandir o escopo e criar uma lógica mais robusta, implementando um sistema que separa as responsabilidades e os dados de cada usuário

### Funcionalidades Adicionadas

Minha versão implementa:
* Dois Níveis de Acesso: Um menu de "Login" que separa usuários Admin e Cliente
* Visão do Admin:
    * Cadastrar novos clientes (com nome, CPF, endereço, etc.)
    * Criar contas correntes, vinculando-as a um cliente já cadastrado.
    * Listar todos os clientes e todas as contas existentes.
* Visão do Cliente:
    * Acessar sua conta (pelo número).
    * Depositar, sacar e ver o extrato específico da sua conta.
* Lógica de Dados Separada:
    * Cada conta possui seu próprio saldo, seu próprio extrato e seu próprio contador de saques.
    * As operações de um cliente (saque, depósito) não afetam as contas de outros clientes.

## 🛠️ Tecnologias Utilizadas

* Python: Utilizado para toda a lógica do sistema.
* Programação Estruturada: O código foi organizado em funções para modularidade, separação de responsabilidades e reutilização.

## 🏁 Como Executar

1.  Clone este repositório.
2.  Certifique-se de ter o Python 3 instalado.
3.  Execute o arquivo .py principal:
    ```bash
    python DIO_sistema_bancario_python.py
    ```
