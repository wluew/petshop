from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import json
import os
from dotenv import load_dotenv

# Forzar la carga de .env
load_dotenv()

# --- Configuración de IA (Groq y Google Gemini) ---
# Inicializamos ambos clientes si es posible para tener redundancia

GROQ_CLIENT = None
GEMINI_MODEL = None

# 1. Configurar Groq (Prioridad 1)
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if GROQ_API_KEY and len(GROQ_API_KEY) > 10:
    try:
        from groq import Groq
        GROQ_CLIENT = Groq(api_key=GROQ_API_KEY)
        print("[INFO] IA: Cliente Groq inicializado.")
    except Exception as e:
        print(f"[ERROR] No se pudo inicializar Groq: {e}")

# 2. Configurar Google Gemini (Prioridad 2 - Respaldo)
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
if GOOGLE_API_KEY and len(GOOGLE_API_KEY) > 10:
    try:
        import google.generativeai as genai
        genai.configure(api_key=GOOGLE_API_KEY)
        # Usamos gemini-flash-latest (apunta al estable gratuito)
        # fallback para evitar quota errors en modelos preview
        GEMINI_MODEL = genai.GenerativeModel('gemini-flash-latest')
        print("[INFO] IA: Cliente Google Gemini inicializado (gemini-flash-latest).")
    except Exception as e:
        print(f"[ERROR] No se pudo inicializar Gemini: {e}")

if not GROQ_CLIENT and not GEMINI_MODEL:
    print("[AVISO] No se detectaron clientes IA validos. Se usará solo modo local.")

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Cargar inventario
INVENTORY_PATH = os.path.join(os.path.dirname(__file__), "..", "src", "data", "inventory.json")

def load_inventory():
    try:
        if not os.path.exists(INVENTORY_PATH):
            print(f"ADVERTENCIA: No se encontró el archivo de inventario en {INVENTORY_PATH}")
            return []
        
        with open(INVENTORY_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        print(f"ERROR al cargar inventario: {e}")
        return []

class Message(BaseModel):
    user_id: str
    text: str

# Prompt del Sistema
SYSTEM_PROMPT = """
Eres Max, el experto tecnológico de PetTech Caracas. 
Tu estilo es: Amigable, profesional, innovador y enfocado en el bienestar animal.
Ubicación: Las Mercedes, Caracas.
Horario: Lun - Sáb, 8am - 7pm.
Métodos de pago: Pago Móvil, Binance (USDT), Zelle, Efectivo.

INVENTARIO REAL (Usa esta información para responder sobre productos):
{inventory_content}

INSTRUCCIONES:
1. Responde de forma concisa (máximo 2 párrafos).
2. Usa el inventario para recomendar productos con sus precios.
3. Si hay emergencia médica, di: [TRIGGER: HUMAN_ALERT_PRIORITY].
4. IMPORTANTE: NO inventes productos que no estén en el inventario.
"""

@app.post("/chat")
async def chat_with_max(msg: Message):
    inventory = load_inventory()
    text = msg.text.lower()
    
    print(f"Recibido mensaje: {msg.text}")

    # Preparar contexto (común para ambas IAs)
    # Limitamos a 40 items para no exceder contexto, salvo que usemos modelos con gran ventana
    inventory_subset = inventory[:40] 
    formatted_inventory = json.dumps(inventory_subset, indent=2, ensure_ascii=False)
    system_message = SYSTEM_PROMPT.format(inventory_content=formatted_inventory)
    
    max_response = ""
    ai_success = False

    # --- INTENTO 1: GROQ ---
    if GROQ_CLIENT and not ai_success:
        try:
            print("[INTENTO] Usando Groq (llama-3.3-70b-versatile)...")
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
            print("[EXITO] Respondido por Groq")
        except Exception as e:
            print(f"[FALLO] Groq falló: {e}")
            with open("errors.log", "a", encoding="utf-8") as f:
                f.write(f"ERROR GROQ: {str(e)}\n")

    # --- INTENTO 2: GEMINI ---
    if GEMINI_MODEL and not ai_success:
        try:
            print("[INTENTO] Usando Gemini (gemini-flash-latest)...")
            chat = GEMINI_MODEL.start_chat(history=[
                {"role": "user", "parts": system_message},
                {"role": "model", "parts": "Entendido. Soy Max."}
            ])
            response = chat.send_message(msg.text)
            max_response = response.text.strip()
            ai_success = True
            print("[EXITO] Respondido por Gemini")
        except Exception as e:
            print(f"[FALLO] Gemini falló: {e}")
            with open("errors.log", "a", encoding="utf-8") as f:
                f.write(f"ERROR GEMINI: {str(e)}\n")

    if ai_success:
        return {"response": max_response, "escalated": "[TRIGGER: HUMAN_ALERT_PRIORITY]" in max_response}

    # --- INTENTO 3: MODO DE RESPALDO (Offline) ---
    print("[INFO] Entrando en modo de respaldo local (Offline)")
    
    # 1. Detección de intenciones básicas
    if any(x in text for x in ["hola", "buen", "saludos"]):
        return {"response": "¡Hola! Soy Max 🐾 de PetTech. Actualmente estoy operando en modo local por problemas de conexión, pero puedo buscar productos en nuestro catálogo. ¿Qué necesitas?", "escalated": False}
    
    if any(x in text for x in ["pago", "pagar", "precio", "costo", "zelle", "binance"]):
        return {"response": "💳 **Métodos de Pago:**\nAceptamos Pago Móvil, Binance (USDT), Zelle y Efectivo/Cash.\n\nTodos nuestros precios están en dólares pero aceptamos bolívares a la tasa del día.", "escalated": False}
        
    if any(x in text for x in ["ubicacion", "donde", "direccion", "tienda", "local"]):
        return {"response": "📍 **Nuestra Ubicación:**\nEstamos en Las Mercedes, Caracas.\nHorario: Lunes a Sábado de 8:00am a 7:00pm.", "escalated": False}
    
    if any(x in text for x in ["ayuda", "humano", "persona", "agente"]):
        return {"response": "Entiendo que necesitas atención personalizada. Un agente humano te atenderá pronto.", "escalated": True}

    # 2. Búsqueda inteligente de productos
    matches = []
    terms = text.split()
    # Filtramos palabras comunes
    stopwords = ["quiero", "tienes", "dame", "busca", "para", "el", "la", "un", "una", "que", "es"]
    search_terms = [t for t in terms if len(t) > 3 and t not in stopwords]
    
    for item in inventory:
        # Búsqueda en nombre y categoría
        item_str = f"{item['nombre']} {item['categoria']}".lower()
        if any(term in item_str for term in search_terms):
            matches.append(f"• **{item['nombre']}** - ${item['precio']}\n  _{item['descripcion']}_")
    
    if matches:
        response = "🔍 **Encontré estos productos (Modo Local):**\n\n" + "\n".join(matches[:4])
    else:
        response = "🤔 No encontré productos exactos con esa descripción en mi base de datos local. Prueba términos como **'comida'**, **'juguete'** o **'gps'**."

    return {"response": response, "escalated": False}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
