from urbanizacion import *


ruta ="C:/Users/ruben/OneDrive/Escritorio/UNIVERSIDAD/PROGRAMACIIÓN/Examen/data/CSV de la sesión 2"
ejercicio1 = lee_viviendas(ruta)
# for e in ejercicio1:
#     print(e)
    
# ejercicio2 = total_mejoras_por_calle(ejercicio1, "impar")
# print(ejercicio2)

# ejercicio3 = vivienda_con_mejora_mas_rapida(ejercicio1)
# print(ejercicio3)

# ejercicio4 = calle_mayor_diferencia_precios(ejercicio1)
# print(f"la calle es: {ejercicio4}")

# ejercicio5 = n_viviendas_top_valoradas_por_calle(ejercicio1,date(2020,1,1)  ,n=3)
# print(ejercicio5)

ejercicio6 = valor_metro_cuadrado_por_calle_y_año(ejercicio1)
print(ejercicio6)   