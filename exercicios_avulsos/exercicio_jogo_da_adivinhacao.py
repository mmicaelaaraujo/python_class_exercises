numero = int(input('Jogador 1, escolha um número de 1 á 10: '))

tentativa = 0

while True:

    escolha = int(input('Jogador 2, digite o número a qual você acha que o jogador 1 escolheu, entre os números de 1 á 10: '))

    tentativa = tentativa + 1
    
    if escolha == numero:
        print(f'Parabéns, o número que o jogador 1 escolheu é o {numero}, e você acertou em {tentativa} tentativas!')

    elif escolha != numero:
        print('Você errou, tente novamente!')
