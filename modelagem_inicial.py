# Optei por utilizar um dicionário de dicionários, pois facilita a busca e atualização dos produtos pelo nome.

estoque_produtos = {
    "Notebook": {
        "quantidade": 10,
        "preco": 3500.00
    },
    
    "Mouse": {
        "quantidade": 25,
        "preco": 20.50
    },
    
    "Teclado": {
        "quantidade": 15,
        "preco": 150.00
    }
}

while True:
    print("\n=== SISTEMA DE ESTOQUE ===")
    print("1 - Visualizar Estoque Atual")
    print("2 - Registrar Entrada de Produto")
    print("3 - Registrar Saída de Produto")
    print("4 - Sair do Sistema")

    # Captura a opção escolhida pelo usuário
    opcao_usuario = input("Escolha uma opção: ")

    if opcao_usuario == "1":
        # Mostra os produtos cadastrados no estoque
        for produto, dados in estoque_produtos.items():
            print(f"{produto} - Quantidade: {dados['quantidade']} | Preço: R$ {dados['preco']}")

    elif opcao_usuario == "2":
        nome_produto = input("Digite o nome do produto: ")

        # Converte a quantidade digitada de string para inteiro
        quantidade_entrada = int(input("Digite a quantidade de entrada: "))

        # Verifica se o produto existe no estoque
        if nome_produto in estoque_produtos:
            estoque_produtos[nome_produto]["quantidade"] += quantidade_entrada
            print("Quantidade atualizada com sucesso.")
        else:
            print("Produto não encontrado.")
    
    elif opcao_usuario == "3":
        nome_produto = input("Digite o nome do produto: ")
        
        # Converte a quantidade digitada para inteiro
        quantidade_saida = int(input("Digite a quantidade de saída: "))
        
        # Verifica se o produto existe
        if nome_produto in estoque_produtos:
            
            # Verifica se há estoque suficiente
            if estoque_produtos[nome_produto]["quantidade"] >= quantidade_saida:
                estoque_produtos[nome_produto]["quantidade"] -= quantidade_saida
                print("Saída registrada com sucesso.")
            else:
                print("Estoque insuficiente.")
            
        else:
            print("Produto não encontrado.")

    elif opcao_usuario == "4":
        print("Sistema encerrado. Até logo!")
        break
    else:
        print("Opção inválida. Tente novamente.")