# Sistema de Avaliação Contínua
# Permita que o usuário digite notas enquanto desejar (perguntando se quer continuar).
# Ao final, exiba a média geral e quantas notas foram informadas.
notas=[]
aseguir= "Sim"
while aseguir == "Sim":
    nota= float(input("Digite a nota:"))
    aseguir= str(input("Desejar continuar? Sim/ Não: ")).capitalize()
    notas.append(nota)

media= sum(notas)/len(notas)
print(f"Sua média é igual á: {media:.2f}")



