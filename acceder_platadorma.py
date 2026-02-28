import registrar_empleado
def accerder_platadorma(documento, contraseña):
    for intento in range (1,3+1):
        documento_digitado = input("documento: ")
        contraseña_digitada = input("contraseña: ")

        if documento_digitado==documento and contraseña_digitada==contraseña:
                print("bienvenido") 
                return True
        else:
            print("error")
    return False

#accerder_platadorma(registrar_empleado.documento, registrar_empleado.contraseña)

