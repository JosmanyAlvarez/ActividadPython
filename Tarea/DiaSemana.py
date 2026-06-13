#Fecha: 12/06/2026
#Autor: Josmany Alvarez 
#Se ingresa un número comprendido entre 1 y 7. Se debe determinar el nombre del día
#de la semana. Debe usar condicionales.

numero = int(input("Ingrese un número del 1 al 7: "))

if numero == 1:
    print("Lunes")
elif numero == 2:
    print("Martes")
elif numero == 3:
    print("Miércoles")
elif numero == 4:
    print("Jueves")
elif numero == 5:
    print("Viernes")
elif numero == 6:
    print("Sábado")
elif numero == 7:
    print("Domingo")
else:
    print("Número fuera de rango")

#Para el ejercicio anterior, plantee una solución que no use condicionales.

dias_semana = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]

numero = int(input("Ingrese un número del 1 al 7: "))
print(dias_semana[numero - 1])
