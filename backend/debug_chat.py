import asyncio
import sys
import os

# Add backend directory to sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from main import chat_with_max, Message

async def test():
    print("--- INICIANDO TEST DE ANTIGRAVITY ---")
    
    # Test message
    msg = Message(user_id="test_user", text="Hola, busco comida para perros")
    
    print(f"Enviando mensaje: {msg.text}")
    try:
        response = await chat_with_max(msg)
        print("\n--- RESPUESTA RECIBIDA ---")
        # Safe print for windows console
        safe_response = response['response'].encode('cp1252', errors='ignore').decode('cp1252')
        print(f"Respuesta (safe): {safe_response}")
        print(f"Escalado: {response['escalated']}")
    except Exception as e:
        print(f"\n[CRITICAL ERROR] El test falló: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test())
