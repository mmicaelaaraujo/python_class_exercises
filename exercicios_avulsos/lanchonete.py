while True:
    
    print('Olá, bem-vindo/a a Lanchonete do senhor Juca')
    print('Menu: \n 1- Cachorro Quente \n 2- Bauru Simples \n 3- Bauru c/ovo \n 4- Hamburger \n 5- Cheeseburger \n 6- Refrigerante' '\n 7 - Sair')
    lanche = int(input('Digite o número correspondente ao item que deseja adquirir: '))
    
    
    valorC = 8.10
    valorB = 11.30
    valorBC = 15.30
    valorH = 13.10
    valorCH = 14.30
    valorR = 5.00
    
    
    
    while ((lanche < 1) or (lanche > 6)):
        lanche = int(input('Opção inválida, escolha outro número: '))
        
        if lanche == 7:
            break
        
    match lanche:
        
        case 1:
            print('lanche escolhido:', lanche, '\n valor: ', valorC)
            quantidade = int(input('Escolha a quantidade (limite: 5): '))
            while ((quantidade < 1) or (quantidade > 5)):
                    print('Opção inválida')
            
            if quantidade == 1:
                print('Valor total: ', valorC) 
            
            elif quantidade == 2:
                print('Valor total: ', valorC * 2)
            
            elif quantidade == 3:
                print('Valor total: ', valorC * 3)
                
            elif quantidade == 4:
                print('Valor total: ', valorC * 4)
                
            elif quantidade == 5:
                print('Valor total: ', valorC * 5)
                
            
            
            
        case 2:
                
            print('lanche escolhido:', lanche, '\n valor: ', valorB)
            quantidade = int(input('Escolha a quantidade (limite: 5): '))
            while ((quantidade < 1) or (quantidade > 5)):
                    print('Opção inválida')
            
            if quantidade == 1:
                print('Valor total: ', valorB) 
            
            elif quantidade == 2:
                print('Valor total: ', valorB * 2)
            
            elif quantidade == 3:
                print('Valor total: ', valorB * 3)
                
            elif quantidade == 4:
                print('Valor total: ', valorB * 4)
                
            elif quantidade == 5:
                print('Valor total: ', valorB * 5)
                
        case 3:
            print('lanche escolhido:', lanche, '\n valor: ', valorBC)
            quantidade = int(input('Escolha a quantidade (limite: 5): '))
            while ((quantidade < 1) or (quantidade > 5)):
                    print('Opção inválida')
            
            if quantidade == 1:
                print('Valor total: ', valorBC) 
            
            elif quantidade == 2:
                print('Valor total: ', valorBC * 2)
            
            elif quantidade == 3:
                print('Valor total: ', valorBC * 3)
                
            elif quantidade == 4:
                print('Valor total: ', valorBC * 4)
                
            elif quantidade == 5:
                print('Valor total: ', valorBC * 5)
                
        case 4:
            print('lanche escolhido:', lanche, '\n valor: ', valorH)
            quantidade = int(input('Escolha a quantidade (limite: 5): '))
            while ((quantidade < 1) or (quantidade > 5)):
                    print('Opção inválida')
            
            if quantidade == 1:
                print('Valor total: ', valorH) 
            
            elif quantidade == 2:
                print('Valor total: ', valorH * 2)
            
            elif quantidade == 3:
                print('Valor total: ', valorH * 3)
                
            elif quantidade == 4:
                print('Valor total: ', valorH * 4)
                
            elif quantidade == 5:
                print('Valor total: ', valorH * 5)
                
        case 5:
            print('lanche escolhido:', lanche, '\n valor: ', valorCH)
            quantidade = int(input('Escolha a quantidade (limite: 5): '))
            while ((quantidade < 1) or (quantidade > 5)):
                    print('Opção inválida')
            
            if quantidade == 1:
                print('Valor total: ', valorCH) 
            
            elif quantidade == 2:
                print('Valor total: ', valorCH * 2)
            
            elif quantidade == 3:
                print('Valor total: ', valorCH * 3)
                
            elif quantidade == 4:
                print('Valor total: ', valorCH * 4)
                
            elif quantidade == 5:
                print('Valor total: ', valorCH * 5)
                
        case 6:
            print('lanche escolhido:', lanche, '\n valor: ', valorR)
            quantidade = int(input('Escolha a quantidade (limite: 5): '))
            while ((quantidade < 1) or (quantidade > 5)):
                    print('Opção inválida')
            
            if quantidade == 1:
                print('Valor total: ', valorR) 
            
            elif quantidade == 2:
                print('Valor total: ', valorR * 2)
            
            elif quantidade == 3:
                print('Valor total: ', valorR * 3)
                
            elif quantidade == 4:
                print('Valor total: ', valorR * 4)
                
            elif quantidade == 5:
                print('Valor total: ', valorR * 5)
                
        case _:
            print('Opção inválida')       
        
    print('Resumo do pedido: ', '\n lanche escolhido: ', lanche, '\n Quantidade: ', quantidade, '\n Valor total: ainda não descobri como fazer isso :D ', )
    
    
        
        
    
        
    
        
        
    
    