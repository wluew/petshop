# PetTech Ecosystem - Guía de Inicio

Este proyecto es un ecosistema digital completo para **PetTech**.

## 🚀 Componentes

1.  **Frontend (React + Vite):** Tienda virtual moderna con catálogo dinámico y chat interactivo.
2.  **Backend (Python + FastAPI):** Cerebro del chatbot "Max" con lógica de inventario y detección de emergencias.

## 🛠 Cómo ejecutar

### 1. Iniciar el Frontend
```bash
npm install
npm run dev
```

### 2. Iniciar el Backend
```bash
cd backend
python -m venv venv
# Windows:
.\venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

pip install -r requirements.txt
python main.py
```

## 🤖 Persona del Chatbot: "Max"
Max es un experto tecnológico amigable. Puede responder sobre:
- Disponibilidad de productos.
- Métodos de pago (Pago Móvil, Binance, Zelle, Cash).
- Ubicación (Las Mercedes).
- Horarios de atención.

### 🚨 Escalado Humano
Si el usuario menciona emergencias médicas o muestra alta frustración, Max activará el protocolo: `[TRIGGER: HUMAN_ALERT_PRIORITY]`.
