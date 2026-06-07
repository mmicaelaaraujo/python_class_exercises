bois = int(input('Digite a quantidade de bois: '))

contagem = 0

print('----- Cadastro de bois -----')

num = int(input('Digite o número do boi: '))
peso = float(input(f'Digite o peso do boi {num}: '))

maior = peso
menor = peso
boi_mais_gordo = num
boi_mais_magro = num

for i in range(bois - 1):
    num2 = int(input('Digite o número do boi: '))
    peso2 = float(input(f'Digite o peso do boi {num2}: '))

    if peso2 > maior:
        maior = peso2
        boi_mais_gordo = num2
        

    elif peso2 < menor:
        menor = peso2
        boi_mais_magro = num2
     
       

print(f'O boi {boi_mais_gordo} é o mais gordo, pesando {maior}.')
print(f'O boi {boi_mais_magro} é o mais magro, pesando {menor}.')




