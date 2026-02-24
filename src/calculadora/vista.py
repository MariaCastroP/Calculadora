import tkinter as tk
from tkinter import ttk

class CalculadoraVista(ttk.Frame):
    """Vista con Tkinter. Expone callbacks conectados por el controlador."""

    def __init__(self, master: tk.Tk):
        super().__init__(master, padding=10)
        self.master.title("Calculadora (Tkinter, POO)")
        self.master.resizable(False, False)

        style = ttk.Style()
        style.configure("Display.TEntry", font=("Segoe UI", 20))
        style.configure("Num.TButton", font=("Segoe UI", 14), padding=6)
        style.configure("Op.TButton", font=("Segoe UI", 14), padding=6)

        self._var_display = tk.StringVar(value="0")
        self.txt_display = ttk.Entry(self, textvariable=self._var_display,
                                     justify="right", width=18, style="Display.TEntry")
        self.txt_display.grid(row=0, column=0, columnspan=4, sticky="ew", pady=(0, 10))
        self.txt_display.state(["readonly"])
        self.columnconfigure((0, 1, 2, 3), weight=1)

        filas = [
            [("C", "op"), ("±", "op"),  ("%", "op"),  ("/", "op")],
            [("7", "num"), ("8", "num"), ("9", "num"), ("*", "op")],
            [("4", "num"), ("5", "num"), ("6", "num"), ("-", "op")],
            [("1", "num"), ("2", "num"), ("3", "num"), ("+", "op")],
            [("0", "num2"), (".", "num"), ("=", "op2")],
        ]

        self._handlers = {
            "on_digit": None,
            "on_operator": None,
            "on_equals": None,
            "on_clear": None,
            "on_toggle_sign": None,
            "on_percent": None,
        }

        for r, fila in enumerate(filas, start=1):
            c = 0
            for etiqueta, tipo in fila:
                if tipo == "num2":
                    btn = ttk.Button(self, text=etiqueta, style="Num.TButton")
                    btn.grid(row=r, column=c, columnspan=2, sticky="nsew", padx=4, pady=4)
                    self.grid_columnconfigure(c, weight=1)
                    self.grid_columnconfigure(c + 1, weight=1)
                    btn.configure(command=lambda e=etiqueta: self._emit_digit(e))
                    c += 2
                    continue

                style_name = "Num.TButton" if "num" in tipo else "Op.TButton"
                btn = ttk.Button(self, text=etiqueta, style=style_name)
                btn.grid(row=r, column=c, sticky="nsew", padx=4, pady=4)
                self.grid_columnconfigure(c, weight=1)

                if etiqueta.isdigit() or etiqueta == ".":
                    btn.configure(command=lambda e=etiqueta: self._emit_digit(e))
                elif etiqueta in {"+", "-", "*", "/"}:
                    btn.configure(command=lambda e=etiqueta: self._emit_operator(e))
                elif etiqueta == "=":
                    btn.configure(command=self._emit_equals)
                elif etiqueta == "C":
                    btn.configure(command=self._emit_clear)
                elif etiqueta == "±":
                    btn.configure(command=self._emit_toggle_sign)
                elif etiqueta == "%":
                    btn.configure(command=self._emit_percent)

                c += 1

        self.pack()

    def set_handlers(self, **handlers):
        self._handlers.update({k: v for k, v in handlers.items() if k in self._handlers})

    def set_display(self, texto: str):
        self._var_display.set(texto)

    def _emit_digit(self, valor: str):
        if self._handlers["on_digit"]:
            self._handlers["on_digit"](valor)

    def _emit_operator(self, operador: str):
        if self._handlers["on_operator"]:
            self._handlers["on_operator"](operador)

    def _emit_equals(self):
        if self._handlers["on_equals"]:
            self._handlers["on_equals"]()

    def _emit_clear(self):
        if self._handlers["on_clear"]:
            self._handlers["on_clear"]()

    def _emit_toggle_sign(self):
        if self._handlers["on_toggle_sign"]:
            self._handlers["on_toggle_sign"]()

    def _emit_percent(self):
        if self._handlers["on_percent"]:
            self._handlers["on_percent"]()
