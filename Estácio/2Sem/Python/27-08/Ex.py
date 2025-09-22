#27/08/25
#Exercícios de Python (Básico ao Intermediário)
#Organização: funções, condicionais, repetição, vetores (3 exercícios cada)
#Diretrizes aplicadas:
# - Tratamento de exceções com try-except em todas as atividades
# - Material: menu principal inicia automaticamente

#=========================
#Seção: funções (3 exercícios)
#=========================

def funcoesconceito1():

    #IMC: demonstra função interna e retorno de valor

    try:
        print("\n[Funções 1] Cálculo de IMC")
        altura = float(input("Altura em metros (ex.: 1.75):").strip().replace(",", "."))
        peso = float(input("Peso em kg (ex.: 70):").strip().replace(",", "."))

        if altura <= 0 or peso <= 0:
            print("Valores devem ser positivos.")
        
        #Função interna de cálculo
        def calcularimc(peso_valor, altura_valor):
            return peso_valor / (altura_valor ** 2)
        
        imc = calcularimc(peso, altura)

        #Classificação simples
        if imc < 18.5:
            classe = "Abaixo do peso"
        elif imc < 25:
            classe = "Peso normal"
        elif imc < 30:
            classe = "Sobrepeso"
        else:
            classe = "Obesidade"

        print(f"IMC: {imc:.2f} | Classificacao: {classe}")
    
    except ValueError:
        print("Entrada inválida. Use números (pode usar vírgula ou ponto).")
    except Exception as erro:
        print(f"Erro inesperado: {erro}")

def funcoesconceito2():

    #Conversor de temperaturas: Celcius para Fahrenheit e Kelvin

    try:
        print("\n[Funções 2] Conversor de Temperaturas (Celcius > Fahrenheit e Kelvin   )")
        celcius = float(input("Informe a temperatura em celcius: ").strip().replace(",", "."))

        def cparaF(c): return (c * 9/5) + 32
        def cparaK(c): return c + 273.15

        print(f"Fahrenheit: {cparaF(celcius):.2f} | Kelvin: {cparaK(celcius):.2f}")
    except ValueError:
        print("Entrada inválida. Digite um número real.")
    except Exception as erro:
        print(f"Erro inesperado: {erro}")

def funcoesconceito3():

    #Mini calculadora com função única para operar

    try:
        print("\n[Funções 3] Mini calculadora (+, -, *, /)")
        a = float(input("Primeiro número: ").strip().replace(",", "."))
        b = float(input("Segundo número: ").strip().replace(",", "."))
        op = input("Operação (+, -, *, /): ").strip()

        def operar(x, y, operacao):
            if operacao == "+":
                return x + y
            if operacao == "-":
                return x - y
            if operacao == "*":
                return x * y
            if operacao == "/":
                if y == 0:
                    raise ZeroDivisionError("Divisão por zero não permitida.")
                return x / y
            raise ValueError("Operação desconhecida.")
        
        resultado = operar(a, b, op)
        print(f"Resultado: {resultado}")
    except ZeroDivisionError as z:
        print(f"Erro: {z}")
    except ValueError as v:
        print(f"Erro: {v}")
    except Exception as erro:
        print(f"Erro inesperado: {erro}")

#=========================
#Seção: condicionais (3 exercícios)
#=========================

def condicionaisconceito1():

    #Classificação por faixa etária

    try:
        print("\n[Condicionais 1] Classificação por Idade")
        idade = int(input("Informe a idade: ").strip())

        if idade < 0:
            print("Idade não pode ser negativa.")
        elif idade < 12:
            print("Criança")
        elif idade < 18:
            print("Adolescente")
        elif idade < 60:
            print("Adulto")
        else:
            print("Idoso")
    except ValueError:
        print("Entrada inválida. Digite um número inteiro.")
    except Exception as erro:
        print(f"Erro inesperado: {erro}")

def condicionaisconceito2():

    #Multa de velocidade simples

    try:
        print("\n[Condicionais 2] Verificador de Velocidade")
        limite = float(input("Limite da via (km/h): ").strip().replace(",", "."))
        medida = float(input("Velocidade medida (km/h): ").strip().replace(",", "."))

        if limite <= 0 or medida < 0:
            print("Valores inválidos.")
            return
        if medida <= limite:
            print("Dentro do limite. Sem multa.")
        elif medida <= limite * 1.2:
            print("Infração média.")
        elif medida <= limite * 1.5:
            print("Infração grave.")
        else:
            print("Infração gravíssima.")
    
    except ValueError:
        print("Entrada inválida. Use números.")
    except Exception as erro:
        print(f"Erro inesperado: {erro}")

def condicionaisconceito3():

    #Classificador de triângulos

    try:
        print("\n[Condicionais 3] Classificador de Triângulos")
        a = float(input("Lado A: ").strip().replace(",", "."))
        b = float(input("Lado B: ").strip().replace(",", "."))
        c = float(input("Lado C: ").strip().replace(",", "."))

        #Verifica a desigualdade triangular

        if a + b <= c or a + c <= b or b + c <= a:
            print("Não forma triângulo.")
            return
        if a == b == c:
            tipo = "Equilátero"
        elif a == b or a == c or b == c:
            tipo = "Isósceles"
        else:
            tipo = "Escaleno"
        print(f"Forma triângulo {tipo}.")

    except ValueError:
        print("Entrada inválida. Use números.")
    except Exception as erro:
        print(f"Erro inesperado: {erro}")

#=========================
#Seção: repetição (3 exercícios)
#=========================

def repeticaoconceito1():

    #Soma de 1 até n(Laço 'for')

    try:
        print("\n[Repetição 1] Soma de 1 até n")
        n = int(input("Informe n(inteiro positivo): ").strip())

        if n < 1:
            print("n deve ser >= 1.")
            return
        
        soma = 0

        for i in range(1, n + 1):
            soma += i
            print(f"Soma de 1 até {n} = {soma}")
    except ValueError:
        print("Entrada inválida. Digite um número inteiro.")
    except Exception as erro:
        print(f"Erro inesperado: {erro}")

def repeticaoconceito2():

    #Tabuada simples (Laço 'while')

    try:
        print("\n[Repetição 2] Tabuada")
        base = int(input("Número base: ").strip())

        i = 1

        while i <= 10:
            print(f"{base} x {i} = {base * i}")
            i += 1
    except ValueError:
        print("Entrada inválida. Digite um número inteiro.")
    except Exception as erro:
        print(f"Erro inesperado: {erro}")

def repeticaoconceito3():

    #Tentativa de senha com até 3 chances

    try:
        print("\n[Repetição 3] Validação de Senha (3 tentativas)")
        senhaCorreta = "python123"
        tentativas = 3

        while tentativas > 0:
            tentativa = input("Digite a senha: ").strip()

            if tentativa == senhaCorreta:
                print("Acesso permitido.")
                return
            
            tentativas -= 1
            print(f"Senha incorreta. Restam {tentativas} tentativa(s).")        
        print("Senha bloqueada.")  
    except Exception as erro:
        print(f"Erro inesperado: {erro}")

#=========================
#Seção: vetores (listas) (3 exercícios)
#=========================

def vetoresconceitos1():
    
    #Cadastro de notasalunos e estatísticas básicas

    try:
        print("\n[Vetores 1] Cadastro notasalunos (média, maior, menor)")
        qtd = int(input("Quantidade de alunos: ").strip())

        if qtd <= 0:
            print("Quantidade deve ser positiva.")
            return
        
        notasalunos = []

        for i in range(qtd):
            nota = float(input(f"Nota do aluno {i + 1}: ").strip().replace(",", "."))
            if nota < 0 or nota > 10:
                print("Nota deve estar entre 0 e 10.")
                return
            
            notasalunos.append(nota)

        media = sum(notasalunos) / len(notasalunos)
        print(f"Média: {media:.2f} | Maior: {max(notasalunos):.2f} | Menor: {min(notasalunos):.2f}")
    except ValueError:
        print("Entrada inválida. Use números válidos.")
    except Exception as erro:
        print(f"Erro inesperado: {erro}")

def vetoresconceitos2():

    #Busca linear de nome em lista

    try:
        print("\n[Vetores 2] Busca de nome em lista")
        texto = input("DIgite nomes separados por vírgula: ").strip()

        if not texto:
            print("Lista vazia.")
            return
        
        nomes = [n.strip() for n in texto.split(",") if n.strip()]
        alvo = input("Nome a buscar: ").strip()
        encontrado = False

        for i, nome in enumerate(nomes):
            if nome.lower() == alvo.lower():
                print(f"Encontrado: {nome} na posição {i}.")
                encontrado = True
                break
            if not encontrado:
                print("Nome não encontrado.")
    except Exception as erro:
        print("Erro inesperado: {erro}")

def vetoresconteitos3():

    #Remover duplicatas mantendo a ordem

    try:
        print("\n[Vetores 3] Remoção de duplicatas mantendo a ordem")
        texto = input("Digite números separados por vírgula: ").strip()

        if not texto:
            print("Lista vazia.")
            return
        
        numeros = []

        for p in texto.split(","):
            p = p.strip().replace(",", ".")
            if p:
                numeros.append(float(p))
        
        vistos = set()
        resultado = []

        for num in numeros:
            if num not in vistos:
                vistos.add(num)
                resultado.append(num)
        print("Sem duplicatas: ", resultado)
    except ValueError:
        print("Entrada inválida. Certifique-se de digitar apenas números separados por vírgula.")
    except Exception as erro:
        print(f"Erro inesperado: {erro}")

#=========================
#Menu para executar atividades (pronto para uso)
#=========================

def executarTodos():

    #Executa todos os 12 exercícios em sequência

    funcoesconceito1()
    funcoesconceito2()
    funcoesconceito3()
    condicionaisconceito1()
    condicionaisconceito2()
    condicionaisconceito3()
    repeticaoconceito1()
    repeticaoconceito2()
    repeticaoconceito3()
    vetoresconceitos1()
    vetoresconceitos2()
    vetoresconteitos3()

def menuprincipal():

    while True:
        try:
            print("\n=== Menu de Exercícios (Básico => Intermediário) ===")
            print("1 - Funções 1 (IMC)")
            print("2 - Funções 2 (Conversor de Temperatura)")
            print("3 - Funções 3 (Mini Calculadora)")
            print("4 - Condicionais 1 (Classificação por Idade)")
            print("5 - Condicionais 2 (Velocidade e Multa)")
            print("6 - Condicionais 3 (Triângulos)")
            print("7 - Repetição 1 (Soma 1..n)")
            print("8 - Repetição 2 (Tabuada)")
            print("9 - Repetição 3 (Senha c/ 3 tentativas)")
            print("10 - Vetores 1 (notasalunos: média/maior/menor)")
            print("11 - Vetores 2 (Busca de nome)")
            print("12 - Vetores 3 (Remover duplicatas)")
            print("13 - Executar TODOS em sequência")
            print("0 - Sair")

            escolha = input("Sua escolha: ").strip()

            if escolha == "1":
                funcoesconceito1()
            elif escolha == "2":
                funcoesconceito2()
            elif escolha == "3":
                funcoesconceito3()
            elif escolha == "4":
                condicionaisconceito1()
            elif escolha == "5":
                condicionaisconceito2()
            elif escolha == "6":
                condicionaisconceito3()
            elif escolha == "7":
                repeticaoconceito1()
            elif escolha == "8":
                repeticaoconceito2()
            elif escolha == "9":
                repeticaoconceito3()
            elif escolha == "10":
                vetoresconceitos1()
            elif escolha == "11":
                vetoresconceitos2()
            elif escolha == "12":
                vetoresconteitos3()
            elif escolha == "13":
                executarTodos()
            elif escolha == "0":
                print("Encerrando. Bons estudos!")
                break
            else:
                print("Opção inválida. Tente novamente.")
        except Exception as erro:
            print(f"Erro no menu: {erro}")

#Início automático do material (sem precisar editar nada)
menuprincipal()