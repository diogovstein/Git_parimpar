num=0
resposta=''
resto=0
num=int(input("Digite seu númro favorito:"))
resto=num%2
print (f"Resto da divisão {resto}")
if(resto==0):
    resposta="PAR"
else:
    resposta="Impar"

print(f"O número escolhido é:{resposta}")
