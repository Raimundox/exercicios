numero1 = int(input("Digite um numero: "))
numero2 = int(input("Digite mais um numero: "))

def soma(numero1, numero2):
    mensagem = f"A soma dos numeros é: {numero1 + numero2}"
    return mensagem

mensagem = soma(numero1, numero2)
print(mensagem)
