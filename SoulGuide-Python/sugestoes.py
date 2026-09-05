def mostrar_sugestao():
    print("\n SOULGUIDE - SUGESTÕES ")
    print("Escolha um interesse:")
    print("1 - Reciclagem")
    print("2 - Transporte")
    print("3 - Energia")
    print("4 - Água")
    print("0 - Voltar")

    try:
        opcao = int(input("Escolha uma opção: "))
    except ValueError:
        print("Digite apenas números.")
        return

    if opcao == 1:
        print("\nSugestão do SoulGuide:")
        print("Separe materiais recicláveis, como papel, plástico, vidro e metal.")

    elif opcao == 2:
        print("\nSugestão do SoulGuide:")
        print("Sempre que possível, prefira caminhar, andar de bicicleta ou utilizar transporte público.")

    elif opcao == 3:
        print("\nSugestão do SoulGuide:")
        print("Apague as luzes quando sair de um ambiente e desligue aparelhos que não estiverem sendo utilizados.")

    elif opcao == 4:
        print("\nSugestão do SoulGuide:")
        print("Feche a torneira enquanto escova os dentes e evite desperdícios de água.")

    elif opcao == 0:
        return

    else:
        print("Opção inválida.")