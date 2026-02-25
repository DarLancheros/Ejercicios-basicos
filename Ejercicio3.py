# Conversor de Bytes a KB, MB, GB 

print("CONVERSOR DE UNIDADES DE ALMACENAMIENTO")
print("Este programa convierte bytes a KB, MB y GB (basado en 1024)")

# Se solicita la cantidad de bytes
bytes_input = input("Ingrese la cantidad de bytes: ")

# Se convierte el texto a número 
bytes_valor = int(bytes_input)

# Realizar las conversiones 
kilobytes = bytes_valor / 1024
megabytes = bytes_valor / (1024 * 1024)
gigabytes = bytes_valor / (1024 * 1024 * 1024)

# Imprimir  los resultados
print("\nRESULTADOS DE LA CONVERSIÓN:")
print(f"{bytes_valor} bytes equivalen a:")
print(f" {kilobytes:.2f} KB")
print(f" {megabytes:.2f} MB")
print(f" {gigabytes:.2f} GB")
