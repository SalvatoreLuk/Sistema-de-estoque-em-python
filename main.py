produtos = []

while True:

    print("================ Sistema de Estoque =============")
    print("1 - Cadastrar produto")
    print("2 - Listar produtos")
    print("3 - Remover o produto")
    print("4 - Sair")

    opcao = input ("Escolha uma opção: ")

    if opcao == "1":
        nome = input ("Digite o nome do produto:")
        preco = float(input("Preço do produto: "))
        quantidade = int(input("Quantidade: "))

        produto = {
            "nome": nome,
            "preço": preco,
            "quantidade": quantidade
        }
        
        produtos.append(produto)
        print ("Produto cadastrado com sucesso!")

    elif opcao == "2":
        if len(produtos) == 0:
            print("Estoque zerado")
        else:
            print("========== Produtos Cadastrados ========")
        
            for produto in produtos:
                print(f"Nome: {produto['nome']}")
                print(f"Preço: R${produto['preço']:.2f}")
                print(f"Quantidade: {produto['quantidade']}")
                print("--------------------------------------")
    elif opcao == "3":
        nome = input ("nome do produto: ")

        for produto in produtos:
            if produto["nome"] == nome:
                produtos.remove(produto)
                print("produto removido com sucesso: ", produto)
                break   
        else:
         print ("produto não encontrado")
         
        
    elif opcao == "4":
        print ("Encerrando sistema...")
        break
    else:
        print("opção inválida")

