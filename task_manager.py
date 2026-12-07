import json

tarefas = []

try:
    with open("gerenciador.json", "r") as gerenciador:
        tarefas = json.load(gerenciador)
except FileNotFoundError:
    pass

def adicionar_tarefas():
    tarefa_nome = input("Adicione uma tarefa: ").strip()
    if not tarefa_nome:
        print("Preencha com uma tarefa")
        return      
    tarefa = {"nome": tarefa_nome, 
        "estado": False}
    tarefa_concluida = input("A terafa está concluída? ").upper().strip()
    if tarefa_concluida not in ("SIM", "NÃO", "NAO"):
        print("A resposta deve ser sim ou não")
        return
    if tarefa_concluida == "SIM":
        tarefa["estado"] = True
        
    tarefas.append(tarefa)

def listar_tarefas():
    counter = 0
    for tarefa in tarefas:
        counter += 1
        if tarefa["estado"] == False:
            estado_atual = "Pendente"
        else:
            estado_atual = "Concluída"
        print(f"{counter}. {tarefa["nome"]}({estado_atual})")
      
def remover_tarefa():
    try:
        tarefa_removida = int(input("Tarefa a ser removida: "))
        if tarefa_removida >= 1 and tarefa_removida <= len(tarefas):
            tarefas.pop(tarefa_removida-1)
        else:
            print("Coloque um número de tarefa válido")
    except ValueError: 
        print("Coloque um número de tarefa válido")

def concluir_tarefa():
    try:
        tarefa_conclusao = int(input("Conclua uma tarefa: "))
    except ValueError:
        print("Tarefa inexistente. Digite um número válido")
        return
        
    if tarefa_conclusao < 1 or tarefa_conclusao > len(tarefas):
        print("Tarefa inexistente. Digite um número válido: ")
    else:
        tarefas[tarefa_conclusao-1]["estado"] = True
        
while True:
    try:
        opcao = int(input("""Digite 1 para adicionar tarefa: 
Digite 2 para listar tarefas:
Digite 3 para remover uma tarefa: 
Ditite 4 para concluir uma tarefa
Digite 5 para sair: """))
    except ValueError:
        print("A opção vai de 1 a 5")
        continue
    
    if opcao == 1:
        adicionar_tarefas()
    elif opcao == 2:
        listar_tarefas()
    elif opcao == 3:
        remover_tarefa()
    elif opcao == 4:
        concluir_tarefa()
    elif opcao == 5:
        break
    else:
        print("A opção vai de 1 a 5")

with open ("gerenciador.json", "w") as gerenciador:
    json.dump(tarefas, gerenciador)
