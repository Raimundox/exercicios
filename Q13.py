def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        anterior = 0
        atual = 1
        for i in range(2, n + 1):
            proximo = anterior + atual
            anterior = atual
            atual = proximo
        return atual

numero = int(input("Digite um número: "))
resultado = fibonacci(numero)
print(f"O {numero}º número de Fibonacci é: {resultado}")
