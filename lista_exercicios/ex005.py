# 5- Media

N = int(input('Digite o número máximo: '))

soma = 0

for i in range(N):
    num = float(input(f'Digite o {i + 1}º número: '))
    soma = soma + num
    
media = soma /N

print(f'A média entre os números é {media}!')