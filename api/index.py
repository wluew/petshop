from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import json
import os
import requests

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

# --- Configuración de IA (Groq y Google Gemini via REST) ---
GROQ_CLIENT = None

# 1. Configurar Groq
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if GROQ_API_KEY and len(GROQ_API_KEY) > 10:
    try:
        from groq import Groq
        GROQ_CLIENT = Groq(api_key=GROQ_API_KEY)
        print("[INFO] IA: Cliente Groq inicializado.")
    except Exception as e:
        print(f"[ERROR] No se pudo inicializar Groq: {e}")

# 2. Función para Gemini vía REST (Ahorra ~50MB al no usar el SDK)
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

def call_gemini_rest(prompt, system_instruction):
    if not GOOGLE_API_KEY:
        return None
    try:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={GOOGLE_API_KEY}"
        headers = {'Content-Type': 'application/json'}
        payload = {
            "contents": [
                {"role": "user", "parts": [{"text": system_instruction}]},
                {"role": "model", "parts": [{"text": "Entendido. Soy Max."}]},
                {"role": "user", "parts": [{"text": prompt}]}
            ],
            "generationConfig": {
                "temperature": 0.7,
                "maxOutputTokens": 400,
            }
        }
        response = requests.post(url, headers=headers, json=payload, timeout=10)
        if response.status_code == 200:
            return response.json()['candidates'][0]['content']['parts'][0]['text']
        return None
    except Exception as e:
        print(f"Error Gemini REST: {e}")
        return None

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Cargar inventario
INVENTORY_PATH = os.path.join(os.getcwd(), "src", "data", "inventory.json")

def load_inventory():
    try:
        if not os.path.exists(INVENTORY_PATH):
            # Fallback path logic
            alt_path = os.path.join(os.path.dirname(__file__), "..", "src", "data", "inventory.json")
            if os.path.exists(alt_path):
                with open(alt_path, "r", encoding="utf-8") as f:
                    return json.load(f)
            return []
        with open(INVENTORY_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return []

class Message(BaseModel):
    user_id: str
    text: str

SYSTEM_PROMPT = """
Eres Max, el experto tecnológico de PetTech Caracas. 
Tu estilo es: Amigable, profesional, innovador y enfocado en el bienestar animal.
Ubicación: Las Mercedes, Caracas. Horario: Lun - Sáb, 8am - 7pm.
Métodos de pago: Pago Móvil, Binance (USDT), Zelle, Efectivo.

INVENTARIO REAL:
{inventory_content}

INSTRUCCIONES:
1. Responde de forma concisa.
2. Usa el inventario para recomendar productos.
3. Si hay emergencia médica, di: [TRIGGER: HUMAN_ALERT_PRIORITY].
"""

@app.post("/api/chat")
@app.post("/chat")
async def chat_with_max(msg: Message):
    inventory = load_inventory()
    text = msg.text.lower()
    
    inventory_subset = inventory[:40] 
    formatted_inventory = json.dumps(inventory_subset, indent=2, ensure_ascii=False)
    system_message = SYSTEM_PROMPT.format(inventory_content=formatted_inventory)
    
    max_response = ""
    ai_success = False

    # INTENTO 1: GROQ
    if GROQ_CLIENT and not ai_success:
        try:
            completion = GROQ_CLIENT.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {"role": "system", "content": system_message},
                    {"role": "user", "content": msg.text}
                ],
                temperature=0.7,
                max_tokens=400,
            )
            max_response = completion.choices[0].message.content.strip()
            ai_success = True
        except Exception:
            pass

    # INTENTO 2: GEMINI (Vía REST)
    if not ai_success and GOOGLE_API_KEY:
        res = call_gemini_rest(msg.text, system_message)
        if res:
            max_response = res.strip()
            ai_success = True

    if ai_success:
        return {"response": max_response, "escalated": "[TRIGGER: HUMAN_ALERT_PRIORITY]" in max_response}

    # RESPALDO OFFLINE
    if any(x in text for x in ["hola", "buen", "saludos"]):
        return {"response": "¡Hola! Soy Max 🐾. ¿En qué puedo ayudarte hoy?", "escalated": False}
    
    matches = []
    search_terms = [t for t in text.split() if len(t) > 3]
    for item in inventory:
        item_str = f"{item['nombre']} {item['categoria']}".lower()
        if any(term in item_str for term in search_terms):
            matches.append(f"• **{item['nombre']}** - ${item['precio']}")
    
    if matches:
        response = "🔍 **He encontrado esto:**\n\n" + "\n".join(matches[:4])
    else:
        response = "🤔 No encontré coincidencias exactas. Intenta con 'comida' o 'juguete'."

    return {"response": response, "escalated": False}
