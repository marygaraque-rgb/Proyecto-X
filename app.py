import subprocess
import webbrowser
from flask import Flask, render_template, request, jsonify
import os

app = Flask(__name__)

# Comandos disponibles para abrir aplicaciones
COMANDOS = {
    "calculadora": {"exe": "calc.exe", "nombre": "Calculadora"},
    "calc": {"exe": "calc.exe", "nombre": "Calculadora"},
    "navegador": {"exe": None, "nombre": "Navegador", "web": True},
    "chrome": {"exe": None, "nombre": "Navegador", "web": True},
    "browser": {"exe": None, "nombre": "Navegador", "web": True},
    "bloc de notas": {"exe": "notepad.exe", "nombre": "Bloc de notas"},
    "notepad": {"exe": "notepad.exe", "nombre": "Bloc de notas"},
    "explorador": {"exe": "explorer.exe", "nombre": "Explorador de archivos"},
    "archivos": {"exe": "explorer.exe", "nombre": "Explorador de archivos"},
    "explorer": {"exe": "explorer.exe", "nombre": "Explorador de archivos"},
    "paint": {"exe": "mspaint.exe", "nombre": "Paint"},
    "cmd": {"exe": "cmd.exe", "nombre": "Símbolo del sistema"},
    "terminal": {"exe": "cmd.exe", "nombre": "Símbolo del sistema"},
    "powershell": {"exe": "powershell.exe", "nombre": "PowerShell"},
    "configuracion": {"exe": "ms-settings:", "nombre": "Configuración", "uri": True},
    "config": {"exe": "ms-settings:", "nombre": "Configuración", "uri": True},
    "panel de control": {"exe": "control.exe", "nombre": "Panel de control"},
    "administrador de tareas": {"exe": "taskmgr.exe", "nombre": "Administrador de tareas"},
    "tareas": {"exe": "taskmgr.exe", "nombre": "Administrador de tareas"},
    "word": {"exe": "winword.exe", "nombre": "Microsoft Word"},
    "excel": {"exe": "excel.exe", "nombre": "Microsoft Excel"},
}


def detectar_comando(mensaje: str):
    """Detecta si el mensaje contiene un comando para abrir una aplicación."""
    texto = mensaje.lower().strip()

    # Quitar prefijos comunes
    for prefijo in ["abrir ", "abre ", "ejecutar ", "ejecuta ", "lanzar ", "lanza ", "abreme ", "abrí ", "open "]:
        if texto.startswith(prefijo):
            texto = texto[len(prefijo):].strip()
            break
    else:
        return None  # No es un comando de abrir

    # Buscar la app en el diccionario
    for clave, info in COMANDOS.items():
        if clave in texto:
            return info
    return None


def abrir_aplicacion(info: dict) -> str:
    """Abre la aplicación y devuelve un mensaje de confirmación."""
    try:
        if info.get("web"):
            webbrowser.open("https://www.google.com")
        elif info.get("uri"):
            os.startfile(info["exe"])
        else:
            subprocess.Popen(info["exe"], shell=True)
        return f"Abriendo {info['nombre']} para ti..."
    except Exception as e:
        return f"No pude abrir {info['nombre']}: {str(e)}"


def responder_pregunta(mensaje: str) -> str:
    """Responde a preguntas que no son comandos."""
    respuestas = [
        "Por ahora solo puedo abrir aplicaciones de Windows. 💻",
        "Pronto tendré respuestas inteligentes para tus preguntas. ¡Mantente atento! 🚀",
        "Usa los botones rápidos o escribe comandos como 'abrir calculadora' para que pueda ayudarte.",
    ]
    return respuestas[0]


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/comando", methods=["POST"])
def procesar_comando():
    datos = request.get_json()
    mensaje = datos.get("mensaje", "").strip()

    if not mensaje:
        return jsonify({"respuesta": "No recibí ningún mensaje.", "tipo": "error"})

    # Verificar si es un comando para abrir una app
    info = detectar_comando(mensaje)
    if info:
        respuesta = abrir_aplicacion(info)
        return jsonify({"respuesta": respuesta, "tipo": "comando"})

    # Si no es un comando, responder mensaje amigable
    respuesta = responder_pregunta(mensaje)
    return jsonify({"respuesta": respuesta, "tipo": "ia"})


if __name__ == "__main__":
    print("=== Asistente Personal ===")
    print("Servidor corriendo en http://localhost:5000")
    print("Presiona Ctrl+C para detener")
    app.run(host="localhost", port=5000, debug=True)
