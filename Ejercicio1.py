#  Sistema de Autenticación para Consola

print("SISTEMA DE ACCESO A CONSOLA:")

# Guardamos la contraseña correcta en una variable
password_correcta = "admin123"

# Solicitamos al usuario que ingrese la contraseña
password_ingresada = input("Ingrese la contraseña: ")

# Verificamos si coincide
if password_ingresada == password_correcta:
    print("Acceso concedido. Bienvenido al sistema.")
else:
    print("Acceso denegado. Contraseña incorrecta.")