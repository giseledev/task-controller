class No:
    def __init__(self, Info):
        self.Info = Info                                # guarda o valor do nó
        self.proximo = None                             # aponta para o próximo nó (ou None, se não houver)
        
    def __str__(self):
        return f'Info: {self.Info}'