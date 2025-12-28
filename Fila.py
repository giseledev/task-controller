# ESTRUTURA DA FILA: armazena tarefas normais, que são "resolvidas" por ordem de chegada (FIFO)

from No import No
class Fila:
   def __init__(self):
       self.inicio = None                                  # primeiro elemento
       self.fim = None                                     # último elemento

   def enfileirar(self, valor):
       novo_no = No(valor)
       if self.fim:                                       # se a fila já tem elementos, o atual último (fim) aponta para o novo nó.
           self.fim.proximo = novo_no
       self.fim = novo_no                                 # atualiza: o novo nó vira o último da fila

       if self.inicio == None:                            # se a fila estava vazia, início e fim apontam para o mesmo nó
           self.inicio = novo_no

   def desenfileirar(self):
       if not self.inicio:                                # se não tiver ninguém na fila
           return None
       valor_removido = self.inicio.Info                  # pega/guarda o valor do primeiro [da fila], e move o início para o próximo nó
       self.inicio = self.inicio.proximo

       if not self.inicio:                                # se a fila ficou vazia, o fim também fica
           self.fim = None
       return valor_removido                              # mostra/devolve o valor que foi removido (lembrando que ele foi guardado antes)

   def isEmpty(self):
       if self.inicio == None:
           return True
       else:
           return False

   def peek(self):                                       # olhar o próximo a sair
       if not self.inicio:
           return None
       return self.inicio.Info