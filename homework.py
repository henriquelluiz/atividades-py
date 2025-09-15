import datetime

# ===============================
# Sistema de Agendamento - Barbearia
# ===============================

# Constantes
MAX_BARBEIROS = 3
TEMPO_SERVICO = datetime.timedelta(minutes=40)

# Lista de agendamentos
agendamentos = []


def cadastrar_cliente():
    """
    Cadastra um novo cliente no sistema.
    Retorna o nome do cliente.
    """
    nome = input("Digite o nome do cliente: ")
    telefone = input("Digite o telefone do cliente: ")
    return {"nome": nome, "telefone": telefone}


def verificar_disponibilidade(data_hora):
    """
    Verifica se há vagas disponíveis em determinado horário.
    Retorna True se houver vaga, False caso contrário.
    """
    ocupados = sum(1 for ag in agendamentos if ag["data_hora"] == data_hora)
    return ocupados < MAX_BARBEIROS


def sugerir_horario(data_hora):
    """
    Sugere o próximo horário disponível a partir de um horário inicial.
    Avança de 40 em 40 minutos até encontrar um horário com vaga.
    """
    while not verificar_disponibilidade(data_hora):
        data_hora += TEMPO_SERVICO
    return data_hora


def cadastrar_agendamento():
    """
    Cadastra um agendamento para um cliente.
    Caso o horário esteja cheio, sugere o próximo horário disponível.
    """
    cliente = cadastrar_cliente()

    data = input("Digite a data do agendamento (dd/mm/aaaa): ")
    hora = input("Digite a hora do agendamento (HH:MM): ")

    try:
        data_hora = datetime.datetime.strptime(f"{data} {hora}", "%d/%m/%Y %H:%M")
    except ValueError:
        print("❌ Data ou hora inválida. Tente novamente.")
        return

    if verificar_disponibilidade(data_hora):
        agendamentos.append({"cliente": cliente, "data_hora": data_hora})
        print(f"✅ Agendamento confirmado para {cliente['nome']} em {data_hora}.")
    else:
        novo_horario = sugerir_horario(data_hora)
        print(f"⚠️ Horário indisponível! Próximo horário disponível: {novo_horario}")
        escolha = input("Deseja confirmar neste horário? (s/n): ")
        if escolha.lower() == "s":
            agendamentos.append({"cliente": cliente, "data_hora": novo_horario})
            print(f"✅ Agendamento confirmado para {cliente['nome']} em {novo_horario}.")
        else:
            print("❌ Agendamento cancelado.")


def listar_agendamentos():
    """
    Lista todos os agendamentos cadastrados.
    """
    if not agendamentos:
        print("Nenhum agendamento encontrado.")
        return
    print("\n📅 Agendamentos:")
    for ag in sorted(agendamentos, key=lambda x: x["data_hora"]):
        cliente = ag["cliente"]
        print(f"- {cliente['nome']} ({cliente['telefone']}) em {ag['data_hora']}")


def cancelar_agendamento():
    """
    Cancela um agendamento com base no nome do cliente e na data/hora.
    """
    nome = input("Digite o nome do cliente para cancelar: ")
    data = input("Digite a data do agendamento (dd/mm/aaaa): ")
    hora = input("Digite a hora do agendamento (HH:MM): ")

    try:
        data_hora = datetime.datetime.strptime(f"{data} {hora}", "%d/%m/%Y %H:%M")
    except ValueError:
        print("❌ Data ou hora inválida.")
        return

    for ag in agendamentos:
        if ag["cliente"]["nome"].lower() == nome.lower() and ag["data_hora"] == data_hora:
            agendamentos.remove(ag)
            print(f"✅ Agendamento de {nome} em {data_hora} cancelado com sucesso.")
            return

    print("❌ Agendamento não encontrado.")


def menu():
    """
    Menu principal do sistema de agendamento.
    """
    while True:
        print("\n=== Sistema de Agendamento ===")
        print("1. Cadastrar Agendamento")
        print("2. Listar Agendamentos")
        print("3. Cancelar Agendamento")
        print("4. Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_agendamento()
        elif opcao == "2":
            listar_agendamentos()
        elif opcao == "3":
            cancelar_agendamento()
        elif opcao == "4":
            print("👋 Saindo do sistema...")
            break
        else:
            print("❌ Opção inválida. Tente novamente.")


# Execução principal
if __name__ == "__main__":
    menu()
