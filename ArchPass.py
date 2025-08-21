import random
import string

def password_generator(Len_pass = 8):
    ascii_options = string.ascii_letters
    numbers = string.digits
    punt_options = string.punctuation
    options = ascii_options + numbers + punt_options

    password_user = ""

    for i in range(0, Len_pass):
        digit = random.choice(options)
        password_user = password_user + digit
    
    return password_user

choice_user = input("Quantos digitos terá sua senha? (Padrão de 8 digitos): ")

if choice_user.isdigit():
    choice_user = int(choice_user)
else:
    print("Entrada inválida")
    quit()

response = password_generator(choice_user)
print(f"Sua senha gerada é:\n{response}")