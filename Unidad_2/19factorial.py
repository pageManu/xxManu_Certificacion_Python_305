def  factorial(numero):
    if numero < 0:
        raise ValueError("El numer no debe ser negativo")
    elif numero==0:
        return 1
    else:
        return numero*factorial(numero)
try:
    print(factorial(-3))
except ValueError as e:
    print("Ocurrio un error")
print(factorial(0))
print(factorial(1))