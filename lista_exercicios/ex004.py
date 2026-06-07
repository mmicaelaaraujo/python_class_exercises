# 4- Soma dos números

N = int(input('Digite o número máximo: '))

soma = 0

num = float(input('Digite o 1º número: '))

for i in range(N - 1):
    num = float(input(f'Digite o {i + 2}º número: '))
    soma = soma + num
     
print(f'A soma entre os  números digitado é {soma}')