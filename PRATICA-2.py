def questoes(x):
    if x == 14:
        valor = int(input("Digite um valor inteiro: "))
        if valor == 0:
            print("O valor é zero.")
        elif valor > 0:
            print("O valor é positivo.")
        else:
            print("O valor é negativo.")

    elif x == 15:
        valor = int(input("Digite um valor: "))
        if valor % 2 == 0:
            print("O valor é par.")
        else:
            print("O valor é ímpar.")

    elif x == 16:
        valor = int(input("Digite um valor inteiro: "))
        if valor >= 0:
            print(f"O valor digitado é {valor}.")
        else:
            print(f"O valor com sinal invertido é {-valor}.")

    elif x == 17:
        num1 = float(input("Digite o primeiro número: "))
        num2 = float(input("Digite o segundo número: "))
        if num1 == num2:
            print("Os números são iguais.")
        else:
            print("Os números são diferentes.")
            if num1 > num2:
                print(f"O maior número é {num1}.")
            else:
                print(f"O maior número é {num2}.")

    elif x == 18:
        quantidade = int(input("Digite o número de maçãs compradas: "))
        if quantidade < 12:
            total = quantidade * 0.30
        else:
            total = quantidade * 0.25
        print(f"O valor total da compra é R$ {total:.2f}.")

    elif x == 19:
        v1 = int(input("Digite o primeiro valor inteiro: "))
        v2 = int(input("Digite o segundo valor inteiro: "))
        v3 = int(input("Digite o terceiro valor inteiro: "))
        if v1 >= v2 and v1 >= v3:
            maior = v1
        elif v2 >= v1 and v2 >= v3:
            maior = v2
        else:
            maior = v3
        print(f"O maior valor digitado é {maior}.")

    elif x == 20:
        val1 = int(input("Digite o primeiro valor inteiro distinto: "))
        val2 = int(input("Digite o segundo valor inteiro distinto: "))
        val3 = int(input("Digite o terceiro valor inteiro distinto: "))
        numeros = [val1, val2, val3]
        numeros.sort()
        print("Os valores em ordem crescente são:", numeros[0], numeros[1], numeros[2])

    elif x == 21:
        a = int(input("Digite o primeiro lado do triângulo: "))
        b = int(input("Digite o segundo lado do triângulo: "))
        c = int(input("Digite o terceiro lado do triângulo: "))
        if a < b + c and b < a + c and c < a + b:
            print("Os valores podem formar um triângulo.")
            if a == b == c:
                print("O triângulo é Equilátero.")
            elif a == b or a == c or b == c:
                print("O triângulo é Isóscele.")
            else:
                print("O triângulo é Escaleno.")
        else:
            print("Os valores não podem formar um triângulo.")

    elif x == 22:
        valor1 = int(input("Digite o primeiro valor inteiro: "))
        valor2 = int(input("Digite o segundo valor inteiro: "))
        print("Escolha a operação:")
        print("1. Adição")
        print("2. Subtração")
        print("3. Divisão")
        print("4. Multiplicação")
        operacao = int(input())
        if operacao == 1:
            resultado = valor1 + valor2
            print(f"Resultado da Adição: {resultado}")
        elif operacao == 2:
            resultado = valor1 - valor2
            print(f"Resultado da Subtração: {resultado}")
        elif operacao == 3:
            if valor2 != 0:
                resultado = valor1 / valor2
                print(f"Resultado da Divisão: {resultado}")
            else:
                print("Erro: Divisão por zero não é permitida.")
        elif operacao == 4:
            resultado = valor1 * valor2
            print(f"Resultado da Multiplicação: {resultado}")
        else:
            print("Operação inválida.")

    elif x == 23:
        a = float(input("Digite o coeficiente 'a': "))
        b = float(input("Digite o coeficiente 'b': "))
        c = float(input("Digite o coeficiente 'c': "))
        if a == 0:
            print("Não é uma equação do segundo grau.")
        else:
            delta = (b**2) - 4 * a * c
            if delta < 0:
                print("Não há solução real, pois o discriminante é negativo.")
            elif delta == 0:
                x = -b / (2 * a)
                print(f"Há duas soluções iguais: x1 = x2 = {x}")
            else:
                x1 = (-b + delta**0.5) / (2 * a)
                x2 = (-b - delta**0.5) / (2 * a)
                print(f"Há duas soluções reais e diferentes: x1 = {x1} e x2 = {x2}")

    elif x == 24:
        classe = input("Digite a classe consumidora (A, B ou C): ").upper()
        consumo = float(input("Digite o consumo em KWh: "))
        tarifa = 0.0
        if classe == 'A':
            tarifa = 0.5
        elif classe == 'B':
            tarifa = 0.8
        elif classe == 'C':
            tarifa = 1.0
        else:
            print("Classe consumidora inválida.")
            return

        valorFornecimento = consumo * tarifa
        icms = 0.30 * valorFornecimento
        valorPagar = valorFornecimento + icms

        print(f"Valor do Fornecimento (VF): R$ {valorFornecimento:.2f}")
        print(f"Valor do ICMS: R$ {icms:.2f}")
        print(f"Valor a Pagar (VP): R$ {valorPagar:.2f}")

    else:
        print("Questão não encontrada.")

numeroDaQuestao = int(input("Digite o número da questão que deseja executar (14 a 24): "))
questoes(numeroDaQuestao)