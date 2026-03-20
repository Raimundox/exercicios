def ordenar_lista(lista):
    n = len(lista)
    for i in range(n):
        for j in range(0, n - i - 1):
            if lista[j] > lista[j + 1]:
                temp = lista[j]
                lista[j] = lista[j + 1]
                lista[j + 1] = temp
    return lista

entrada = input("Digite números separados por vírgula: ")
numeros = [int(x) for x in entrada.split(",")]

resultado = ordenar_lista(numeros)
print(f"Lista ordenada: {resultado}")
