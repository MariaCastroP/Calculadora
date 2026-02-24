from dataclasses import dataclass

@dataclass
class CalculadoraModelo:
    """Modelo de la calculadora: lógica de operaciones y estado."""
    valor_actual: str = "0"
    operador_pendiente: str | None = None
    acumulado: float | None = None
    limpiar_en_siguiente: bool = False

    def _to_float(self, s: str) -> float:
        if s == "" or s == ".":
            return 0.0
        return float(s)

    def ingresar_digito(self, digito: str) -> str:
        if self.limpiar_en_siguiente:
            self.valor_actual = "0"
            self.limpiar_en_siguiente = False

        if digito == ".":
            if "." not in self.valor_actual:
                self.valor_actual += "." if self.valor_actual != "0" else "0."
            return self.valor_actual

        if self.valor_actual == "0":
            self.valor_actual = digito
        else:
            self.valor_actual += digito
        return self.valor_actual


    def limpiar(self) -> str:
        self.valor_actual = "0"
        self.operador_pendiente = None
        self.acumulado = None
        self.limpiar_en_siguiente = False
        return self.valor_actual

    def _aplicar_operacion(self, a: float, b: float, op: str) -> float:
        if op == "+": return a + b
        if op == "-": return a - b
        if op == "*": return a * b
        if op == "/":
            if b == 0:
                raise ZeroDivisionError("División por cero")
            return a / b
        raise ValueError(f"Operador no soportado: {op}")

    def establecer_operador(self, operador: str) -> str:
        actual = self._to_float(self.valor_actual)

        if self.acumulado is None:
            self.acumulado = actual
        else:
            if self.operador_pendiente:
                self.acumulado = self._aplicar_operacion(self.acumulado, actual, self.operador_pendiente)

        self.operador_pendiente = operador
        self.limpiar_en_siguiente = True
        self.valor_actual = self._formatear(self.acumulado)
        return self.valor_actual

    def calcular_resultado(self) -> str:
        if self.operador_pendiente is None or self.acumulado is None:
            return self.valor_actual

        try:
            actual = self._to_float(self.valor_actual)
            resultado = self._aplicar_operacion(self.acumulado, actual, self.operador_pendiente)
        finally:
            self.operador_pendiente = None
            self.acumulado = None

        self.valor_actual = self._formatear(resultado)
        self.limpiar_en_siguiente = True
        return self.valor_actual

    def cambiar_signo(self) -> str:
        if self.valor_actual.startswith("-"):
            self.valor_actual = self.valor_actual[1:]
        else:
            if self.valor_actual != "0":
                self.valor_actual = "-" + self.valor_actual
        return self.valor_actual

    def porcentaje(self) -> str:
        try:
            v = self._to_float(self.valor_actual) / 100.0
        except ValueError:
            v = 0.0
        self.valor_actual = self._formatear(v)
        return self.valor_actual

    def _formatear(self, numero: float | int | None) -> str:
        if numero is None:
            return "0"
        txt = f"{numero:.10g}"
        if txt in ("-0", "-0.0"):
            return "0"
        return txt
