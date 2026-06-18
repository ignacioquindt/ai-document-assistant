# AI Document Assistant

API REST para procesar documentos PDF o texto con IA. Genera resúmenes automáticos y responde preguntas sobre el contenido en español.

**Stack:** Python · FastAPI · Groq (LLaMA 3.3 70B) · HTML/CSS/JS

---

## Funcionalidades

- Subir documentos PDF o TXT mediante drag & drop
- Resumen automático del contenido generado con IA
- Chat interactivo para hacer preguntas sobre el documento
- Respuestas en español
- Arquitectura limpia con separación de rutas, servicios y modelos

---

## Estructura del proyecto

```
ai-document-assistant/
├── app/
│   ├── main.py                      # Aplicación FastAPI + CORS
│   ├── routes/
│   │   └── documents.py             # Endpoints de la API
│   ├── services/
│   │   └── document_service.py      # Lógica de negocio + Groq
│   └── models/
│       └── schemas.py               # Modelos Pydantic
├── frontend/
│   └── index.html                   # Interfaz web
├── requirements.txt
├── .env.example
├── run.py
└── README.md
```

---

## Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/tu-usuario/ai-document-assistant
cd ai-document-assistant
```

### 2. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 3. Obtener API Key de Groq (gratis, sin tarjeta)

1. Registrarse en [console.groq.com](https://console.groq.com)
2. Ir a **API Keys** → **Create API Key**
3. Copiar la key generada

### 4. Configurar variables de entorno

```bash
cp .env.example .env
```

Editar `.env` y pegar la key:

```
GROQ_API_KEY=gsk_tu_key_aqui
```

### 5. Ejecutar el servidor

```bash
python run.py
```

Servidor disponible en: `http://localhost:8000`
Documentación de la API: `http://localhost:8000/docs`

---

## Uso

Abrí `frontend/index.html` en el navegador:

1. **Subir documento** — arrastrá o seleccioná un PDF o TXT
2. **Resumen automático** — la IA genera un resumen al instante
3. **Chat** — hacé preguntas sobre el contenido del documento

---

## Endpoints

| Método | Ruta | Descripción |
|--------|------|-------------|
| `POST` | `/api/v1/documents/upload` | Sube un documento y genera resumen |
| `POST` | `/api/v1/documents/ask` | Pregunta sobre un documento cargado |
| `GET` | `/api/v1/documents/health` | Health check |

### Ejemplo con curl

```bash
# Subir documento
curl -X POST http://localhost:8000/api/v1/documents/upload \
  -F "file=@mi_documento.pdf"

# Hacer una pregunta
curl -X POST http://localhost:8000/api/v1/documents/ask \
  -H "Content-Type: application/json" \
  -d '{"document_id": "uuid-recibido", "question": "¿De qué trata el documento?"}'
```

---

## Tecnologías

- **FastAPI** — framework web para la API REST
- **Groq** — inferencia de LLaMA 3.3 70B para procesamiento de texto
- **PyPDF2** — extracción de texto desde PDFs
- **Pydantic** — validación de datos
- **Uvicorn** — servidor ASGI

---

## Notas

- Los documentos se almacenan en memoria (se pierden al reiniciar el servidor)
- El texto se trunca a 15.000 caracteres por request
- Formatos soportados: `.pdf` y `.txt`
