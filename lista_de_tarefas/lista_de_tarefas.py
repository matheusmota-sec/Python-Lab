#Lista de Tarefas
tarefas = []
#titulo
#concluidas
titulo = input("Digite o título da tarefa: ")
tarefas.append(titulo)
tarefas[-1] = {"titulo": titulo, "concluida": False}
print(tarefas)

for numero, tarefa in enumerate(tarefas):
    print(f"{numero + 1}. {tarefa['titulo']} - {'Concluída' if tarefa['concluida'] else 'Pendente'}")
    numero_tarefa = int(input("Digite o número da tarefa que deseja marcar como concluída: "))
    tarefas[numero_tarefa - 1]['concluida'] = True

    numero = int(input("Digite o número da tarefa que deseja remover: "))
    if 0 < numero <= len(tarefas):
        tarefas.pop(numero - 1)
    else:
        print("Número inválido. Nenhuma tarefa removida.")

while True:
    print("\nLista de Tarefas:")
    for numero, tarefa in enumerate(tarefas):
        print(f"{numero + 1}. {tarefa['titulo']} - {'Concluída' if tarefa['concluida'] else 'Pendente'}")

    acao = input("\nDigite 'a' para adicionar uma nova tarefa, 'c' para marcar uma tarefa como concluída, 'r' para remover uma tarefa ou 's' para sair: ").lower()

    if acao == 'a':
        titulo = input("Digite o título da nova tarefa: ")
        tarefas.append({"titulo": titulo, "concluida": False})
    elif acao == 'c':
        numero_tarefa = int(input("Digite o número da tarefa que deseja marcar como concluída: "))
        if 0 < numero_tarefa <= len(tarefas):
            tarefas[numero_tarefa - 1]['concluida'] = True
        else:
            print("Número inválido. Nenhuma tarefa marcada como concluída.")
    elif acao == 'r':
        numero_tarefa = int(input("Digite o número da tarefa que deseja remover: "))
        if 0 < numero_tarefa <= len(tarefas):
            tarefas.pop(numero_tarefa - 1)
        else:
            print("Número inválido. Nenhuma tarefa removida.")
    elif acao == 's':
        break
    else:
        print("Ação inválida. Tente novamente.")


