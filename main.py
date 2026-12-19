import textwrap
from math import isfinite

from conta_corrente import ContaCorrente
from deposito import Deposito
from pessoa_fisica import PessoaFisica
from saque import Saque


VERDE = "\033[32m"
VERMELHO = "\033[31m"
AMARELO = "\033[33m"
RESET = "\033[0m"


def aviso(texto, cor):
    print(f"{cor}{texto}{RESET}")


def menu():
    texto = """
    =============== MENU ===============
    [1] Depositar
    [2] Sacar
    [3] Extrato
    [4] Criar usuário
    [5] Criar conta
    [6] Listar contas
    [0] Sair
    => """
    return input(textwrap.dedent(texto)).strip()


def filtrar_cliente(cpf, clientes):
    for cliente in clientes:
        if cliente.cpf == cpf:
            return cliente
    return None


def pedir_cliente(clientes):
    cpf = input("Informe o CPF do cliente (somente números): ").strip()
    cliente = filtrar_cliente(cpf, clientes)
    if cliente is None:
        aviso("Cliente não encontrado.", AMARELO)
    return cliente


def criar_cliente(clientes):
    cpf = input("Informe o CPF (11 dígitos): ").strip()
    if len(cpf) != 11 or not cpf.isascii() or not cpf.isdigit():
        aviso("CPF inválido. Informe 11 dígitos.", VERMELHO)
        return

    if filtrar_cliente(cpf, clientes) is not None:
        aviso("Já existe um cliente com esse CPF.", AMARELO)
        return

    nome = input("Nome completo: ").strip()
    data_nascimento = input("Data de nascimento (dd-mm-aaaa): ").strip()
    endereco = input("Endereço: ").strip()

    if not nome or not data_nascimento or not endereco:
        aviso("Preencha o nome, a data de nascimento e o endereço.", VERMELHO)
        return

    cliente = PessoaFisica(
        cpf=cpf, nome=nome, data_nascimento=data_nascimento, endereco=endereco
    )
    clientes.append(cliente)
    aviso("Usuário criado com sucesso!", VERDE)


def criar_conta(clientes, contas):
    cliente = pedir_cliente(clientes)
    if cliente is None:
        return

    conta = ContaCorrente.nova_conta(cliente=cliente, numero=len(contas) + 1)
    cliente.adicionar_conta(conta)
    contas.append(conta)
    aviso(f"Conta {conta.numero} criada com sucesso!", VERDE)


def listar_contas(contas):
    if not contas:
        aviso("Nenhuma conta cadastrada.", AMARELO)
        return

    for conta in contas:
        print("=" * 36)
        print(conta)


def escolher_conta(clientes):
    cliente = pedir_cliente(clientes)
    if cliente is None:
        return None

    if not cliente.contas:
        aviso("Esse cliente ainda não tem conta.", AMARELO)
        return None

    if len(cliente.contas) == 1:
        return cliente.contas[0]

    print("Contas do cliente:")
    for conta in cliente.contas:
        print(f"Conta {conta.numero} | Saldo: R$ {conta.saldo:.2f}")

    numero = input("Digite o número da conta: ").strip()
    for conta in cliente.contas:
        if str(conta.numero) == numero:
            return conta

    aviso("Conta não encontrada para esse cliente.", AMARELO)
    return None


def ler_valor():
    texto = input("Informe o valor em R$: ").strip().replace(",", ".")
    try:
        valor = float(texto)
    except ValueError:
        aviso("Valor inválido. Digite um número, por exemplo 50,00.", VERMELHO)
        return None

    if not isfinite(valor) or valor <= 0:
        aviso("Informe um valor válido maior que zero.", VERMELHO)
        return None

    return valor


def movimentar(clientes, tipo_transacao, mensagem_sucesso, mensagem_falha):
    conta = escolher_conta(clientes)
    if conta is None:
        return

    valor = ler_valor()
    if valor is None:
        return

    quantidade_antes = len(conta.historico.transacoes)
    conta.cliente.realizar_transacao(conta, tipo_transacao(valor))

    
    if len(conta.historico.transacoes) > quantidade_antes:
        aviso(mensagem_sucesso, VERDE)
    else:
        aviso(mensagem_falha, VERMELHO)


def exibir_extrato(clientes):
    conta = escolher_conta(clientes)
    if conta is None:
        return

    print("\n================ EXTRATO ================")
    transacoes = conta.historico.transacoes
    if not transacoes:
        print("Não foram realizadas movimentações.")

    for registro in transacoes:
        print(f"{registro['data']} | {registro['tipo']}: R$ {registro['valor']:.2f}")

    print(f"\nSaldo: R$ {conta.saldo:.2f}")
    print("=" * 40)


def main():
    clientes = []
    contas = []

    while True:
        opcao = menu()

        if opcao == "1":
            movimentar(
                clientes, Deposito, "Depósito realizado com sucesso!",
                "Não foi possível realizar o depósito.",
            )
        elif opcao == "2":
            movimentar(
                clientes, Saque, "Saque realizado com sucesso!",
                "Saque recusado. Confira o saldo ou os limites da conta.",
            )
        elif opcao == "3":
            exibir_extrato(clientes)
        elif opcao == "4":
            criar_cliente(clientes)
        elif opcao == "5":
            criar_conta(clientes, contas)
        elif opcao == "6":
            listar_contas(contas)
        elif opcao == "0":
            aviso("Obrigado por utilizar nosso sistema bancário!", VERDE)
            break
        else:
            aviso("Opção inválida. Escolha uma opção do menu.", VERMELHO)


if __name__ == "__main__":
    main()