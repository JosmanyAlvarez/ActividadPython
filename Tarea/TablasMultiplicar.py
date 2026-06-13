#Fecha: 12/06/2026
#Autor: Josmany Alvarez 
#Se ingresa un número (comprendido entre 1 y 30) que representa una tabla de multiplicar.
#Mostrar la tabla de multiplicar desde el 1 hasta el 12.

numero = int(input("Ingrese un número entre 1 y 30: "))

for i in range(1, 13):
    print(f"{numero} x {i} = {numero * i}")