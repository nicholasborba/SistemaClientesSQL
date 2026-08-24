from banco import criar_tabela

from clientes import (
    cadastrar_cliente,
    listar_clientes,
    buscar_cliente,
    buscar_cliente_por_id,
    atualizar_cliente,
    remover_cliente
)


criar_tabela()


while True:

    print("\n=== SISTEMA DE CLIENTES ===")
    print("1 - Cadastrar cliente")
    print("2 - Listar clientes")
    print("3 - Buscar cliente")
    print("4 - Atualizar cliente")
    print("5 - Remover cliente")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":

        nome = input("Nome: ").strip()
        email = input("E-mail: ").strip()
        telefone = input("Telefone: ").strip()

        if not nome or not email:
            print("Nome e e-mail são obrigatórios.")
            continue

        cadastrar_cliente(nome, email, telefone)

        print("Cliente cadastrado com sucesso!")

    elif opcao == "2":

        clientes = listar_clientes()

        if not clientes:
            print("Nenhum cliente cadastrado.")

        else:
            print("\n=== CLIENTES CADASTRADOS ===")

            for cliente in clientes:
                print(
                    f"ID: {cliente[0]} | "
                    f"Nome: {cliente[1]} | "
                    f"E-mail: {cliente[2]} | "
                    f"Telefone: {cliente[3]}"
                )

    elif opcao == "3":

        nome = input("Digite o nome para buscar: ").strip()

        if not nome:
            print("Digite um nome para realizar a busca.")
            continue

        clientes = buscar_cliente(nome)

        if not clientes:
            print("Nenhum cliente encontrado.")

        else:
            print("\n=== RESULTADO DA BUSCA ===")

            for cliente in clientes:
                print(
                    f"ID: {cliente[0]} | "
                    f"Nome: {cliente[1]} | "
                    f"E-mail: {cliente[2]} | "
                    f"Telefone: {cliente[3]}"
                )

    elif opcao == "4":

        try:
            cliente_id = int(
                input("Digite o ID do cliente que deseja atualizar: ")
            )

        except ValueError:
            print("ID inválido. Digite apenas números.")
            continue

        cliente = buscar_cliente_por_id(cliente_id)

        if not cliente:
            print("Cliente não encontrado.")
            continue

        print("\n=== CLIENTE ATUAL ===")
        print(f"Nome: {cliente[1]}")
        print(f"E-mail: {cliente[2]}")
        print(f"Telefone: {cliente[3]}")

        nome = input("Novo nome: ").strip()
        email = input("Novo e-mail: ").strip()
        telefone = input("Novo telefone: ").strip()

        if not nome or not email:
            print("Nome e e-mail são obrigatórios.")
            continue

        atualizado = atualizar_cliente(
            cliente_id,
            nome,
            email,
            telefone
        )

        if atualizado:
            print("Cliente atualizado com sucesso!")
        else:
            print("Não foi possível atualizar o cliente.")

    elif opcao == "5":

        try:
            cliente_id = int(
                input("Digite o ID do cliente que deseja remover: ")
            )

        except ValueError:
            print("ID inválido. Digite apenas números.")
            continue

        cliente = buscar_cliente_por_id(cliente_id)

        if not cliente:
            print("Cliente não encontrado.")
            continue

        print("\n=== CLIENTE ENCONTRADO ===")
        print(f"Nome: {cliente[1]}")
        print(f"E-mail: {cliente[2]}")
        print(f"Telefone: {cliente[3]}")

        confirmacao = input(
            "\nDeseja realmente remover este cliente? (s/n): "
        ).strip().lower()

        if confirmacao == "s":

            removido = remover_cliente(cliente_id)

            if removido:
                print("Cliente removido com sucesso!")
            else:
                print("Não foi possível remover o cliente.")

        else:
            print("Operação cancelada.")

    elif opcao == "0":

        print("Programa encerrado.")
        break

    else:

        print("Opção inválida. Escolha uma opção do menu.")