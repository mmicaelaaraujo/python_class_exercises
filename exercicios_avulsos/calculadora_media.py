while True:
    print("Olá, bem-vindo/a a calculadora de média")
    print(" 1 - Calcular Média, \n 2 - Sair")
    op = int(input("Escolha a opção que deseja executar: "))
    
    if op == 2:
        break
    
    N1 = int(input("Insira o primeiro número: "))
    N2 = int(input("Insira o segundo número: "))

    R = (N1 + N2) / 2
    
    print("O resultado é: ", R)

    if R >=6:
        print("Aprovado!")
    elif R < 6 and R >= 0:
        print("Reprovado!")
        

    