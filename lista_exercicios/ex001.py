# 1- N primeiros numeros pares

num = int(input('Digite o número máximo: '))

for i in range(0, num,2):
    print(i)
    
# 1.1- Nprimeiros números pares (versão alternativa)

num = int(input('Digite o número máximo: '))

for i in range (0, num):
    if i % 2 == 0:
        print(i)
        
        



