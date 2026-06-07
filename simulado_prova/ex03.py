N = float(input('Digite um valor: '))

S = 0
C= 0
num = 0

while C < N and num != 999:
    
    num = float(input(f'Digite o {C + 1}º valor (ou 999 para sair): '))
    
    if num == 999:
        break
    
    elif num != 999:
        S = S + num
        C = C + 1
        
if C > 0:
    media = S / C
    print(f'A média aritmética é {media}')
    
else:
    print('Finalizado.')
        
    
    
    
    
    
    
    
    
    