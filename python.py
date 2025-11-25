# Primeiro criar o dicionario com os candidatos
candidatos = {
1: "Matheus",
2: "Davi",
3: "Marta",
4: "Maria"
}

# Agora uma lista dos votos
votos = []

# Crio um pedido de comando
print ("Votaçao. Digite os votos (1 a 6).")
print ("1: Matheus,")
print ("2: Davi,")
print ("3: Marta,")
print ("4: Maria,")
print ("5: Nulo,")
print ("6: Branco.")
print ("Digite '0' para finalizar:")

# Coloco um loop para finalizar apenas com o '0'
while True:
    voto = int(input ("Digite o número do candidato: ") )
    if voto == 0:
        break
    votos.append(voto)

# Crio um contador de votos
candidato1 = votos.count(1)
candidato2 = votos.count(2)
candidato3 = votos.count(3)
candidato4 = votos.count(4)
nulos = votos.count(5)
brancos = votos.count(6)
votos_totais = len(votos)

# Faço o cálculo dos percentuais e do vencedor
perc_nulos = (nulos / votos_totais) * 100 if votos_totais > 0 else 0
perc_brancos = (brancos / votos_totais) * 100 if votos_totais > 0 else 0

resultado = {
"Matheus": candidato1,
"Davi": candidato2,
"Marta": candidato3,
"Maria": candidato4
}

vencedor = max(resultado, key=resultado.get)


# Finalizo com as saidas solicitadas
print("RESULTADO DA ELEIÇÃO")
print(f"Candidato 1 (Matheus) : {candidato1} votos")
print(f"Candidato 2 (Davi) : {candidato2} votos")
print(f"Candidato 3 (Marta) : {candidato3} votos")
print(f"Candidato 4 (Maria) : {candidato4} votos")
print(f"Votos nulos : {nulos}")
print(f"Votos em branco : {brancos}")
print(f"Porcentagem de votos nulos : {perc_nulos:.2f}%")
print(f"Porcentagem de votos em branco : {perc_brancos:.2f}%")
print(f"VENCEDOR : {vencedor}")