# Algoritmo
agenda = []

while True:
    
    
    print('Bem-vindo/a ao sistema de coleta de dados!')
    
    nome = input('Digite seu nome: ')
    telefone = input('Digite seu número de telefone: ')
    email = input('Digite seu email: ')
    
    pessoa = ['Nome; ', nome, 'Telefone: ', telefone, 'Email: ', email]
    
   
    agenda.append(pessoa)
    
    pessoa = {'Nome ': nome, 'Telefone': telefone, 'Email': email}
   
    print(agenda)
    
    op = input('Deseja realizar mais algum cadastro? Digite sua resposta (sim ou  não): ')
    
   
    
    if op == 'não':
        print('Processo de cadastro encerrado')
        break
    
    
else:
print('opção inválida')
    
        
    
    
    
    
    
    

    


