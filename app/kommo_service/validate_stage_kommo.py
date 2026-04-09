import os
import aiofiles
import aiohttp
import base64
import requests
from fastapi import FastAPI, Request
from dotenv import load_dotenv

load_dotenv()

# 2) Enviar imagen a OpenAI GPT-4o con visión
def validate_stage_kommo(lead_id):
    print("🚀 Iniciando validate_stage_kommo")
    print(f"➡️ lead_id recibido: {lead_id}")

    token = os.getenv("TOKEN_KOMMO")
    subdomain = os.getenv("SUBDOMAIN_KOMMO")

    print(f"🔑 TOKEN_KOMMO existe?: {'SI' if token else 'NO'}")
    print(f"🌐 SUBDOMAIN_KOMMO: {subdomain}")

    if not token or not subdomain:
        print("❌ Faltan variables de entorno")
        raise ValueError("TOKEN_KOMMO o SUBDOMAIN_KOMMO no está definida")

    url = f"https://{subdomain}.kommo.com/api/v4/leads/{lead_id}"
    print(f"🌍 URL Kommo: {url}")

    headers = {
        "accept": "application/json",
        "Authorization": f"Bearer {token}"
    }

    print("📡 Enviando request a Kommo...")
    response = requests.get(url, headers=headers)

    print(f"📥 Status code recibido: {response.status_code}")

    if response.status_code != 200:
        print("❌ Error al obtener el lead")
        print(f"🧾 Response text: {response.text}")
        raise Exception(f"Error al obtener el lead: {response.text}")

    print("✅ Respuesta OK, parseando JSON...")
    data = response.json()

    print("📦 Data completa del lead:")
    print(data)

    status_id = data.get("status_id")
    pipeline_id = data.get("pipeline_id")
    custom_fields = data.get("custom_fields_values", [])

    print(f"📌 status_id: {status_id}")
    print(f"📌 pipeline_id: {pipeline_id}")

    # 🔹 Validar custom field 1827282 en true
    custom_field_ok = False
    for field in custom_fields:
        if field.get("field_id") == 1827282:
            values = field.get("values", [])
            if values:
                raw_value = values[0].get("value")
                custom_field_ok = str(raw_value).strip().lower() in ["true", "1", "si", "sí"]
            break

    print(f"✅ custom_field 1827282 en true?: {custom_field_ok}")

    # 🔹 Validar stage
    stage_ok = status_id in [103668075]
    print(f"✅ Stage válido?: {stage_ok}")

    result = stage_ok and custom_field_ok
    print(f"🎯 RESULTADO FINAL (return): {result}")

    print("🏁 Fin validate_stage_kommo\n")

    return result
