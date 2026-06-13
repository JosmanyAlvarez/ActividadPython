#Fecha: 12/06/2026
#Autor: Josmany Alvarez 
#Tema: Entrada por teclado

edad = 0
nombre = ""

nombre = input("ingresa tu nombre completo: ")
edad = int(input("ingresa tu edad: "))

# int: convierte "22" en 22. convertir una cadena de caracteres en un valor
# str: convierte 22 en "22"

print(f"saludos {nombre}, tu edad es {edad}")

if edad >= 18:
    print("Puedes sufragar")
else:
    print("No puedes sufragar")