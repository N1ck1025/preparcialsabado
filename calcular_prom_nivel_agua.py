import generar_niveles_agua
promedio=0
def calcular_promedio(niveles_agua):
    promedio = sum(niveles_agua) / len(niveles_agua)
    print("El promedio de los niveles de agua es:", promedio)

#calcular_promedio(generar_niveles_agua.niveles_agua)