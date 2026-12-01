import secrets, string
caracteres = string.ascii_letters + string.punctuation + string.digits
senha = "".join(secrets.choice(caracteres) for _ in range(12))
print("Senha Gerada:", senha)