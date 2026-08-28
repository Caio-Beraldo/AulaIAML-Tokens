# Ex 01

frase = "Pao de batata e pao de queijo"
palavras = frase.split()
dicionario = {}

for palavra in palavras:
    if palavra not in dicionario:
        dicionario[palavra] = []
    dicionario[palavra].append(len(palavra))
print(dicionario)