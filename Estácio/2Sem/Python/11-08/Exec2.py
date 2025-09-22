#Exercício 2: Operações Aritméticas Básicas

#Objetivo
#Demonstrar como realizar operações matemáticas fundamentais em Python utilizando números fornecidos pelo usuário

#1. Recebendo números do usuário
#Pedimos dois números e os convertemos em tipo float (para aceitar decimais)

try:
    num1 = float(input("Digite o primeiro número: "))
    num2 = float(input("Digite o segundo número: "))

    #2. Realizando operações aritméticas
    #Soma (+), Subtração (-), Multiplicação (*), Divisão (/)

    soma = num1 + num2
    subtracao = num1 - num2
    multiplicacao = num1 * num2
    potencia = num1 ** num2

    #A divisão precisa de um cuidado especial para não dividir por zero.
    if num2 != 0:
        divisao = num1 / num2
        restoDivisao = num1 % num2
        print(f"\nResultados das Operações:")
        print(f"Soma: {num1} + {num2} = {soma}")
        print(f"Subtracao: {num1} - {num2} = {subtracao}")
        print(f"Multiplicacao: {num1} * {num2} = {multiplicacao}")
        print(f"Divisao: {num1} / {num2} = {divisao:.2f}") #Limita a 2 casas decimais
        print(f"Resto da Divisão: {num1} % {num2} = {restoDivisao}")
        print(f"Potência: {num1} ** {num2} = {potencia}")
    else:
        print(f"\nResultados das Operações:")
        print(f"Soma: {num1} + {num2} = {soma}")
        print(f"Subtracao: {num1} - {num2} = {subtracao}")
        print(f"Multiplicacao: {num1} * {num2} = {multiplicacao}")
        print("Não é possível dividir por zero!")

except ValueError:
    print("Entrada inválida. Por favor, digite apenas números.")