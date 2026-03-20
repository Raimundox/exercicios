def nome():
    return "Raimundo"

def idade():
    return "21"

def cidade():
    return "União"

pessoa = {
    "nome": nome,
    "idade": idade,
    "cidade": cidade
}

print(pessoa["nome"]())
print(pessoa["idade"]())
print(pessoa["cidade"]())
