# Programa 2: Sistema de Alerta de Espacio en Disco
# Conceptos: Variables numéricas, condicional if/elif/else

print("=== MONITOR DE ESPACIO EN DISCO ===")

# Definimos el espacio libre (simulamos una lectura del sistema)
espacio_libre_gb = 25  # Puedes cambiar este valor para probar

# Mostramos el espacio actual
print(f"Espacio libre actual: {espacio_libre_gb} GB")

# Estructura condicional para generar alertas
if espacio_libre_gb < 10:
    print("¡Alerta! El espacio libre en disco es crítico. Requiere limpieza urgente.")
elif espacio_libre_gb <= 50:  # Entre 10 y 50 GB (inclusive)
    print("Advertencia: El espacio libre en disco es bajo. Considere realizar una revisión.")
else:  # Mayor a 50 GB
    print("El espacio libre en disco es adecuado.")