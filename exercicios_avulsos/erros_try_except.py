numero = 0

while numero < 1 or numero > 10:
    try:
        numero = int(input('Jogador 1, escolha um número de 1 á 10: '))
    except ValueError:
        print('Letras não são permitidas, digite apenas números.')
        continue
    
    if numero < 1 or numero > 10:
        print('Número inválido, digite outro número entre 1 e 10: ')
        
tentativa = 0

while True:
    
    try:
        escolha = int(input('Jogador 2, digite o número a qual você acha que o jogador 1 escolheu, entre os números de 1 á 10: '))
    except ValueError:
        print('Letras não são permitidas, digite apenas números.')
        continue
    
    if escolha < 1 or escolha >10:
        
        print('Você errou, tente novamente!')
        continue
    
    tentativa = tentativa + 1
    
    if escolha == numero: 
        print(f'Parabéns, o número que o jogador 1 escolheu é o {numero}, e você acertou em {tentativa} tentativas!')
        break
    
    elif escolha < numero:
        print('O número é maior que esse!')
    else:
        print('O número é menor que esse!')
        
        
    
    
    
