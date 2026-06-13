#Fecha: 12/06/2026
#Autor: Josmany Alvarez 
#Tema:Condicional 

edad = 22
es_soltero = True
nombre = "Jose de la Cuadra"

print(f"hola {nombre}")

if es_soltero:
    print("Te esperamos en la fiesta de inicio del mundial")
    print("en el lugar de siempre")
else:
    print("Debes quedarte en casa")
    
    if edad >= 18:
        print("nos quedaremos hasta el otro dia")
    else:
        print("debes quedarte en casa")