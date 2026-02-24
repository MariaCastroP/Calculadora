from calculadora.modelo import CalculadoraModelo
import pytest

def test_suma_basica():
    m = CalculadoraModelo()
    m.ingresar_digito("2")
    m.establecer_operador("+")
    m.ingresar_digito("3")
    assert m.calcular_resultado() == "5"

def test_multiplicacion():
    m = CalculadoraModelo()
    m.ingresar_digito("4")
    m.establecer_operador("*")
    m.ingresar_digito("5")
    assert m.calcular_resultado() == "20"

def test_division_por_cero():
    m = CalculadoraModelo()
    m.ingresar_digito("8")
    m.establecer_operador("/")
    m.ingresar_digito("0")
    with pytest.raises(ZeroDivisionError):
        m.calcular_resultado()
