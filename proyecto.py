import secrets # Importamos la librería para generar caracteres aleatorios
print("=" * 40)
print(" ")
print("  GENERADOR SEGURO DE CONTRASEÑA ")
print("")
print("=" * 40)
print("")
print("-- Bienvenido al generador de contraseña --")
print("")
# Iniciamos la variable para controlar la repetición del programa
respuesta= "si" 
# Mientras la respuesta sea "si", el programa se ejecutará nuevamente.
while respuesta == "si":
    print("Seleccione la longitud de su contraseña: ")
    print("")
    print("1. Corta (8 caracteres) ")
    print("2. Mediana (12 caracteres) ")
    print("3. Larga (16 caracteres) ")
    print("")
    print("ESCOGA UNA DE LAS SIGUIENTES OPCIONES --> (1 , 2 , 3)" )
    opcion = input("Ingrese su opción: ")
    print('La opción que usted selecciono es: ',opcion)
    longitud=0
    # Si el usuario selecciona la opción 1, la contraseña tendrá 8 caracteres.
    if opcion == "1": # Validamos la opción seleccionada por el usuario
        longitud = 8
        print("La longitud de la contraseña es: ", longitud)
    # Si selecciona la opción 2, la contraseña tendrá 12 caracteres.
    elif opcion == "2":
        longitud = 12
        print("La longitud de la contraseña es: ", longitud)
    # Si selecciona la opción 3, la contraseña tendrá 16 caracteres.
    elif opcion == "3":
        longitud = 16
        print("La longitud de la contraseña es: ", longitud)
    # Si ninguna de las condiciones anteriores se cumple, muestra un mensaje de error.
    else:
        print("OPCION INVALIDA")
    # Solo se genera la contraseña si el usuario seleccionó una opción válida.
    if longitud >0: 
        contrasena = ""
        # Definimos los caracteres disponibles
        mayusculas = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        minusculas= "abcdefghijklmnopqrstuvwxyz" 
        numeros= "0123456789" 
        simbolos= "!@#$%&" 
        # Repite el proceso según la longitud seleccionada.
        # En cada repetición se añade un carácter aleatorio a la contraseña.
        for i in range(longitud): # Seleccionamos un carácter aleatorio en cada repetición
            contrasena = contrasena + secrets.choice(mayusculas + minusculas + numeros + simbolos)
        print("")
        print("SU CONTRASEÑA ES:")
        print(contrasena)
        print("")
    # Convierte la respuesta del usuario a minúsculas para aceptar si, Si o SI.
    respuesta = input("¿Desea generar otra contraseña? (si/no): ").lower() 

print("Gracias por utilizar nuestro programa")