"""CALCULADORA BRO ;)"""
try:
    numero1=float(input("Ingresa el primer numero:"))
    numero2=float(input("Ingresa el segundo numero:"))
    suma= numero1+numero2
    resta= numero1-numero2
    division= numero1/numero2
    multiplicacion= numero1*numero2
except ValueError:
    print("Solo Introduce numeros bro")
except ZeroDivisionError:
    print("Division entre cero loco")
else:
    print("El resultado de la suma bro es", suma )
    print("El resultado de la resta bro es",  resta)
    print("El resultado de la division bro es", division)
    print("El resultado de la multiplicacion  bro es", multiplicacion)
finally:
    print("Programa finalizado xx Manu  ")
