def productos(a,b,c):
    return a + b + c
resultado = productos(40,20,55)
print(f"La suma de los productos es {resultado}")
def iva(resultado):
    return resultado*0.16
iva = iva(resultado)
print(f" El costo neto de la compra neta es {iva}")
def total(resultado):
    return resultado+iva
print(f"El total de tu compra es {resultado + iva}")


