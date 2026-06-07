# 7- Algoritmo controle de qualidade

print('------- Cadastro de Peças -------')

op = int(input('Digite 1 para iniciar ou 0 para sair: '))

while True:
    
    if op == 0:
        print('Cadastro finalizado.')
        break
    
    num_peca = int(input('Informe o número da peça: '))
    op2 = input('A peça está aprovada ou reprovada? ')
    
    if op2.lower() == 'Aprovada'.lower():
        print(f'Peça {num_peca} aprovada!')
        
    elif op2.lower() == 'Reprovada'.lower():
        print(f'Peça {num_peca} reprovada!')
        
    
    op3 = input('Deseja continuar o cadastro das peças? Digite sim para continuar ou não para sair: ')

    if op3.lower() == 'não'.lower():
     print('Cadastro finalizado.')
    break




