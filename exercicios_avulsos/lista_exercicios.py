while True:
    
    agenda = []
    contato = {'Nome', 'Email', 'Telefone'}
    
    
    print('bem-vindo/ a agenda')
    print('menu: \n 1- inserir contato \n 2- buscar contato \n 3- editar contato \n 4- remover contato \n 5- exibir todos os contatos \n 0- sair ')
    
    op = int(input('digite o número da ação que deseja executar: '))
    
    if op == 0:
        print('você foi deslogado.')
        break
    
    
    if op == 1:
            print('1- inserir contato')
            nome = input('digite o nome do contato: ')
            email = input('digite o email do contato: ')
            telefone = input('digite o telefone do contato: ')
        
            contato = {'Nome': nome, 'Email': email, 'Telefone': telefone}
        
            agenda.append(contato)
            
            print(agenda)
            
            
    elif op == 2:
            print('2- buscar contato')
            busca = input('digite o nome do usuário: ')
            
            if busca.lower() == contato[nome].lower():
                print('dados encontrados: ', contato) 
                
                
    elif op == 3:
        print('3- editar contato')
        alteracao = input('o que deseja alterar? digite nome, email ou telefone: ')
        
        if alteracao == 'nome':
            alterar_nome = input('digite o novo nome: ')
            
            contato['Nome'] = alterar_nome
            
            print(agenda)

        elif alteracao == 'email':
            alterar_email = input('digite o novo email: ')
            
            contato['Email'] = alterar_email
            
            print(agenda)
            
        elif alteracao == 'telefone':
            alterar_tel = input('digite o novo telefone: ')
            
            contato['Telefone'] = alterar_tel
            
            print(agenda)
            
        else:
            print('opção inválida')
            
            
    elif op == 4:
        print('4- remover contato')
        remover_contato = input('Digite o nome do contato: ')
        
        if remover_contato.lower() == contato['Nome'].lower():
            agenda.remove(contato)
            print('este contato foi removido com sucesso!')
            
    elif op == 5:
        print('5- exibir todos os contatos')
        
        for contato in agenda:
            print(agenda)
            
                           
                
                
    



    
    

               
    


