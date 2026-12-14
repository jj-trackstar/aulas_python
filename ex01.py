nome = input('qual o seu nome: ')
idade = int(input('qual a sua idade: '))
altura = float(input('qual sua altura: '))
estudando = bool(int(input('esta estudando python 0 para não 1 para sim: ')))

print(f'nome: {nome}:{type(nome)} idade: {idade}:{type(idade)} altura: {altura}:{type(altura)} python? {estudando}:{type(estudando)}')