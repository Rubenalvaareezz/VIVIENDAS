from collections import defaultdict
import csv
from typing import Counter, NamedTuple
from datetime import datetime,date

Mejora = NamedTuple("Mejora",
            [("denominacion", str),
            ("coste", int),
            ("fecha", date)])

Vivienda = NamedTuple("Vivienda",
        [("propietario", str),
        ("calle", str),
        ("fecha_adquisicion", date),
        ("numero", int),
        ("metros",float),
        ("precio",int),
        ("mejoras", list[Mejora])])


def lee_viviendas(ruta: str) -> list[Vivienda]:
    with open(ruta, encoding= "utf-8") as f:
        lector = csv.reader(f, delimiter=";")
        next(lector)
        lista_final = []
        for propietario, calle, numero, fecha_adquisicion, metros, precio, mejoras in lector:
            fecha_adquisicion = datetime.strptime(fecha_adquisicion, "%d/%m/%Y").date()
            numero = int(numero)
            metros = float(metros)
            precio = int(precio)
            mejoras = parsea_mejoras(mejoras)
            tupla = Vivienda(propietario, calle, fecha_adquisicion, numero, metros, precio, mejoras)
            lista_final.append(tupla)
    return lista_final

def parsea_mejoras(mejora:str)->list[Mejora]:
    lista = []
    mejoras_separadas = mejora.split("*")
    for elementos in mejoras_separadas:
        partes_limpias = elementos.strip()
        if partes_limpias:
            parseo = parsea_mejoras_individuales(partes_limpias)
            lista.append(parseo)
    return lista

def parsea_mejoras_individuales(partes_limpias:str)->Mejora:
    denominacion,coste,fecha = partes_limpias.split("-")
    coste= int(coste)
    fecha = datetime.strptime(fecha, "%d/%m/%Y").date()
    return Mejora(denominacion,coste,fecha)

#EJERCICIO 2
def total_mejoras_por_calle (viviendas: list[Vivienda], par_impar: str) ->dict[str,int]:
    diccionario = defaultdict(int)
    tipo = par_impar.lower()
    for v in viviendas:
        es_par = v.numero % 2 == 0
        cumple_condicion = (tipo == "par" and es_par) or (tipo == "impar" and not es_par)
        
        if cumple_condicion:
            diccionario[v.calle] += len(v.mejoras)
    return diccionario

#EJERCICIO 3
def dias_reformas(fecha_adquisicion, fecha_mejora)->int:
    dias = (fecha_mejora-fecha_adquisicion).days
    return dias

def vivienda_con_mejora_mas_rapida(viviendas: list[Vivienda]) ->tuple[str,str,int,int,str]:
    lista = []
    for v in viviendas:
        if v.mejoras:
            primera_mejora = min(v.mejoras, key = lambda t:t.fecha)
            
            dias = dias_reformas(v.fecha_adquisicion, primera_mejora.fecha)
            lista.append((v.propietario, v.calle, v.numero, dias, primera_mejora.denominacion))
            
    minimo = min(lista, key=lambda t:t[3])
    return (minimo)
        
#EJERCICIO 4
def calle_mayor_diferencia_precios(viviendas: list[Vivienda]) -> str:
    diccionario= defaultdict(int)
    for v in viviendas:
        if v.numero % 2 ==0:
            diccionario[v.calle] += v.precio
        else:
            diccionario[v.calle] += v.precio
    diferencias = []
    for calle, precios in diccionario.items():
        es_par = precios
        es_impar = precios
        diferencia = abs(es_impar-es_par)
        diferencias.append((diferencia,calle))
    resultado = max(diferencias, key = lambda t:t[0])
    return resultado[1]

#EJERCICIO 5
def n_viviendas_top_valoradas_por_calle(viviendas: list[Vivienda],fecha: date|None = None,n: int = 3) -> dict[str,list[tuple[str,int,int]]]:
    diccionario = defaultdict(list)
    for v in viviendas:
        if fecha is None or v.fecha_adquisicion >= fecha:
            valor = v.precio + sum(m.coste for m in v.mejoras)
            diccionario[v.calle].append((v.propietario,v.numero,valor))
            diccionario[v.calle]= diccionario[v.calle][:n]
    return (diccionario)

def valor_metro_cuadrado_por_calle_y_año(viviendas: list[Vivienda]) ->list[tuple[int,list[tuple[str,float]]]]:
    lista=[]

    for v in viviendas:

        media = v.precio/v.metros

        lista.append((v.fecha_adquisicion.year,v.calle,media))

    orden = sorted(lista)

    return orden
        