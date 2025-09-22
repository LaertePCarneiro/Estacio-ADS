# Exercício 1: Variáveis e Entrada/Saída

# Objetivo
# Introduzir o conceito de variáveis para armazenar dados e como interagir com o usuário para receber e exibir informações.

# 1. Recebendo entrada do usuário
# A função 'input()' é usada para pedir dados do usuário.
# O que o usuário digita é sempre lido como texto (string).

nomeAluno = input("Olá! Qual é o seu nome? ")
cidadeAluno = input("De qual cidade você é? ")

# 2. Armazenando e convertendo dados
# Podemos armazenar o texto em uma variável.
# Se precisamos de números, usamos 'int()' para converter para inteiro ou 'float()' para decimal.

try:

    idadeAluno = int(input("Quantos anos você tem? "))
except ValueError:
    # Tratamento de erro básico caso o usuário não digite um número
    print("Entrada inválida para idade. Usando 0 como padrão.")
    idadeAluno = 0

# 3. Exibindo informações
# A função 'print()' é usada para mostrar mensagens e o conteúdo das variáveis.
# Usamos f-strings (strings formatadas) para combinar texto e variáveis facilmente.

print(f"Que legal, {nomeAluno}! Você tem {idadeAluno} anos.")
print("É um prazer te conhecer!")

profissaoAluno = input("Qual sua profissão? ")
print(f"Ah, então você é de {cidadeAluno} e trabalha como {profissaoAluno}! Que interessante!")




