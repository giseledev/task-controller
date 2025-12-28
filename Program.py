# python ProgramV2.py

from Pilha import Pilha
from Fila import Fila
from No import No

pilha = Pilha()
fila = Fila()

def menu():
    while True:
       print("\n")
       print("MENU:")
       print("1 - Adicionar tarefa")
       print("2 - Executar próxima tarefa")
       print("3 - Mostrar todas as tarefas urgentes")
       print("4 - Mostrar todas as tarefas normais")
       print("5 - Sair")

       entrada = str(input("Escolha uma opção (de 1 a 5):\n")).strip()
       if entrada.isdigit() == True:
           opcao = int(entrada)
           if opcao == 1:
               adicionarTarefa()
           elif opcao == 2:
               executarTarefa()
           elif opcao == 3:
               listarPilha()
           elif opcao == 4:
               listarFila()
           elif opcao >= 5:
               print("Saindo do programa...")
               break
       else:
           print("Entrada inválida, digite um número")
           continue

def adicionarTarefa():
   descricao = str(input("Tarefa: "))
   while True:
       prioridade = str(input("Essa tarefa é normal ou urgente? ")).lower()

       if prioridade == "urgente":
           pilha.push(descricao)
           print("Sua tarefa foi marcada como Urgente")
           break

       elif prioridade == "normal":
           fila.enfileirar(descricao)
           print("Sua tarefa foi marcada como Normal")
           break

       else:
           print("Tente novamente digitando apenas 'normal' ou 'urgente'")
           print(f"Você digitou {prioridade}")

# pegar e resolver a próxima tarefa, seguindo a regra de prioridade:
def executarTarefa():
   if not pilha.isEmpty():                                                                  # verifica se a pilha NÃO está vazia
       tarefa = pilha.pop()

   elif not fila.isEmpty():                                                                 # verifica se a fila NÃO está vazia
       tarefa = fila.desenfileirar()
       print(f"Executando tarefa normal: {tarefa}")

   else:
       print("Não há nada para ser executado")

# verifica tarefas urgentes a serem executadas:
def listarPilha():
   contador = 1

   if not pilha.isEmpty():
       aux = pilha.topo
       while aux != None:
           print(f"Item: {contador} - Tarefa: {aux.Info}")
           contador = contador + 1
           aux = aux.proximo
   else:
       print("Não há tarefas urgentes")

# percorre a fila e mostra todas as tarefas normais:
def listarFila():
   contador = 1

   if not fila.isEmpty():
       aux = fila.inicio
       while aux != None:
           print(f"Item: {contador} - Tarefa: {aux.Info}")
           contador = contador + 1
           aux = aux.proximo
   else:
       print("Não há tarefas normais")

menu()