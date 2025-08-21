# ==============================
# SISTEMA BANCÁRIO SIMPLIFICADO
# ==============================

menu = """ 

[d] Depositar
[s] Sacar
[e] Extrato
[nc] Nova conta
[lc] Listar contas
[nu] Novo usuário
[q] Sair

=> """

# Constantes globais
LIMITE_SAQUES = 3
LIMITE_VALOR_SAQUE = 500
AGENCIA = "0001"

# Estruturas de dados principais
usuarios = []  # Lista de dicionários com informações dos usuários
contas = []    # Lista de dicionários com informações das contas


# ==============================
# FUNÇÕES DE USUÁRIOS
# ==============================

def criar_usuario(usuarios):
    """Cria um novo usuário se o CPF ainda não existir."""
    cpf = input("Informe o CPF (somente números): ")
    usuario = next((u for u in usuarios if u["cpf"] == cpf), None)

    if usuario:
        print("Já existe usuário com esse CPF!")
        return

    nome = input("Informe o nome completo: ")
    data_nascimento = input("Informe a data de nascimento (dd-mm-aaaa): ")
    endereco = input("Informe o endereço (logradouro, nro - bairro - cidade/UF): ")

    usuarios.append({
        "nome": nome,
        "data_nascimento": data_nascimento,
        "cpf": cpf,
        "endereco": endereco
    })
    print("✅ Usuário criado com sucesso!")


# ==============================
# FUNÇÕES DE CONTAS
# ==============================

def criar_conta(agencia, numero_conta, usuarios, contas):
    """Cria uma nova conta vinculada a um usuário existente."""
    cpf = input("Informe o CPF do usuário: ")
    usuario = next((u for u in usuarios if u["cpf"] == cpf), None)

    if usuario:
        conta = {
            "agencia": agencia,
            "numero_conta": numero_conta,
            "usuario": usuario,
            "saldo": 0,
            "extrato": "",
            "numero_saques": 0
        }
        contas.append(conta)
        print("✅ Conta criada com sucesso!")
    else:
        print("❌ Usuário não encontrado. Criação de conta encerrada!")


def listar_contas(contas):
    """Lista todas as contas cadastradas."""
    for conta in contas:
        linha = f"""\
Agência: {conta['agencia']}
C/C: {conta['numero_conta']}
Titular: {conta['usuario']['nome']}
"""
        print(linha)


# ==============================
# FUNÇÕES DE OPERAÇÕES
# ==============================

def depositar(conta):
    """Realiza depósito na conta informada."""
    valor = float(input("Informe o valor do depósito: "))

    if valor > 0:
        conta["saldo"] += valor
        conta["extrato"] += f"Depósito: R$ {valor:.2f}\n"
        print("✅ Depósito realizado com sucesso!")
    else:
        print("❌ Operação falhou! Valor inválido.")


def sacar(conta):
    """Realiza saque respeitando regras de limite."""
    valor = float(input("Informe o valor do saque: "))

    excedeu_saldo = valor > conta["saldo"]
    excedeu_limite = valor > LIMITE_VALOR_SAQUE
    excedeu_saques = conta["numero_saques"] >= LIMITE_SAQUES

    if excedeu_saldo:
        print("❌ Operação falhou! Saldo insuficiente.")
    elif excedeu_limite:
        print("❌ Operação falhou! O valor do saque excede o limite.")
    elif excedeu_saques:
        print("❌ Operação falhou! Número máximo de saques excedido.")
    elif valor > 0:
        conta["saldo"] -= valor
        conta["extrato"] += f"Saque: R$ {valor:.2f}\n"
        conta["numero_saques"] += 1
        print("✅ Saque realizado com sucesso!")
    else:
        print("❌ Operação falhou! Valor inválido.")


def exibir_extrato(conta):
    """Mostra o extrato e saldo da conta informada."""
    print("\n================ EXTRATO ================")
    print("Não foram realizadas movimentações." if not conta["extrato"] else conta["extrato"])
    print(f"\nSaldo: R$ {conta['saldo']:.2f}")
    print("==========================================\n")


# ==============================
# PROGRAMA PRINCIPAL
# ==============================

while True:
    opcao = input(menu)

    if opcao in ["d", "s", "e"]:
        # Para realizar operações, o usuário deve escolher uma conta
        numero_conta = int(input("Informe o número da conta: "))
        conta = next((c for c in contas if c["numero_conta"] == numero_conta), None)

        if not conta:
            print("❌ Conta não encontrada!")
            continue

        if opcao == "d":
            depositar(conta)
        elif opcao == "s":
            sacar(conta)
        elif opcao == "e":
            exibir_extrato(conta)

    elif opcao == "nu":
        criar_usuario(usuarios)

    elif opcao == "nc":
        numero_conta = len(contas) + 1
        criar_conta(AGENCIA, numero_conta, usuarios, contas)

    elif opcao == "lc":
        listar_contas(contas)

    elif opcao == "q":
        print("✅ Saindo do sistema... até logo!")
        break

    else:
        print("❌ Operação inválida, tente novamente.")

