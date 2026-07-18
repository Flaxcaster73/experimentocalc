"""
Calculadora Web - Backend con Flask
-------------------------------------
Este archivo es el "cerebro" de la app: recibe los datos que el usuario
mete en la página HTML, hace el cálculo en Python, y regresa el resultado.

Para correrlo localmente:
    pip install -r requirements.txt
    python app.py
Luego abre: http://127.0.0.1:5000
"""

import io
import base64

import matplotlib
matplotlib.use("Agg")  # necesario para generar gráficas sin pantalla (en un servidor)
import matplotlib.pyplot as plt
import numpy as np

from flask import Flask, render_template, request, jsonify

app = Flask(__name__)


# ---------------------------------------------------------------------
# Aquí va TU lógica de Python (la que ya tenías hecha).
# Solo la separamos en funciones para poder llamarlas desde la página web.
# ---------------------------------------------------------------------

def calcular(a, b, operacion):
    """Operaciones básicas de la calculadora."""
    if operacion == "sumar":
        return a + b
    elif operacion == "restar":
        return a - b
    elif operacion == "multiplicar":
        return a * b
    elif operacion == "dividir":
        if b == 0:
            raise ValueError("No se puede dividir entre cero")
        return a / b
    elif operacion == "potencia":
        return a ** b
    else:
        raise ValueError("Operación no reconocida")


def generar_grafica(a, b, c):
    """
    Ejemplo de una función que genera una gráfica (como mencionaste,
    ejercicios matemáticos con gráficas). Grafica y = a*x^2 + b*x + c
    y regresa la imagen como texto base64 para mostrarla en el HTML.
    """
    x = np.linspace(-10, 10, 400)
    y = a * x**2 + b * x + c

    fig, ax = plt.subplots(figsize=(5, 3.5))
    ax.plot(x, y, color="#E8B94F", linewidth=2.5)
    ax.axhline(0, color="#F5F3E7", linewidth=0.8, alpha=0.4)
    ax.axvline(0, color="#F5F3E7", linewidth=0.8, alpha=0.4)
    ax.set_facecolor("#1E3A2F")
    fig.patch.set_facecolor("#1E3A2F")
    ax.tick_params(colors="#F5F3E7")
    for spine in ax.spines.values():
        spine.set_color("#F5F3E7")
    ax.set_title(f"y = {a}x² + {b}x + {c}", color="#F5F3E7")

    buffer = io.BytesIO()
    fig.savefig(buffer, format="png", bbox_inches="tight")
    plt.close(fig)
    buffer.seek(0)
    imagen_base64 = base64.b64encode(buffer.read()).decode("utf-8")
    return imagen_base64


# ---------------------------------------------------------------------
# Rutas (endpoints): las "puertas" por las que la página web habla con Python
# ---------------------------------------------------------------------

@app.route("/")
def home():
    """Muestra la página principal (el HTML)."""
    return render_template("index.html")


@app.route("/api/calcular", methods=["POST"])
def api_calcular():
    """Recibe los números del usuario y regresa el resultado en JSON."""
    datos = request.get_json()
    try:
        a = float(datos.get("a"))
        b = float(datos.get("b"))
        operacion = datos.get("operacion")
        resultado = calcular(a, b, operacion)
        return jsonify({"ok": True, "resultado": resultado})
    except Exception as e:
        return jsonify({"ok": False, "error": str(e)}), 400


@app.route("/api/graficar", methods=["POST"])
def api_graficar():
    """Recibe a, b, c y regresa una gráfica de la parábola como imagen."""
    datos = request.get_json()
    try:
        a = float(datos.get("a", 0))
        b = float(datos.get("b", 0))
        c = float(datos.get("c", 0))
        imagen_base64 = generar_grafica(a, b, c)
        return jsonify({"ok": True, "imagen": imagen_base64})
    except Exception as e:
        return jsonify({"ok": False, "error": str(e)}), 400


if __name__ == "__main__":
    # debug=True solo para pruebas locales; en el servidor real se quita
    app.run(debug=True)
