# ESTRUTURA DA PILHA: armazenar tarefas urgentes que devem ser resolvidas imediatamente: a última tarefa urgente adicionada é resolvida primeiro (LIFO)

from No import No
class Pilha:
   def __init__(self):
       self.topo = None

   def push(self, valor):
       novo_no = No(valor)                                   # cria um novo Nó (objeto da classe Nó)
       novo_no.proximo = self.topo                           # faz o novo nó apontar para o topo atual
       self.topo = novo_no                                   # atualiza o topo para ser o novo nó
       print(f"Tarefa: {valor} adicionada")

   def pop(self):
       if self.topo is None:
           print("A pilha está vazia!")
           return None

       valor = self.topo.Info                                # guarda o valor do nó que vai sair
       self.topo = self.topo.proximo                         # remove o nó do topo
       print(f"Executando tarefa urgente: {valor}")          # mostra o nó removido
       return valor

   def isEmpty(self):                                        # verificar se a pilha está vazia
       if self.topo == None:
           return True
       else:
           return False

   def peek(self):
       if self.topo is None:
           print("Pilha vazia!")
           return None
       return self.topo.Info