def mostrar_pares(numeros):
    for numero in numeros:
        if numero % 2 == 0:
            print(numero)
    print("Revision terminada")
#Recuerda que la funcion se llama fuera de  definicion
mostrar_pares([1,13,2,4,6])