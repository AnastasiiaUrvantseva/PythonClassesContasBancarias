#definem as acoes que o objeto pode realizar
class Conta:
    def __init__(self, numero, cpf, nomeTitular, saldo): #__init__() serve para a inicialização de classes
        self.numero = numero
        self.cpf = cpf
        self.nomeTitular = nomeTitular
        self.saldo = saldo

    def depositar(self, valor):
        self.saldo += valor

    def sacar(self, valor):
        if self.saldo < valor:  #valida se existe saldo para saque
            return False
        else:
            self.saldo -= valor
            return True

    def transfereValor(self, contaDestino, valor):
        if self.saldo < valor:
            return ("Nao existe saldo suficiente")
        else:
            contaDestino.depositar(valor)
            self.saldo -= valor
            return ("Transferencia Realizada com Sucesso!")

    def gerar_extrato(self):
        print(f"numero: {self.numero} \n cpf: {self.cpf} \n saldo: {self.saldo} \n ")

#para transferencias
def main():
    conta1 = Conta(1, 123, "Joao", 1000)
    conta2 = Conta(3, 456, "Maria", 500)

    print("Saldo antes da transferencia")
    print(f"Saldo da conta 1: R${conta1.saldo}")
    print(f"Saldo da conta 2: R${conta2.saldo} \n")

    conta1.transfereValor(conta2, 300)
    print("Saldo apos a transferencia")
    print(f"Saldo da conta 1: R${conta1.saldo}")
    print(f"Saldo da conta 2: R${conta2.saldo}")


#para Ver enderecos das contas e igualas eles
'''def main():
    conta1 = Conta(1, 123, "Joao", 0)
    conta2 = Conta(3, 456, "Maria", 0)

    if (conta1 != conta2):
        print("Enderecos de memoria diferentes")

    print(conta1)
    print(conta2)

    print(conta1.saldo)
    print(conta2.saldo)
    conta1.depositar(300)
    print(conta1.saldo)
    print(conta2.saldo)

    conta1 = conta2 #bota contas na mesma memoria

    if (conta1 == conta2):
        ...
        print("Enderecos de memoria iguais")

    print(conta1)
    print(conta2)

    print(conta1.saldo)
    print(conta2.saldo)
    conta1.depositar(1000)
    print(conta1.saldo)
    print(conta2.saldo)'''


#para sacar e validar valor
'''valor_saque = 200
    resultado_saque = conta1.sacar(valor_saque)

    #validando o retorno para verificar se o saque foi realizado
    if resultado_saque:
        print(f"Saque de R$ {valor_saque} realizado com sucesso!")
        print(f"Saldo atual: R$ {conta1.saldo}")

    else:
        print("Saldo insuficiente para realizar o saque.")'''

if __name__ == "__main__":
    main()