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
        produtos.append(nome)
        print ("Produto cadastrado com sucesso")

    elif opcao == "2":
        if len(produtos) == 0:
            print("Estoque zerado")
        else:
            print("========== Produtos Cadastrados ========")
        
            for produto in produtos:
                print(produto)

    elif opcao == "3":
        print ("Remover produto")

    elif opcao == "4":
        print ("Encerrando sistema...")
        break
    else:
        print("opção inválida")

