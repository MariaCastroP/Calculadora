import sys
import pathlib
import tkinter as tk

# Permitir importar desde ./src sin instalación previa
sys.path.append(str(pathlib.Path(__file__).parent / "src"))

from calculadora.controlador import CalculadoraControlador

def main():
    root = tk.Tk()
    CalculadoraControlador(root)
    root.mainloop()

if __name__ == "__main__":
    main()
