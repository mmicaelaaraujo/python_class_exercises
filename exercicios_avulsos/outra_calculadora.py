while True:
    print('Olá, bem-vindo/a a calculadora.')
    print(" 1 - Somar, \n 2 - Subtrair, \n 3 - Multiplicar, \n 4 - Dividir, \n 5 - Média, \n 6 - Sair.")
    op = int(input("Digite o número que corresponde ao cálculo que deseja realizar: "))
    while ((op < 1) or (op > 5)):
        op = int(input("Opção inválida, insira outro número: "))
                
    if op == 6:
        break
        
    
    N1 = float(input("Insira o primeiro número: "))
    N2 = float(input("Insira o segundo número: "))
    while (N2 <= 0):
            N2 = float(input("Opção inválida, insira outro número: "))
            
    if op == 1:
        R = N1 + N2
    elif op == 2:
        R = N1 - N2
    elif op == 3:
         R = N1 * N2
    elif op == 4:
         R = N1 / N2
    elif op == 5:
        R = (N1 + N2) /2
        
    else:
        print("Opção Inválida, tente novamente!")
    
    print("O resultado é: ", R)

    

