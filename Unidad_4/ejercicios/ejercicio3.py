texto=input("¿Cuantos boletos necesitas?")
try:
    cantidad=int(texto)
    print(f"Boletos Solicitados:{cantidad}")
except ValueError:
    print(f"Escribe un numero entero")
print("Fin del Registro")