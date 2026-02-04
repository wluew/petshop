import requests
import json

def test_chat(text):
    print(f"\n--- Enviando: '{text}' ---")
    try:
        response = requests.post(
            "http://localhost:8000/chat",
            json={"user_id": "test", "text": text}
        )
        if response.status_code == 200:
            data = response.json()
            print(f"Respuesta: {data['response']}")
            print(f"Escalado: {data['escalated']}")
        else:
            print(f"Error HTTP {response.status_code}: {response.text}")
    except Exception as e:
        print(f"Error de conexión: {e}")

if __name__ == "__main__":
    test_chat("Hola Max, ¿qué juguetes tienes?")
    test_chat("dame precio de la comida")
