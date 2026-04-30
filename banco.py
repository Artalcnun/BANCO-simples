def main():
    conta=0
    saldo=0
    senha=0
    autenticado=0
    def comeco():
        print("Olá seja muito bem vindo ao BANCO ART\n")
        print("O que pretende com nosso banco hoje?\n")
        print("1.Criar conta:\n2.Fazer um deposito:\n3.Saque:\n4.Transferencia\n5.Consulta de saldo\n")
        print("Escreva um dos numeros caso queira o serviço\n")
        resposta=input().lower()
        if resposta =="1":
            criar_conta()
        elif resposta=="2":
            fazer_deposito()
        elif resposta=="3":
            saque()
        elif resposta=="4":
            transferencia()
        elif resposta=="5":
            consulta_do_saldo()
    def criar_conta():
        nonlocal conta
        nonlocal senha
        print("Escreva seu nome para criar uma conta")
        conta=input()
        print("Agora escreva uma senha (É importante que se lembre dela):")
        senha=(input())
        algo_a_mais()

    def fazer_deposito():
        nonlocal saldo
        if not conta: 
            print("Antes de depositar você precisa fazer uma conta primeiro")
            criar_conta()
        elif conta:
            seguranca()
            if seguranca():
                print("Quanto gostaria de depositar?\n")
                saldo=float(input())
                algo_a_mais()
            else:
                print("Conta ou senha incorreta")
                return fazer_deposito()

    def saque():
        seguranca()
        nonlocal saldo
        if saldo<=0:
            print("Não foi possivel reconhecer valor monetario em sua conta")
            return algo_a_mais()
        print("Quanto deseja sacar:")
        saque=float(input("->"))
        if saque>saldo:
            print("Valor indisponivel")
        else:
            saldo-=saque
            print(f"Valor restante:{saldo}")
            algo_a_mais()
    def transferencia():
        seguranca()
        nonlocal saldo
        if seguranca():
            print("Para quem pretende fazer a transação?\n")
            pessoa=input()
            transferencia=float(input("Quanto pretende transferir:"))
            if transferencia>saldo:
                print("Valor indisponivel")
                return algo_a_mais()
            else:
                print(f"Você está mandando um pix para {pessoa}?")
                certificacao=input("Y/N:").lower()
                if certificacao=="y":
                    print(f"Transferencia de {transferencia} feita para {pessoa}")
                    algo_a_mais()
                elif certificacao=="n":
                    comeco()
        else:
            comeco()

    def consulta_do_saldo():
        if conta and saldo:
            print(f"Você tem {saldo}")
            algo_a_mais()
        elif not conta:
            print("Você precisa de uma conta para verificar seu saldo")
            criar_conta()
        elif not saldo:
            print("Você precisa depositar algo para ver o saldo")
            fazer_deposito()
        
    def seguranca():
        nonlocal autenticado

        if autenticado:
            return True 
        if conta:
            c = input("Conta: ")
            s = input("Senha: ")
        elif not conta:
            print("Voce precisa criar uma conta para fazer essa ação")
            criar_conta()
        if c == conta and s == senha:
            autenticado = True
            return True
        else:
            print("Conta ou senha incorreta")
            return False
    def algo_a_mais():

        print("Gostaria de fazer algo mais?")
        print("Y/N")
        resposta=input()
        if resposta=="y":
            return comeco()
        elif resposta=="n":
            print("Obrigado pela sua companhia")
            return
        else:
            print("Escolha uma das opçoes")
            return algo_a_mais()
    
    comeco()
main()