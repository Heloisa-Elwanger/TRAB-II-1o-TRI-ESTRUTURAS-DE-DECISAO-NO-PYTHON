# Exercício 01
num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

if num1 > num2:
    print(f"O maior número é {num1}")
else:
    print(f"O maior número é {num2}")

# Exercício 02
num = float(input("Digite um número: "))

if num >= 0:
    print("O número é positivo.")
else:
    print("O número é negativo.")

# Exercício 03
sexo = input("Digite o sexo (F/M): ").upper()

if sexo == "F":
    print("Feminino")
elif sexo == "M":
    print("Masculino")
else:
    print("Sexo Inválido")

# Exercício 04
letra = input("Digite uma letra: ").lower()

if letra in "aeiou":
    print("Vogal")
elif letra.isalpha():
    print("Consoante")
else:
    print("Caracter inválido")

# Exercício 05
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))

media = (nota1 + nota2) / 2

if media == 10:
    print("Aprovado com Distinção")
elif media >= 7:
    print("Aprovado")
else:
    print("Reprovado")

# Exercício 06
produto1 = float(input("Digite o preço do primeiro produto: "))
produto2 = float(input("Digite o preço do segundo produto: "))
produto3 = float(input("Digite o preço do terceiro produto: "))

menor_preco = min(produto1, produto2, produto3)

if menor_preco == produto1:
    print("Compre o primeiro produto.")
elif menor_preco == produto2:
    print("Compre o segundo produto.")
else:
    print("Compre o terceiro produto.")

# Exercício 07
turno = input("Em que turno você estuda? (M - Matutino, V - Vespertino, N - Noturno): ").upper()

if turno == "M":
    print("Bom Dia!")
elif turno == "V":
    print("Boa Tarde!")
elif turno == "N":
    print("Boa Noite!")
else:
    print("Valor Inválido!")

# Exercício 08
salario = float(input("Digite o salário do colaborador: R$ "))

if salario <= 280:
    aumento = salario * 0.20
    percentual = 20
elif salario <= 700:
    aumento = salario * 0.15
    percentual = 15
elif salario <= 1500:
    aumento = salario * 0.10
    percentual = 10
else:
    aumento = salario * 0.05
    percentual = 5

novo_salario = salario + aumento

print(f"Salário antes do reajuste: R$ {salario:.2f}")
print(f"Percentual de aumento: {percentual}%")
print(f"Valor do aumento: R$ {aumento:.2f}")
print(f"Novo salário: R$ {novo_salario:.2f}")

# Exercício 09
dia = int(input("Digite um número entre 1 e 7: "))

if dia == 1:
    print("Domingo")
elif dia == 2:
    print("Segunda-feira")
elif dia == 3:
    print("Terça-feira")
elif dia == 4:
    print("Quarta-feira")
elif dia == 5:
    print("Quinta-feira")
elif dia == 6:
    print("Sexta-feira")
elif dia == 7:
    print("Sábado")
else:
    print("Valor inválido")

# Exercício 10
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))

media = (nota1 + nota2) / 2

if 9 <= media <= 10:
    conceito = "A"
    situacao = "APROVADO"
elif 7.5 <= media < 9:
    conceito = "B"
    situacao = "APROVADO"
elif 6 <= media < 7.5:
    conceito = "C"
    situacao = "APROVADO"
elif 4 <= media < 6:
    conceito = "D"
    situacao = "REPROVADO"
else:
    conceito = "E"
    situacao = "REPROVADO"

print(f"Notas: {nota1}, {nota2}")
print(f"Média: {media:.2f}")
print(f"Conceito: {conceito}")
print(f"Situação: {situacao}")

# Exercício 11
import math

a = float(input("Digite o valor de a: "))
if a == 0:
    print("Não é uma equação do segundo grau.")
else:
    b = float(input("Digite o valor de b: "))
    c = float(input("Digite o valor de c: "))

    delta = b**2 - 4*a*c

    if delta < 0:
        print("A equação não possui raízes reais.")
    elif delta == 0:
        raiz = -b / (2*a)
        print(f"A equação possui uma raiz real: {raiz:.2f}")
    else:
        raiz1 = (-b + math.sqrt(delta)) / (2*a)
        raiz2 = (-b - math.sqrt(delta)) / (2*a)
        print(f"A equação possui duas raízes reais: {raiz1:.2f} e {raiz2:.2f}")

# Exercício 12
perguntas = [
    "Telefonou para a vítima?",
    "Esteve no local do crime?",
    "Mora perto da vítima?",
    "Devia para a vítima?",
    "Já trabalhou com a vítima?"
]

respostas = 0

# Perguntando para o usuário
for pergunta in perguntas:
    resposta = input(pergunta + " (S/N): ").upper()
    if resposta == "S":
        respostas += 1

# Classificação final
if respostas == 2:
    print("Classificação: Suspeita")
elif 3 <= respostas <= 4:
    print("Classificação: Cúmplice")
elif respostas == 5:
    print("Classificação: Assassino")
else:
    print("Classificação: Inocente")