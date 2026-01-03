from urbanizacion import *


ruta ="C:/Users/ruben/OneDrive/Escritorio/UNIVERSIDAD/PROGRAMACIIÓN/Examen/data/CSV de la sesión 2"
ejercicio1 = lee_viviendas(ruta)
for e in ejercicio1:
    print(e)
    
ejercicio2 = total_mejoras_por_calle(ejercicio1, "impar")
print(ejercicio2)

ejercicio3 = vivienda_con_mejora_mas_rapida(ejercicio1)
print(ejercicio3)