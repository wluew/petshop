# 🚀 Inicio Rápido - PetTech

## ⚡ 3 Pasos para Empezar

### 1️⃣ Configuración Inicial (Solo la primera vez)

```bash
# Ejecuta el script de configuración
setup.bat
```

Esto instalará:
- ✅ Dependencias de Node.js
- ✅ Entorno virtual de Python
- ✅ Dependencias de Python
- ✅ Archivo .env

### 2️⃣ Configurar API Key

Edita el archivo `backend/.env`:

```env
GROQ_API_KEY=tu_api_key_aqui
```

🔑 **Obtén tu API key gratis:** https://console.groq.com

### 3️⃣ Iniciar el Proyecto

**Opción A: Automático (Recomendado)**

```bash
# Terminal 1
start-backend.bat

# Terminal 2
start-frontend.bat
```

**Opción B: Manual**

```bash
# Terminal 1 - Backend
cd backend
venv\Scripts\activate
python main.py

# Terminal 2 - Frontend
npm run dev
```

---

## 🌐 URLs de Acceso

- **Frontend:** http://localhost:5173
- **Backend API:** http://localhost:8000
- **API Docs:** http://localhost:8000/docs

---

## ✅ Verificación

1. Abre http://localhost:5173
2. Haz clic en el botón de chat (esquina inferior derecha)
3. Envía un mensaje: "Hola Max"
4. Si responde, ¡todo está funcionando! 🎉

---

## ❓ Problemas Comunes

### El chatbot no responde
- ✅ Verifica que el backend esté corriendo
- ✅ Revisa que la API key esté en `backend/.env`
- ✅ Mira la consola del navegador (F12)

### Error al instalar dependencias
- ✅ Asegúrate de tener Node.js 16+ instalado
- ✅ Asegúrate de tener Python 3.8+ instalado
- ✅ Ejecuta como administrador si es necesario

### El backend no inicia
- ✅ Verifica que el entorno virtual esté activado
- ✅ Reinstala dependencias: `pip install -r requirements.txt`
- ✅ Revisa que el archivo `inventory.json` exista

---

## 📚 Más Información

- **Documentación completa:** `README.md`
- **Lista de correcciones:** `CORRECCIONES.md`
- **Resumen del proyecto:** `RESUMEN.md`

---

**¡Listo para desarrollar! 🚀**
