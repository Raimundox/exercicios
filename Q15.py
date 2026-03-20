import string

texto = input("Digite uma string: ")

palavras = []
palavra_atual = ""

for char in texto:
    if char not in string.punctuation and char != " ":
        palavra_atual += char
    else:
        if palavra_atual != "":
            palavras.append(palavra_atual)
            palavra_atual = ""

if palavra_atual != "":
    palavras.append(palavra_atual)

print(f"Número de palavras: {len(palavras)}")
print(f"Palavras: {palavras}")
