cantidad_registros = int(input("ingresar cantidad de registros: "))
empleados = []
def registrar_empleado():
    for  i in range(cantidad_registros):
        id = i + 1
        nombre = input("ingresar nombre: ")
        documento = input("ingresar documento: ")
        contraseña = input("ingresar contraseña: ")
        
        # Crear diccionario del empleado
        empleado = {
            "id": id,
            "nombre": nombre,
            "documento": documento,
            "contraseña": contraseña
        }
        
        # Agregar empleado a la lista
        empleados.append(empleado)
    print("Empleados registrados:")

