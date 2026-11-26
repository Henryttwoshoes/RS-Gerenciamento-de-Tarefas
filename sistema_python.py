def main():
    print("Bem-vindo ao Sistema de Gerenciamento de Tarefas.")

    while True:
        print("\nMenu:")
        print("1. Adicionar Tarefa")
        print("2. Visualizar Tarefa")
        print("3. Marcar Tarefa como Concluída")
        print("4. Remover Tarefa")
        print("5. Sair")

        escolha = input("Digite o número qeu corresponde a opção desejada: ")

        if escolha == '1':
            print("Funcionalidade escolhida 'Adicionar Tarefa'")
        elif escolha == '2':
            print("Funcionalidade escolhida 'Visualizar Tarefa'")
        elif escolha == '3':
            print("Funcionalidade escolhida 'Marcar Tarefa como Concluída'")
        elif escolha == '4':
            print("Funcionalidade escolhida 'Remover Tarefa'")
        elif escolha == '5':
            print("Saindo do sistema.")
            break
        else:
            print("Opção inválida. Por favor, tente novamente.")

main()