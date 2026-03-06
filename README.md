# 🤖 Asistente Personal - Aplicación Web con Flask

Asistente personal interactivo que combina comandos para abrir aplicaciones de Windows con respuestas de IA usando Claude.

## 🚀 Características

- **Interfaz de chat moderna** con tema oscuro y diseño responsivo
- **Botones rápidos** para abrir apps comunes (Calculadora, Navegador, Bloc de Notas, Explorador, Paint, Terminal)
- **Comandos de voz natural** para abrir aplicaciones (ej: "abrir calculadora", "abre el navegador")
- **Respuestas inteligentes** usando la API de Claude Anthropic para preguntas generales
- **Historial de conversación** que mantiene contexto
- **Indicadores visuales** para comandos exitosos, errores y respuestas de IA

## 📋 Requisitos Previos

- Python 3.8+
- Una clave API de Anthropic (obtén la tuya en https://console.anthropic.com)

## 🔧 Instalación

1. **Instalar dependencias:**
```bash
pip install -r requirements.txt
```

2. **Configurar la API key de Anthropic:**
```bash
# En Windows (PowerShell)
$env:ANTHROPIC_API_KEY="tu-clave-api-aqui"

# O en CMD
set ANTHROPIC_API_KEY=tu-clave-api-aqui

# O crear un archivo .env (recomendado para desarrollo)
```

## ▶️ Ejecutar la Aplicación

```bash
python app.py
```

Luego abre tu navegador en: **http://localhost:5000**

## 💬 Cómo Usar

### Comandos para Abrir Aplicaciones

La app reconoce estos patrones:
- "**abrir** [app]"
- "**abre** [app]"
- "**ejecutar** [app]"
- "**lanzar** [app]"

### Aplicaciones Disponibles

| Comando | Aplicación |
|---------|-----------|
| calculadora, calc | Calculadora |
| navegador, chrome, browser | Navegador Web |
| bloc de notas, notepad | Bloc de Notas |
| explorador, archivos | Explorador de Archivos |
| paint | Paint |
| cmd, terminal | Símbolo del Sistema |
| powershell | PowerShell |
| word | Microsoft Word |
| excel | Microsoft Excel |
| configuracion, config | Configuración de Windows |
| administrador de tareas | Task Manager |

### Ejemplos de Uso

```
Usuario: "abrir calculadora"
Bot: "✓ Abriendo Calculadora para ti..."

Usuario: "¿Cuál es la capital de Francia?"
Bot: "La capital de Francia es París, una de las ciudades más hermosas..."

Usuario: "abre el navegador"
Bot: "✓ Abriendo Navegador para ti..."
```

## 🎨 Personalización

Puedes editar `templates/index.html` para:
- Cambiar colores y temas
- Agregar o eliminar botones rápidos
- Modificar estilos CSS

Puedes editar `app.py` para:
- Agregar nuevas aplicaciones al diccionario `COMANDOS`
- Cambiar el modelo de Claude
- Personalizar las instrucciones del sistema

## 📝 Estructura del Proyecto

```
Proyecto X/
├── app.py                 # Servidor Flask y lógica principal
├── templates/
│   └── index.html        # Interfaz web
├── requirements.txt      # Dependencias Python
└── README.md            # Este archivo
```

## 🔐 Seguridad

- La clave API se debe configurar como variable de entorno (nunca en el código)
- La aplicación solo ejecuta comandos pre-configurados
- Todas las entradas se validan antes de procesarse

## 🐛 Solución de Problemas

### Error: `ANTHROPIC_API_KEY not set`
Asegúrate de haber configurado la variable de entorno con tu clave API válida.

### Error: `Port 5000 already in use`
Cambiar el puerto en `app.py` línea 115:
```python
app.run(host="localhost", port=5001, debug=True)  # Cambiar 5000 a 5001
```

### Las aplicaciones no abren
Algunos programas requieren la ruta completa. Edita `COMANDOS` en `app.py` para agregar la ruta.

## 📚 Documentación Adicional

- [Documentación de Flask](https://flask.palletsprojects.com/)
- [API de Anthropic](https://docs.anthropic.com/)
- [SDK de Python para Anthropic](https://github.com/anthropics/anthropic-sdk-python)

## 📄 Licencia

Proyecto educativo. Úsalo libremente.

---

**¡Diviértete con tu asistente personal! 🚀**
