#Exercício 3: Condicional Simples

#Objetivo:
#Ensinar como usar a estrutura condicional 'if', 'elif', e 'else'
#para tomar decisões no código com base em uma condição.

#1. Recebendo um número de usuário
#Pedimos um número e o convertemos paras float para permitir decimais.

try:
    numero = float(input("Digite um número: "))

    #2. Verificando condição
    #Usamos 'if' para a primeira condição.
    #'elif' (else if) para uma condição alternativa se a primeira for falsa.
    #'else' para o caso em que nenhuma das condições anteriores é verdadeira.

    if numero > 0:
        print(f"O número {numero} é positivo.")
    elif numero < 0:
        print(f"O número {numero} é negativo.")
    else:
        print(f"O número {numero} é zero.")

except ValueError:
    print("Entrada inválida. Por favor, digite um número válido.")

