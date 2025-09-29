from datetime import datetime


consultas = []


especialidades = [
    "Neurologista",
    "Ortopedista",
    "Clínico Geral",
    "Pneumologista",
    "Cardiologista"
]


def validar_data(data_str, hora_str):
    try:
        data_hora = datetime.strptime(f"{data_str} {hora_str}", "%d/%m/%Y %H:%M")
        return data_hora if data_hora > datetime.now() else None
    except ValueError:
        return None


def validar_cpf(cpf):
    return cpf.isdigit() and len(cpf) == 11


def validar_telefone(telefone):
    return telefone.isdigit() and len(telefone) >= 10


def marcar_consulta():
    while True:
        nome = input("Digite o nome: ").strip()
        if nome:
            break
        print("❗ Nome não pode ficar vazio!")

    while True:
        cpf = input("Digite o CPF (apenas números): ").strip()
        if validar_cpf(cpf):
            break
        print("❗ CPF inválido! Deve conter exatamente 11 dígitos numéricos.")

    while True:
        telefone = input("Digite o telefone com DDD (apenas números): ").strip()
        if validar_telefone(telefone):
            break
        print("❗ Telefone inválido! Deve conter pelo menos 10 dígitos numéricos (com DDD).")

    print("\nEscolha a especialidade:")
    for idx, esp in enumerate(especialidades, 1):
        print(f"{idx}. {esp}")
    try:
        escolha = int(input("Digite o número correspondente à especialidade: "))
        if 1 <= escolha <= len(especialidades):
            especialidade = especialidades[escolha - 1]
        else:
            print("❗ Opção inválida.\n")
            return
    except ValueError:
        print("❗ Entrada inválida.\n")
        return

    data_str = input("Digite a data da consulta: ")
    hora_str = input("Digite o horário da consulta (ex: 14:30): ")
    data_hora = validar_data(data_str, hora_str)

    if not data_hora:
        print("❗ Data e horário inválidos ou no passado.\n")
        return

    consultas.append({
        "nome": nome,
        "cpf": cpf,
        "telefone": telefone,
        "especialidade": especialidade,
        "data": data_hora
    })
    print("✅ Consulta marcada com sucesso!\n")


def listar_consultas():
    if not consultas:
        print("⚠️ Você não possui consultas marcadas.\n")
    else:
        print("📅 Consultas Agendadas:")
        for i, c in enumerate(consultas, 1):
            print(f"{i}. {c['nome']} - CPF: {c['cpf']} - Tel: {c['telefone']} - {c['especialidade']} - {c['data'].strftime('%d/%m/%Y às %H:%M')}")
        print()


def cancelar_consulta():
    if not consultas:
        print("⚠️ Você não possui consultas marcadas.\n")
        return

    listar_consultas()
    try:
        escolha = int(input("Digite o número da consulta que deseja CANCELAR ou 0 para voltar ao menu: "))
        if escolha == 0:
            return
        indice = escolha - 1
        if 0 <= indice < len(consultas):
            confirmacao = input("Você tem certeza que deseja cancelar esta consulta? (SIM/NÃO): ").strip().upper()
            if confirmacao == "SIM":
                consultas.pop(indice)
                print("❌ Consulta cancelada com sucesso.\n")
            else:
                print("❎ Cancelamento abortado.\n")
        else:
            print("❗ Consulta não encontrada.\n")
    except ValueError:
        print("❗ Entrada inválida.\n")


def reagendar_consulta():
    if not consultas:
        print("⚠️ Você não possui consultas marcadas.\n")
        return

    listar_consultas()
    try:
        escolha = int(input("Digite o número da consulta que deseja REAGENDAR ou 0 para voltar ao menu: "))
        if escolha == 0:
            return
        indice = escolha - 1
        if 0 <= indice < len(consultas):
            nova_data = input("Digite a nova data da consulta (ex: 25/05/2025): ")
            novo_horario = input("Digite o novo horário da consulta (ex: 14:30): ")
            data_hora = validar_data(nova_data, novo_horario)
            if not data_hora:
                print("❗ Data e horário inválidos ou no passado.\n")
                return
            consultas[indice]["data"] = data_hora
            print("✅ Consulta reagendada com sucesso.\n")
        else:
            print("❗ Consulta não encontrada.\n")
    except ValueError:
        print("❗ Entrada inválida.\n")


def menu():
    while True:
        print("===== SISTEMA DE CONSULTAS =====")
        print("1. Marcar consulta")
        print("2. Listar consultas")
        print("3. Cancelar consulta")
        print("4. Reagendar consulta")
        print("0. Sair")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            marcar_consulta()
        elif opcao == "2":
            listar_consultas()
        elif opcao == "3":
            cancelar_consulta()
        elif opcao == "4":
            reagendar_consulta()
        elif opcao == "0":
            print("👋 Encerrando o sistema.")
            break
        else:
            print("❗ Opção inválida.\n")


menu()