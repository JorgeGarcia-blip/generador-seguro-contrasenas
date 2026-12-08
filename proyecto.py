import secrets

# Definimos las longitudes disponibles para las contraseñas.
longitudes = (8, 12, 16)

# Relacionamos cada opción del menú con su longitud.
opciones = {"1": longitudes[0], "2": longitudes[1], "3": longitudes[2]}

# Función que muestra el menú de opciones.
def mostrar_menu():
    print("Seleccione la longitud de su contraseña: ")
    print("")
    print("1. Corta (8 caracteres) ")
    print("2. Mediana (12 caracteres) ")
    print("3. Larga (16 caracteres) ")
    print("")
    print("ESCOGA UNA DE LAS SIGUIENTES OPCIONES --> (1, 2, 3)")


# Función que genera una contraseña según la longitud recibida.
def generar_contrasena(longitud):
    contrasena = ""
    mayusculas = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    minusculas = "abcdefghijklmnopqrstuvwxyz"
    numeros = "0123456789"
    simbolos = "!@#$%&"

    # Agrupamos los caracteres en una lista.
    caracteres = [mayusculas, minusculas, numeros, simbolos]

    # Unimos los elementos de la lista en una cadena.
    caracteres_permitidos = "".join(caracteres)

    for i in range(longitud):
        contrasena = contrasena + secrets.choice(caracteres_permitidos)

    return contrasena
    
# Función que solicita y valida la respuesta del usuario.
def solicitar_repeticion():
    respuesta = input("¿Desea generar otra contraseña? (si/no): ").lower()

    while respuesta != "si" and respuesta != "no":
        print("RESPUESTA INVÁLIDA")
        respuesta = input("¿Desea generar otra contraseña? (si/no): ").lower()

    return respuesta

print("=" * 40)
print(" ")
print("  GENERADOR SEGURO DE CONTRASEÑA ")
print("")
print("=" * 40)
print("")
print("-- Bienvenido al generador de contraseña --")
print("")

respuesta = "si"

while respuesta == "si":
    mostrar_menu()
    opcion = input("Ingrese su opción: ")
    print("La opción que usted selecciono es: ", opcion)
    longitud = 0

    # Validamos si la opción existe en el diccionario.
    if opcion in opciones:
        longitud = opciones[opcion]
        print("La longitud de la contraseña es: ", longitud)
    else:
        print("OPCION INVALIDA")
        continue  # Regresa al menú si la opción ingresada es inválida.

    if longitud > 0:
        contrasena = generar_contrasena(longitud)
        print("")
        print("SU CONTRASEÑA ES:")
        print(contrasena)
        print("")

    respuesta = solicitar_repeticion()

print("Gracias por utilizar nuestro programa")
