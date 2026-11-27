tarefas = []

def main():
    print("Bem-vindo ao Sistema de Gerenciamento de Tarefas.")

    while True:
        print("\nMenu:")
        print("1. Adicionar Tarefa")
        print("2. Visualizar Tarefas")
        print("3. Marcar Tarefa como Concluída")
        print("4. Remover Tarefa")
        print("5. Sair")

        escolha = input("Digite o número qeu corresponde a opção desejada: ")

        if escolha == '1':
            descricao = input("Digite a descrição da tarefa: ")
            adicionar_tarefa(descricao)
        elif escolha == '2':
            visualizar_tarefas(tarefas=tarefas)
        elif escolha == '3':
            indice = int(input("Qual tarefa deseja concluir? "))
            marcar_concluida(indice)
        elif escolha == '4':
            indice = int(input("Qual tarefa deseja remover? "))
            remover_tarefa(indice)
        elif escolha == '5':
            print("Saindo do sistema.")
            break
        else:
            print("Opção inválida. Por favor, tente novamente.")




def adicionar_tarefa(descricao):
    tarefas.append({"descricao": descricao, "concluida": False})
    print(f"Tarefa '{descricao}' adicionada com sucesso.")

def visualizar_tarefas(tarefas):
    if not tarefas:
        print("Nenhuma tarefa encontrada.")
        return
    
    print("\nLista atual de tarefas: ")
    for i, tarefas in enumerate(tarefas):
        status = '[X]' if tarefas["concluida"] else "[ ]"
        print(f'{i + 1}. {status} {tarefas["descricao"]}')

def marcar_concluida(indice):
    if 0 <= indice <= len(tarefas):
        tarefas[indice]["concluida"] = True
        print(f"'Tarefa '{tarefas[indice]["descricao"]} foi marcada como concluída")
    else:
        print("Indice de tarefa inválido")

def remover_tarefa(indice):
    if 0 <= indice <= len(tarefas):
        del tarefas[indice]
    else:
        print("Indice de tarefa inválido")



main()
