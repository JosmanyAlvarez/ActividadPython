#Fecha: 12/06/2026
#Autor: Josmany Alvarez 
#Se ingresa la edad de una persona. Determinar a qué grupo pertenece:
#Niño: menor de 12 años.
#Adolescente: entre 12 y 17 años.
#Adulto: entre 18 y 64 años.
#Adulto mayor: 65 años o más

edad = int(input("Ingrese su edad: "))

if edad < 12:
    print("Niño")
elif edad <= 17:
    print("Adolescente")
elif edad <= 64:
    print("Adulto")
else:
    print("Adulto mayor")