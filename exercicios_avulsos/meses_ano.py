while True:
    
    op = int(input('Digite o  número correspondente ao mês do ano que deseja selecionar (de 1 á 12): '))
    while ((op < 1) or (op > 12)):
        op = int(input('Opção inválida, selecione outro número: '))
        
    if op == 13:
        break
    
    match op:
        case 1:
            print('janeiro')
        case 2:
            print('fevereiro') 
        case 3:
            print('março')
        case 4:
            print('abril')
        case 5:
            print('maio') 
        case 6:
            print('junho')
        case 7:
            print('julho')
        case 8:
            print('agosto')
        case 9:
            print('setembro')
        case 10:
            print('outubro')
        case 11:
            print('novembro')
        case 12:
            print('dezembro')
            
        case __:
            print('Opção inválida')
            
    print('Opção escolhida: ', op)      
        
