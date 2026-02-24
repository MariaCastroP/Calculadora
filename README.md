# Calculadora (Tkinter, POO)

Calculadora gráfica hecha en **Python** usando **Tkinter** y **Programación Orientada a Objetos**
(patrón MVC: `modelo`, `vista`, `controlador`).

## Requisitos
- Python 3.10 o superior
- Tkinter (incluido por defecto en Windows y macOS; en Linux puede requerir `python3-tk`)

### Instalar Tkinter en Linux Debian/Ubuntu
```bash
sudo apt-get update
sudo apt-get install -y python3-tk
```

## Ejecución (local)
```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

python main.py
```

> **Nota**: GitHub (web), Actions o la terminal de Codespaces no muestran ventanas de Tkinter.
> Ejecuta la app **localmente** para ver la GUI.

## Estructura
```
src/
  calculadora/
    __init__.py
    modelo.py
    vista.py
    controlador.py
main.py
tests/
  test_modelo.py
.github/workflows/ci.yml
```

## Pruebas (sólo lógica, sin GUI)
```bash
pip install -e .
pip install pytest
pytest
```
