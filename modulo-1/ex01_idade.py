ANO_ALVO = 2030

nome = input("Digite seu nome: ")
data_nascimento = int(input("Digite o ano do seu nascimento: "))

idade_ano_alvo = ANO_ALVO - data_nascimento

print(f"{nome}, em {ANO_ALVO} você terá {idade_ano_alvo} anos.")
