# Middleware WhatsApp ↔ Zammad (FastAPI)

Este proyecto es un ejemplo básico de integración bidireccional entre WhatsApp y Zammad usando FastAPI.

## Estructura
- `main.py`: Código principal del middleware.
- `.env` (opcional): Variables de entorno para configuración.

## Requisitos
- Python 3.8+
- FastAPI
- requests
- uvicorn

## Instalación

1. Clona el repositorio o copia la carpeta `middleware_fastapi`.
2. Instala dependencias:

```bash
pip install fastapi uvicorn requests
```

3. Configura las variables de entorno:

Crea un archivo `.env` (opcional) o exporta en tu shell:

```
ZAMMAD_URL=http://localhost:3000/api/v1
ZAMMAD_TOKEN=TU_TOKEN_DE_ZAMMAD
```

## Ejecución

```bash
uvicorn main:app --reload
```

## Endpoints

### 1. Webhook de WhatsApp
- **POST** `/webhook/whatsapp`
- Recibe mensajes entrantes de WhatsApp y los crea como tickets en Zammad.
- Ejemplo de payload:
```json
{
  "from_number": "+5491122223333",
  "to_number": "+5491111111111",
  "message": "Hola, necesito ayuda",
  "timestamp": "2025-08-30T16:00:00Z",
  "wa_message_id": "wamid.HBgM..."
}
```

### 2. Webhook de respuesta desde Zammad
- **POST** `/webhook/zammad-reply`
- Recibe respuestas desde Zammad y las envía a WhatsApp (simulado).
- Ejemplo de payload:
```json
{
  "ticket_id": 123,
  "message": "¡Hola! ¿En qué puedo ayudarte?"
}
```

## Notas
- Para producción, deberás conectar realmente con la API de WhatsApp Business (Meta) o un proveedor como Twilio.
- Este ejemplo es un punto de partida y debe ser adaptado a las reglas de negocio y seguridad de tu cliente.

## Seguridad
- Usa HTTPS en producción.
- Protege los endpoints con autenticación si es necesario.

---

¿Dudas o necesitas ayuda para extender la funcionalidad? ¡Contáctanos!
