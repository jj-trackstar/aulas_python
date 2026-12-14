nome = input('qual o seu nome? ')
idade = int (input('qual a sua idade? '))
estudando = bool(int(input("Está estudando Python? Digite 1 para sim ou 0 para não: ")))

print(f'Seu nome é: {nome}::{type(nome)}')
print(f'Sua idade é: {idade}::{type(idade)}')
print(estudando)