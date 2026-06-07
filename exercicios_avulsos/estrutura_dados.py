print('Olá', end=' ')
print('mundo!')

print('Olá', 'mundo!', sep= '.')

nome = 'micaela'
idade = 23

print('Olá, {}! Você tem {} anos. '.format(nome, idade))

print(f'Olá, {nome}! Você tem {idade} anos')

print('Olá, %s! Você tem %d anos.' % (nome, idade))

print(f'Olá, {nome}! Você tem {idade} anos.', end= ' ' '\n')
print('É um prazer te conhecer!')

numero = 3.14159265359
print('O numero é {:.10f}'.format(numero))


print(F'{numero}')
print(f'O numero é {numero:.2f}')

print(f'O numero é {numero:.4f}')



frutas = ['banana', 'maçã', 'uva', 'morango']

print(frutas)

frutas.insert(1, 'caqui')
print(frutas)

frutas.sort()
print(frutas)

frutas.reverse()
print(frutas)

print(frutas[0])
print(frutas[3])

print('banana' in frutas)
print(frutas.count('banana'))

print(frutas.index('caqui'))


estados = ('SP', 'RJ', 'MG', 'PA', 'RS')
print(estados)

estados.count('SP')

conjunto = {1,2,3,4,5,6,7,8,9}

print(conjunto)

for elemento in conjunto:
    print(elemento)
    
conjunto.add(10)
print(conjunto)

conjunto.remove(10)
print(conjunto)

conjunto2 = (1,2,4,8,16,32)

conjunto.union(conjunto2)

conjunto.intersection(conjunto2)

pessoa = {
    'nome': 'Carlos',
    'idade': 30
}

print(pessoa)

for nome, idade in pessoa.items():
    print(nome, idade)
    
pessoa.keys()
print(pessoa)


matriz = [
    [1,2,3],
    [4,5,6]
]

print(matriz)






    