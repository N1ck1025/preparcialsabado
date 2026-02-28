import random
cantidad_niveles = int(input("ingresar cantidad de niveles de agua: "))
niveles_agua = []
def generar_niveles_agua():
    for i in range(cantidad_niveles):
        nivel = random.randint(0, 550)
        niveles_agua.append(nivel)
    print(niveles_agua)

#generar_niveles_agua()

