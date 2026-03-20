print("Conversor de Temperatura")
print("1 - Fahrenheit para Celsius")
print("2 - Celsius para Fahrenheit")

opcao = int(input("Escolha uma opção: "))

if opcao == 1:
    fahrenheit = float(input("Digite a temperatura em Fahrenheit: "))
    celsius = (fahrenheit - 32) * 5/9
    print(f"{fahrenheit}°F = {celsius:.2f}°C")
elif opcao == 2:
    celsius = float(input("Digite a temperatura em Celsius: "))
    fahrenheit = (celsius * 9/5) + 32
    print(f"{celsius}°C = {fahrenheit:.2f}°F")
else:
    print("Opção inválida")
