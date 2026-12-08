import unittest
def sumar(numero1,numero2):
    return numero1+numero2
class PruebaSuma(unittest.TestCase):
    def test_sumar(self):
        self.assertEqual(sumar(8,4),12)

def resta(numero1,numero2):
    return numero1-numero2
class Pruebaresta(unittest.TestCase):
    def test_resta(self):
        self.assertEqual(resta(8,4),4)

def division(numero1,numero2):
    return numero1/numero2
class PruebaDivision(unittest.TestCase):
    def test_division(self):
        self.assertEqual(division(12,4),3)

def multiplicacion(numero1,numero2):
    return numero1*numero2
class Pruebamultiplicacion(unittest.TestCase):
    def test_multiplicacion(self):
        self.assertEqual(multiplicacion(9,3),27)