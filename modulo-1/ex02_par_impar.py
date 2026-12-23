num = int(input("Digite um número: "))

if (num % 2 == 0):
    paridade ="par"
else :
    paridade = "ímpar"

if(num > 0):
   valor = "positivo"
elif(num < 0):
    valor = "negativo"
else :
    valor = "zero"

print(f"O número é {valor} e {paridade}.")