from graphviz import Digraph

# Criar o fluxograma
fluxo = Digraph("FluxoUsuario", format="png")
fluxo.attr(rankdir="TB", size="8")

# Nós principais
fluxo.node("inicio", "Início do Sistema", shape="oval")
fluxo.node("menu", "Exibir Menu de Opções", shape="box")

# Opções do menu
fluxo.node("cadastrar_cliente", "Cadastrar Cliente", shape="box")
fluxo.node("cadastrar_agendamento", "Cadastrar Agendamento", shape="box")
fluxo.node("listar_agendamentos", "Listar Agendamentos", shape="box")
fluxo.node("cancelar_agendamento", "Cancelar Agendamento", shape="box")
fluxo.node("consultar_disponibilidade", "Consultar Disponibilidade", shape="box")
fluxo.node("sair", "Sair do Sistema", shape="oval")

# Conexões
fluxo.edge("inicio", "menu")

# Saídas do menu
fluxo.edge("menu", "cadastrar_cliente")
fluxo.edge("menu", "cadastrar_agendamento")
fluxo.edge("menu", "listar_agendamentos")
fluxo.edge("menu", "cancelar_agendamento")
fluxo.edge("menu", "consultar_disponibilidade")
fluxo.edge("menu", "sair")

# Retornos ao menu
fluxo.edge("cadastrar_cliente", "menu")
fluxo.edge("cadastrar_agendamento", "menu")
fluxo.edge("listar_agendamentos", "menu")
fluxo.edge("cancelar_agendamento", "menu")
fluxo.edge("consultar_disponibilidade", "menu")

# Renderizar
fluxo_path = "/home/henriqueluiz/Documents/Python/Universityz/fluxo_usuario_salao"
fluxo.render(fluxo_path, cleanup=True)

fluxo_path + ".png"
