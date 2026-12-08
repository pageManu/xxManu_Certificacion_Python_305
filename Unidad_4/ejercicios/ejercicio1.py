precio="120"
total=precio + 30
try:
    int(precio)
    print(f"Precio Solicitado {precio}")
except ValueError:
    print("Escribe  solo numeros")
total=precio + 30
print(f"El total es {total}")