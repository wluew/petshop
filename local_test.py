import requests
try:
    r = requests.post("http://localhost:8000/chat", json={"user_id": "test", "text": "hola"})
    print(r.status_code)
    print(r.json())
except Exception as e:
    print(e)
