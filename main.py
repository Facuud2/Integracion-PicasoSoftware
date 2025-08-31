# main.py
import os
from fastapi import FastAPI, Request
from dotenv import load_dotenv
# import requests
import json

# Cargar variables de entorno desde el archivo .env
load_dotenv()

app = FastAPI()

# Obtener configuración desde las variables de entorno
ZAMMAD_URL = os.getenv("ZAMMAD_URL")
ZAMMAD_TOKEN = os.getenv("ZAMMAD_TOKEN")

# User -> Zammad
@app.get("/")
def read_root():
    return {"Status": "Middleware de WhatsApp-Zammad está funcionando"}

@app.post("/webhook/whatsapp")
async def webhook_whatsapp(request: Request):
    payload = await request.json()
    print("--- Webhook de WhatsApp Recibido ---")
    print(json.dumps(payload, indent=2))

    # Lógica para crear el ticket en Zammad (a desarrollar)
    print(f"URL de Zammad: {ZAMMAD_URL}")
    print("Creando ticket en Zammad...")
    # Aquí irá la llamada real a la API de Zammad

    return {"status": "recibido_y_procesando"}


# Falta el endpoint de la salida de Zammad al tecnico

# Falta el endpoint de la entrada del tecnico a zammad


# Zammad -> User
@app.post("/webhook/zammad-reply")
async def webhook_zammad_reply(request: Request):
    payload = await request.json()
    print("--- Webhook de Zammad Recibido ---")
    print(json.dumps(payload, indent=2))

    # Lógica para enviar la respuesta a WhatsApp (a desarrollar)
    print("Enviando respuesta a WhatsApp (simulado)...")

    return {"status": "respuesta_enviada_a_whatsapp"}