import random 

array = []
contador = 0

while contador < 10:
    
    numero = random.uniform(0, 100)
    array.append(round(numero, 3)) 

    contador += 1

print("Su array generada aleatoriamente con numeros flotantes: ")
print(array)

    