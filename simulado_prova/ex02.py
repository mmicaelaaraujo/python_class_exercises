R = 'S'

while R == 'S':
    
    X = int(input('Base: '))
    pot = 1
    Y = int(input('Expoente: '))
    
    for i in range(1, Y + 1):
        pot = pot * X
            
    print(f'{X}, elevado a {Y} = {pot}')
    
    R = input('Continua? (S/N) ')
    
    
    
