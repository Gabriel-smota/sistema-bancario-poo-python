from datetime import datetime


class Historico:
   
    def __init__(self):
        self._transacoes = []

    @property
    def transacoes (self):
        return self._transacoes
    
    def adicionar_transacao(self, transacao):
        registro = {"valor": transacao.valor, "tipo": transacao.__class__.__name__, "data": datetime.now().strftime("%d-%m-%Y %H:%M:%S")}
        self._transacoes.append(registro)