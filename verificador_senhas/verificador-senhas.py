senha = input("Digite sua senha: ")
pontos = 0
if len(senha) >= 8:
 pontos += 1
if any(c.isupper() for c in senha):
 pontos += 1
if any(c.isdigit() for c in senha):
 pontos += 1
if any(c in "!@#$%&*" for c in senha):
 pontos += 1

if pontos == 4:
 print("Senha forte!")
elif pontos >= 2:
 print("Senha mais ou menos")
else:
 print("Senha fraca!")