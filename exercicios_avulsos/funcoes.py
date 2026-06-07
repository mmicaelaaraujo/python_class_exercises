def somar(n1, n2):
    result_soma = n1 + n2
    return result_soma

def subtrair(n1, n2):
    result_sub = n1 - n2
    return result_sub

def dividir(n1, n2):
    result_div = n1 / n2
    return result_div

def multiplicar(n1, n2):
    result_mult = n1 * n2
    return result_mult

print('----- calculadora -----')

print('menu: \n 1- somar \n 2- subtrair \n 3- dividir \n 4- multiplicar \n 5- sair')

while True:
    
    op = int(input('Digite o número que corresponde ao cálculo que deseja realizar: '))
    
    if op in [1,2,3,4]:
        n1 = float(input('Digite o primeiro número: '))
        n2 = float(input('Digite o segundo número: '))
        
    if op == 1:
        
        total = somar(n1, n2)
        print(total)  
    
    elif op == 2:
        
        total = subtrair(n1, n2)
        print(total) 
        
    elif op == 3:
        
        if n2 == 0:
            print('Não é possivel dividir por 0.')
        else:
            total = dividir(n1, n2)
            print(total) 
        
    elif op == 4:
        
        total = multiplicar(n1, n2)
        print(total) 
        
    elif op == 5:
        break
        