#------------------------#Exercício 1: ------------------------#
#Programa que cumprimenta o usuário
#Solicite o nome

nome = input("Digite seu nome: ")

#Exibe uma mensagem de boas-vindas
print(f"Olá, {nome}! Seja bem-vindo ao mundo do Python da Estácio SP!")

#------------------------#Exercício 2: ------------------------#

#Calculadora que soma dois números

#Entrada de dados
numero1 = float(input("Digite o primeiro número: "))
numero2 = float(input("Digite o segundo número: "))

#processamento
soma = numero1 + numero2

#Saída
print(f"A soma do {numero1} + {numero2} é igual a {soma}")

#------------------------#Exercício 3: ------------------------#

#Programa que verifica se um número é par ou ímpar

#Entrada
numero = int(input("Digite um número inteiro: "))

#Estrutura condicional
if numero % 2 == 0:
    print(f"O número {numero} é par.")
else:
    print(f"O número {numero} é ímpar.")

#------------------------#Exercício 4: ------------------------#

#Programa que conta de 1 até o número informado

#Entrada
limite = int(input("Digite até qual número deseja contar: "))

#Laço for para contar
for i in range(1, limite+1):
    print(i)

#------------------------#Exercício 5: ------------------------#

#Programa que calcúla a média de 3 notas
notas = []

#Coletando 3 notas
for i in range(3):
    nota = float(input(f"Digite a {i+1}ª nota: "))
    notas.append(nota) #Adiciona na lista

#Calcula a média
media = sum(notas) / len(notas)

#Exibe o resultado
print(f"A média das notas é {media:.2f}")

#Verifica aprovação
if media >= 7:
    print("Aluno aprovado!")
else:
    print("Aluno reprovado!")

#------------------------#Exercício 6: ------------------------#

#Programa que calcula o fatorial de um número usando uma função

#Função que calcula o fatorial
def fatorial(n):
    resultado = 1
    for i in range(1, n+1):
        resultado *= 1
    return resultado

#Entrada
numero = int(input("Digite um número inteiro: "))

#Saída
print(f"O fatorial de {numero} é {fatorial(numero)}")

#------------------------#Exercício 7: ------------------------#

try:
    #Código que pode gerar um erro
    numero = int(input("Digite um número inteiro: "))
    print(f"Você digitou o número {numero}")
except:
    #Código que será execultado se der erro
    print("Você digitou um número inválido!")

#------------------------#Exercício 8: ------------------------#

try:
    numero = int(input("Digite um número inteiro: "))
    resultado = 10/numero
    print(f"O resultado é {resultado}")
except ValueError:
    print("Erro: você não digitou um número válido!")
except ZeroDivisionError:
    print("Erro: não é possível dividir por zero!")

#------------------------#Exercício 9: ------------------------#

try:
    numero = int(input("Digite um número: "))
except ValueError:
    print("Erro: isso não é um número!")
else:
    print(f"Você digitou {numero}, tudo certo!")
finally:
    print("Fim da execução do programa.")

#------------------------#Exercício 10: ------------------------#

try:
    num1 = float(input("Digite o primeiro número: "))
    num2 = float(input("Digite o segundo número: "))
    operacao = input("Digite a operação(+, -, *, /): ")

    if operacao == "+":
        resultado = num1 + num2
    elif operacao == "-":
        resultado = num1 - num2
    elif operacao == "*":
        resultado = num1 * num2
    elif operacao == "/":
        resultado = num1 / num2
    else:
        print("Operação inválida!")
        resultado = None
    
    if resultado is not None:
        print(f"Resultado: {resultado}")
except ValueError:
    print("Erro: vocÊ digitou algo que não é um número!")
except ZeroDivisionError:
    print("Erro: não é possível dividir por zero!")

#------------------------#Exercício 11: ------------------------#

#Solicita ao usuário que insira duas notas inteiras, com tratamento de exceções.
try:
    n1 = int(input("Digite a primeira nota: "))
    n2 = int(input("Digite a segunda nota: "))
    n3 = int(input("Digite a tercerira nota: "))
    media = (n1 + n2 + n3) / 3
    print("A média das três notas é: ", media)
except ValueError:
    print("Erro: é necessário digitar apenas números inteiros.")
#Variação: Solicitar mais de dois números, aplicar o mesmo princípio, try-except

print("------------------------------------------------")

#------------------------#Exercício 12: ------------------------#

#Solicite ao usuário um número inteiro, com tratamento de exceções

try:
    number = int(input("Digite um número inteiro: "))
    if number % 2 == 0:
        print("O número", number, "é Pár.")
    else:
        print("O número", number, "é Ímpar.")
except ValueError:
    print("Erro: digite apenas números inteiros.")

#Variação: Receber lista de números, aplicar try-except para cada entrada

print("------------------------------------------------")

#------------------------#Exercício 13: ------------------------#

#Solicite as três notas do aluno, tratando exceções para garantir entrada correta

try:
    numero_1 = float(input("Digite a primeira nota: "))
    numero_2 = float(input("Digite a segunda nota: "))
    numero_3 = float(input("Digite a terceira nota: "))

    mediaNotas = (numero_1 + numero_2 + numero_3) / 3

    print("A média das notas é: {:.2f}".format(mediaNotas))
except ValueError:
    print("Erro: as notas devem ser números, utilize ponto para decimais.")

#Variação: Perguntar número de notas e usar Loop, sempre com tratamento de exceções

print("------------------------------------------------")

#------------------------#Exercício 14: ------------------------#

#Solicite a entrada de dois números inteiros, tratando possíveis erros de digitação

try:
    a = int(input("Digite o primeiro número inteiro: "))
    b = int(input("Digite o segundo número inteiro: "))

    if a > b:
        print("O maior número é: ", a)
    elif b > a:
        print("O maior número é: ", b)
    else:
        print("Os dois números são iguais.")
except ValueError:
    print("Erro: digite apenas números inteiros.")

#Variação: solicitar mais de dois números, usar Lista e função max() com tratamento

print("------------------------------------------------")

#------------------------#Exercício 15: ------------------------#

#Solicite ao usuário uma frase, usando try para capturar exceções inesperadas

try:
    frase = input("Digite uma frase: ")
    qpalavras = len(frase.split())

    print("A frase digitada possui ", qpalavras, "palavras.")

except Exception as e:
    print("Ocorreu um erro inesperado: ", e)

#Variação: contar caracteres sem espaços ou exibir cada palavra em nova Linha

print("------------------------------------------------")

#------------------------#Exercício 16: ------------------------#

#Solicite entrada de número inteiro para gerar tabuada, trata exceções de digitação

try:
    tabuada = int(input("Digite um número inteiro para ver sua tabuada: "))

    for i in range(1, 11):
        resultado = tabuada * i
        print(f"{tabuada} x {i} = {resultado}")
except ValueError:
    print("Erro: digite apenas números inteiros.")

#Variação: permitir escolher início e fim da tabuada, ambos dentro do bloco try-except

print("------------------------------------------------")

#------------------------#Exercício 16 Fim ------------------------#