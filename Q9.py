caminho_txt = r"C:\Users\raimu\OneDrive\Documentos\Projetos faculdade\exercicios\exemplo.txt"

try:
    with open(caminho_txt, 'r', encoding='UTF-8') as arquivo:
        conteudo = arquivo.read()
        palavras = conteudo.split()
        numero_palavras = len(palavras)
        print(f"O arquivo '{caminho_txt}' contém {numero_palavras} palavras.")
except FileNotFoundError:
    print(f"Arquivo '{caminho_txt}' não encontrado.")
