from conta import Conta

class ContaCorrente (Conta):
    def __init__(self,numero, cliente, limite=500, limite_saques=3):
        super().__init__(numero, cliente,)
        self.limite = limite
        self.limite_saques = limite_saques


    def __str__(self):
         return f"Agencia: {self.agencia}\nConta: {self.numero}\ntitular: {self.cliente.nome}"
    
        

    def sacar (self,valor):
        numero_saques = 0 
        for transacao in self.historico.transacoes:
            if transacao["tipo"] == "Saque":
                numero_saques += 1 

        if valor > self.limite:
            return False 
        
        elif numero_saques >= self.limite_saques:
            return False
        
        
        else:
            return super().sacar(valor)