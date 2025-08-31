Se realizo el primer test de la integracion de Zammad simulando mensajes tanto de clientes como de respuesta de Zammad:

ENDPOINTS:
    - Verificacion de estado de Zammad: `http://localhost:8000` -> Debe retornar un Status: El middleware de Zammad esta funcionando

    - Endpoint de envio de mensajes desde el cliente a Zammad: `http://localhost:8000/webhook/whatsapp` -> Debe retornar un Status: 200 OK y un JSON con la información del ticket creado en Zammad

    - Endpoint de recepcion de mensajes desde el Agente: `http://localhost:8000/webhook/zammad-reply/` -> Debe retornar un Status: 200 OK y un JSON con la información del ticket creado en Zammad