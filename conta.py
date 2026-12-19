from historico import Historico

class Conta:
    def __init__(self, numero, cliente,):
        self._historico = Historico()
        self._saldo = 0
        self._numero = numero
        self._cliente = cliente
        self._agencia = "0001"

    @property
    def historico(self):
        return self._historico


    @property
    def cliente(self):
        return self._cliente

    @property
    def agencia(self):
        return self._agencia
    
    @property
    def numero(self):
        return self._numero


    @classmethod
    def nova_conta(cls, cliente, numero):
        return cls(numero, cliente)



    @property
    def saldo(self):
        return self._saldo

    @property
    def agencia(self):
        return self._agencia

    def depositar(self, valor):

        if valor <= 0:
          return False
        self._saldo += valor
        return True

    def  sacar(self, valor):
        if valor <= 0:
            return False
        if valor > self._saldo:
            return False
        self._saldo -= valor
        return True
    