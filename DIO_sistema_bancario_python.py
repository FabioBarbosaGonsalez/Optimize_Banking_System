menu_login = """

[c] login cliente
[a] login admin
[0] Encerrar programa
"""

menu_admin = """

[0] Cadastrar cliente
[1] Listar clientes
[2] Criar conta
[3] Listar contas
[4] Voltar ao login 
=> """

menu_cliente = """

[d] Depositar
[s] Sacar
[e] Extrato
[q] Voltar ao login
=> """

limite_valor = 500
LIMITE_SAQUES = 3
clientes = []
contas = []

def buscar_numero_conta(numero_conta, contas):
    for conta in contas:
        if conta["Número da conta"] == numero_conta:
            return conta
    return None

def depositar(valor, numero_conta, *, contas):
    conta = buscar_numero_conta(numero_conta, contas)
    if not conta:
        print("Conta não existente")
    elif valor <= 0: 
        print("Valor inválido")
    else:
        conta["Saldo"] += valor
        print("Depósito realizado com sucesso!")
        conta["Extrato"] += f" Depósito de R${valor:.2f} |"

def sacar(valor, limite_valor, LIMITE_SAQUES, numero_conta, *, contas):
    conta = buscar_numero_conta(numero_conta, contas)
    if not conta:
        print("Conta não existente")
    elif conta["Quantidade de saques"] >= LIMITE_SAQUES:
        print("Limite de saques atingido, tente novamente mais tarde")
    elif valor <= 0:
        print("Valor inválido") 
    elif valor > limite_valor:
        print("Valor excede o limite de saque - (Limite: 500 reais)")
    elif (conta["Saldo"] - valor) < 0:
        print("Saldo insuficiente")
    else:   
        conta["Saldo"] -= valor
        conta["Quantidade de saques"] += 1 
        print("Saque realizado com sucesso!")
        conta["Extrato"] += f" Saque de R${valor:.2f} |"

def ver_extrato(numero_conta, *, contas):
    conta = buscar_numero_conta(numero_conta, contas)
    if not conta:
        print("Conta não existente") 
        return
    if not conta["Extrato"]:
        print("\nNão foram realizadas movimentações")
    else:
        print("\n================ EXTRATO ================")
        print(conta["Extrato"])

        print(f"Saldo: R${conta["Saldo"]:.2f}")
        print("==========================================")

def cadastra_cliente(nome, data_nasc, cpf, logradouro, numero_residencia, bairro, cidade, sigla_estado, clientes):
    cpf_tratado = ""
    for c in cpf:
        if c.isdigit():
            cpf_tratado += c
    for info_cliente in clientes:
        if info_cliente["CPF"] == cpf_tratado:
            print("\nCliente já cadastrado")
            return None
    endereco = f"{logradouro}, {numero_residencia} - {bairro} - {cidade}/{sigla_estado}"
    cliente = {"Nome": nome, "Data de nascimento": data_nasc, "CPF": cpf_tratado, "Endereço": endereco}
    return cliente

def listar_clientes(clientes):
    if not clientes:
        print("\nNão há clientes cadastrados")
    else:
        for cliente in clientes:
            print(cliente)

NUMERO_AGENCIA = "0001"
numero_conta = 0
def criar_conta(NUMERO_AGENCIA, numero_conta, cpf, clientes, saldo = 0):
    cpf_tratado = ""
    for c in cpf:
        if c.isdigit():
            cpf_tratado += c
    cpfs_cadastrados = [info_cliente["CPF"] for info_cliente in clientes]
    if cpf_tratado not in cpfs_cadastrados:
        print("Cadastre-se para abrir uma conta")
        return None, numero_conta
    else:
        numero_conta += 1
        conta = {"Número da agência": NUMERO_AGENCIA, "Número da conta": numero_conta, "CPF vinculado": cpf_tratado, "Saldo": saldo, "Quantidade de saques": 0, "Extrato": ""}
        return conta, numero_conta
    
def listar_contas(contas):
    if not contas:
        print("\nNão há contas cadastradas")
    else:
        for conta in contas:
            print(conta)



while True:
    opcao_login = input(menu_login).lower()
    if opcao_login == "c":
        while True:
            opcao_cliente = input(menu_cliente).lower()

            if opcao_cliente == "d":
                numero_conta_desejado = int(input("Digite o número da conta que deseja depositar: "))
                valor_deposito = float(input("Digite o valor do depósito: "))
                depositar(valor_deposito, numero_conta_desejado, contas=contas)
        
            elif opcao_cliente == "s":
                numero_conta_desejado = int(input("Digite o número da conta que deseja sacar: "))
                valor_saque = float(input("Digite o valor de saque: "))
                sacar(valor_saque, limite_valor, LIMITE_SAQUES, numero_conta_desejado, contas=contas)

            elif opcao_cliente == "e":
                numero_conta_desejado = int(input("Digite o número da conta que deseja ver extrato: "))
                ver_extrato(numero_conta_desejado, contas=contas)

            elif opcao_cliente == "q":
                break

            else:
                print("Operação inválida, por favor selecione novamente a movimentação desejada")

    elif opcao_login == "a":
        while True:
            opcao_admin = input(menu_admin).lower()
            if opcao_admin == "0":
                nome = input("Digite seu nome: ")
                data_nasc = input("Digite sua data de nascimento: ")
                cpf = input("Digite seu cpf: ")
                logradouro = input("Digite seu logradouro: ")
                numero_residencia = input("Digite o número da sua residencia: ")
                bairro = input("Digite seu bairro: ")
                cidade = input("Digite sua cidade: ")
                sigla_estado = input("Digite a sigla do seu estado: ")

                cliente = cadastra_cliente(nome, data_nasc, cpf, logradouro, numero_residencia, bairro, cidade, sigla_estado, clientes)
                if cliente:
                        clientes.append(cliente)

            elif opcao_admin == "1":
                listar_clientes(clientes)

            elif opcao_admin == "2":
                cpf = input("Digite seu cpf: ")
                conta, numero_conta = criar_conta(NUMERO_AGENCIA, numero_conta, cpf, clientes)
                if conta:
                    contas.append(conta)
                
            elif opcao_admin == "3":
                listar_contas(contas)
            elif opcao_admin == "4": 
                break
            else:
                print("Operação inválida, por favor selecione novamente a opção desejada")
    
    elif opcao_login == "0":
        break
    else: 
        print("Operação inválida, por favor selecione novamente uma forma de login")
