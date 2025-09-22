#=============================================================
#Arquivo: exercicios_universidade_tudojunto.py
#Conteúdo: 8 exercícios de Python (básico => intermediário)
#Observações:
# - Identificadores sem snake_case (tudojunto), conforme solicitado
# - Uso de notasalunos em listas de notas
# - Uso de maxtentativas em entradas críticas
# - Remoção de pontuação com translate (corrigido)
#=============================================================

import string

#----------------------------
#Funções auxiliares didáticas
#----------------------------

def lerinteiro(mensagem, maxtentativas=3):
    """Lê um inteiro com tratamento de erro e limite de tentativas."""
    tentativas = 0

    while tentativas < maxtentativas:
        valor = input(mensagem).strip()

        try:
            return int(valor)
        except ValueError:
            tentativas += 1
            print(f"Entrada inválida. Digite um número inteiro. Tentativa {tentativas}/{maxtentativas}.")
    
    print("Número máximo de tentativas atingido.")
    return None

def lervalorfloat(mensagem, maxtentativas=3):
    """Lê um float com tratamento de erro e limite de tentativas"""
    tentativas = 0

    while tentativas < maxtentativas:
        valor = input(mensagem).strip.replace(",", ".")

        try:
            return float(valor)
        except ValueError:
            tentativas += 1
            print(f"Entrada inválida. Digite um número. Tentativa {tentativas}/{maxtentativas}.")
    
    print("Número máximo de tentativas atingido.")
    return None

def removerpontuacao(texto):
    """Remove pontuações comuns de texto usando translate, cobrindo ASCII e sinais típicos em PT-BR."""
    #string.punctuation cobre: !"#$%&'()*+,-./:;<=>?@[\]^_`{|}~
    #Acrescentamos sinais de aspas tipográficas, travessões e reticências

    adicionais = """´`^~"'“”‘’«»-..."""
    caracteresremover = string.punctuation + adicionais
    tabela = str.maketrans("", "", caracteresremover)
    return texto.translate(tabela)

def pausar():
    input("Pressione Enter para continuar...")

    #----------------------------
    #Exercício 1: soma e média
    #----------------------------

def exercicio1():
    print("Exercício 1: soma e média de inteiros até digitar fim")
    print("-" * 60)
    print("Digite inteiros. Para encerrar, digite fim.")

    soma = 0
    quantidade = 0

    while True:
        valor = input("Número (ou fim): ").strip().lower()
        if valor == "fim":
            break

        try:
            numero = int(valor)
            soma += numero
            quantidade += 1
        except ValueError:
            print("Valor inválido. Tente novamente.")
        
    if quantidade > 0:
        media = soma / quantidade
        print(f"Quantidade; {quantidade}, Soma: {soma}, Média: {media:.2f}")
    else:
        print("Nenhum número válido foi informado.")

#----------------------------
#Exercício 2: validação de senha com maxtentativas
#----------------------------

def exercicio2():
    print("Exercício 2: validação de senha com maxtentativas")
    print("-" * 60)

    senhaesperada = "python123"
    maxtentativas = 3
    tentativa = 0

    while tentativa < maxtentativas:
        senha = input("Digite a senha: ")

        if senha == senhaesperada:
            print("Acesso liberado.")
            return
        tentativa += 1
        print(f"Senha incorreta. Tentativa {tentativa}/{maxtentativas}.")
    
    print("Acesso bloqueado por tentativas excedidas.")

#----------------------------
#Exercício 3: cadastro e análise de notasalunos
#----------------------------

def exercicio3():
    print("Exercício 3: cadastro de alunos e análise de notas")
    print("-" * 60)

    notasalunos = []

    while True:
        nomealuno = input("Nome do aluno (ou fim): ").strip()

        if nomealuno.lower() == "fim":
            break
        nota = lervalorfloat("Nota do aluno: ")

        if nota is  None:
            print("Não foi possível ler a nota. Pulando este aluno.")
            continue

        notasalunos.append((nomealuno, nota))

    if notasalunos:
        notas = [n for _, n in notasalunos]
        media = sum(notas) / len(notas)
        maior = max(notas)
        menor = min(notas)

        print(f"Total alunos: {len(notas)}")
        print(f"Média: {media:.2f} | Maior: {maior:.2f} | Menor: {menor:.2f}")
        print("Aprovados (notas >= 6.0)")

        for nome, n in notasalunos:
            if n >= 6.0:
                print(f"- {nome}: {n:.2f}")
    else:
        print("Nenhum cadastro realizado.")

#----------------------------
#Exercício 4: contagem de palavras removendo pontuação (corrigido)
#----------------------------

def exercicio4():
    print("Exercício 4: contagem de palavras sem pontuação")
    print("-" * 60)

    frase = input("Digite um texto: ")
    fraselimpa = removerpontuacao(frase).lower()
    palavras = [p for p in fraselimpa.split() if p]
    contagem = {}

    for p in palavras:
        contagem[p] = contagem.get(p, 0) + 1
    
    print(f"Total de palavras: {len(palavras)}")
    print("Frequências: ")

    for termo, qtd in sorted(contagem.items(), key=lambda x: (-x[1], x[0])):
        print(f"- {termo}: {qtd}")

#----------------------------
#Exercício 5: conversor de temperatura
#----------------------------

def exercicio5():
    print("Exercício 5: conversor de temperatura (C <=> F)")
    print("-" * 60)
    print("1) Celius para Fahrenheit")
    print("2) Fahrenheit para Celcius")

    opcao = input("Escolha 1 ou 2: ").strip()

    if opcao == '1':
        c = lervalorfloat("Informe Celcius: ")

        if c is None:
            print("Entrada inválida.")
            return
        
        f = c * 9 / 5 + 32
        print(f"{c:.2f} C equivalem a {f:.2f} F")
    elif opcao == "2":
        
        f = lervalorfloat("Informe Fahrenheit: ")
        
        if f is None:
            print("Entrada inválida.")
            return
        
        c = (f - 32) * 5 / 9
        print(f"{f:.2f} F equivalem a {c:.2f} C")
    else:
        print("Opção inválida.")

#----------------------------
#Exercício 6: verificador de número primo
#----------------------------

def exercicio6():
    print("Exercício 6: verificação de número primo")
    print("-" * 60)

    n = lerinteiro("Digite um inteiro positivo: ")

    if n is None:
        return
    
    if n < 2:
        print(f"{n} não é primo.")
        return
    
    primo = True
    i = 2

    while i * i <= n:
        if n % i == 0:
            primo = False
            break
        i += 1
    
    if primo:
        print(f"{n} é primo.")
    else:
        print(f"{n} não é primo.")

#----------------------------
#Exercício 7: sequência de Fibonacci
#----------------------------

def exercicio7():
    print("Exercício 7: sequência de Fibonacci")
    print("-" * 60)

    termos = lerinteiro("Quantos termos deseja gerar? ")

    if termos is None:
        return
    
    if termos <= 0:
        print("Informe um inteiro positivo.")
        return
    
    a = 0
    b = 1
    sequencia = []

    for _ in range(termos):
        sequencia.append(a)
        a, b = b, a + b
    
    print("Sequência:", ", ".join(str(x) for x in sequencia))

#----------------------------
#Exercício 8: simulador de caixa com notas
#----------------------------

def exercicio8():
    print("Exercício 8: simulador de caixa (cedulagem)")
    print("-" * 60)

    valor = lerinteiro("Informe o valor inteiro a sacar: ")

    if valor is None:
        return
    
    if valor < 0:
        print("Valor deve ser positivo.")
        return
    
    cedular = [200, 100, 50, 20, 10, 5, 2]
    restante = valor
    resultado = []

    for c in cedular:
        qtd = restante // c

        if qtd > 0:
            resultado.append((c, qtd))
            restante = restante % c
    
    if restante != 0:
        print("Não é possível sacar exatamente esse valor com as células disponíveis.")
    else:
        print(f"Saque de {valor}: ")

        for c, q in resultado:
            print(f"- {q} cédula(s) de {c}")

#----------------------------
#Menu principal
#----------------------------

def menu():

    opcoes = {
        "1": ("Soma e média de inteiros", exercicio1),
        "2": ("Validação de senha com maxtentativas", exercicio2),
        "3": ("Cadastro e análise de notasalunos", exercicio3),
        "4": ("Contagem de palavras sem pontuação", exercicio4),
        "5": ("Conversor de temperatura", exercicio5),
        "6": ("Verificador de número primo", exercicio6),
        "7": ("Sequência de Fibonacci", exercicio7),
        "8": ("Simulador de caixa com notas", exercicio8),
        "9": ("Sair", None)
     }
    
    while True:
        print("=" * 60)
        print("Menu de exercícios (tudojunto)".center(60))
        print("=" * 60)

        for k in sorted(opcoes.keys(), key=lambda x: int(x)):
            print(f"{k}) {opcoes[k][0]}")
        
        escolha = input("Escolha uma opção: ").strip()

        if escolha == "9":
            print("Encerrando. Até demais!")
            break

        if escolha in opcoes:
            print("-" * 60)

            try:
                opcoes[escolha][1]()
            except Exception as e:
                print(f"Ocorreu um erro inesperado: {e}")
            
            print("-" * 60)
            pausar()
        else:
            print("Opção inválida. Tente novamente.")

#Execução direta
menu()