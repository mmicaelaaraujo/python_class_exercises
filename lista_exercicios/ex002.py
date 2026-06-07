# 2- Maior entre os N números lidos

N = int(input('Digite o número máximo: '))

num = float(input('Digite o 1º número: '))

maior = num

for i in range(N - 1):
    num2 = float(input(f'Digite o {i + 2}º número: '))
    if num2 > maior:
        maior = num2
        
print(f'O maior número digitado é {maior}')