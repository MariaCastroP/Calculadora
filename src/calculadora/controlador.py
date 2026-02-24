import tkinter as tk
from .modelo import CalculadoraModelo
from .vista import CalculadoraVista

class CalculadoraControlador:
    """Conecta la vista (Tkinter) con el modelo (lógica)."""

    def __init__(self, root: tk.Tk):
        self.modelo = CalculadoraModelo()
        self.vista = CalculadoraVista(root)
        self.vista.set_handlers(
            on_digit=self.on_digit,
            on_operator=self.on_operator,
            on_equals=self.on_equals,
            on_clear=self.on_clear,
            on_toggle_sign=self.on_toggle_sign,
            on_percent=self.on_percent,
        )
        self.vista.set_display(self.modelo.valor_actual)

    def on_digit(self, d: str):
        valor = self.modelo.ingresar_digito(d)
        self.vista.set_display(valor)

    def on_operator(self, op: str):
        valor = self.modelo.establecer_operador(op)
        self.vista.set_display(valor)

    def on_equals(self):
        try:
            valor = self.modelo.calcular_resultado()
        except ZeroDivisionError:
            valor = "Error"
            self.modelo.limpiar()
        self.vista.set_display(valor)

    def on_clear(self):
        self.vista.set_display(self.modelo.limpiar())

    def on_toggle_sign(self):
        self.vista.set_display(self.modelo.cambiar_signo())

    def on_percent(self):
        self.vista.set_display(self.modelo.porcentaje())
