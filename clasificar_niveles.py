import generar_niveles_agua

def clasificar_niveles(niveles_agua):
    for nivel in niveles_agua:
        if nivel>0 and nivel < 250:
            print(f"Nivel {nivel}: Bajo, apague las turbinas")
        elif 250 <= nivel < 400:
            print(f"Nivel {nivel}: Medio, es optimo")
        elif nivel > 400:
            print(f"Nivel {nivel}: Alto, abrir puertas")
        else:
            print("nivel de agua no permitido")
#clasificar_niveles(generar_niveles_agua.niveles_agua)