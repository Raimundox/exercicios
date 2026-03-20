import string

def verificar_palindromo(texto):
    texto_limpo = ""
    for char in texto.lower():
        if char not in string.punctuation and char != " ":
            texto_limpo += char
    
    if texto_limpo == texto_limpo[::-1]:
        return True
    else:
        return False

entrada = input("Digite uma palavra ou frase: ")

if verificar_palindromo(entrada):
    print("É um palíndromo!")
else:
    print("Não é um palíndromo!")
