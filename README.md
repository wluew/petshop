# 🐾 PetTech Caracas

**Ecosistema digital completo para tienda de mascotas con tecnología inteligente**

## 📋 Descripción

PetTech es una plataforma e-commerce moderna para productos tecnológicos y premium para mascotas. Incluye:

- ✨ **Frontend moderno** con React + Vite
- 🤖 **Chatbot inteligente** con IA (Groq API)
- 🛒 **Catálogo dinámico** de productos
- 💬 **Integración WhatsApp** para soporte

## 🚀 Instalación

### Requisitos Previos

- Node.js (v16 o superior)
- Python 3.8+
- npm o yarn

### 1. Instalar dependencias del Frontend

```bash
npm install
```

### 2. Instalar dependencias del Backend

```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate

pip install -r requirements.txt
```

### 3. Configurar variables de entorno

Crea o edita el archivo `backend/.env`:

```env
GROQ_API_KEY=tu_api_key_aqui
```

> **Nota:** Obtén tu API key gratuita en [console.groq.com](https://console.groq.com)

## 🎯 Uso

### Ejecutar el proyecto completo

**Terminal 1 - Backend:**
```bash
cd backend
venv\Scripts\activate  # Windows
python main.py
```

El backend estará disponible en: `http://localhost:8000`

**Terminal 2 - Frontend:**
```bash
npm run dev
```

El frontend estará disponible en: `http://localhost:5173`

## 📁 Estructura del Proyecto

```
petshop/
├── backend/
│   ├── main.py              # API FastAPI
│   ├── requirements.txt     # Dependencias Python
│   ├── .env                 # Variables de entorno
│   └── test_groq.py        # Test de conexión Groq
├── src/
│   ├── App.jsx             # Componente principal
│   ├── App.css             # Estilos principales
│   ├── data/
│   │   └── inventory.json  # Catálogo de productos
│   └── main.jsx            # Punto de entrada
├── index.html              # HTML base
└── package.json            # Dependencias Node
```

## 🛠️ Tecnologías

### Frontend
- **React 19** - Framework UI
- **Vite** - Build tool
- **Framer Motion** - Animaciones
- **Lucide React** - Iconos

### Backend
- **FastAPI** - Framework web Python
- **Groq API** - IA conversacional
- **Python-dotenv** - Gestión de variables de entorno

## 🤖 Características del Chatbot

El chatbot "Max" puede:

- ✅ Responder preguntas sobre productos del inventario
- ✅ Informar sobre métodos de pago
- ✅ Proporcionar ubicación y horarios
- ✅ Detectar emergencias médicas y escalar a humano
- ✅ Funcionar en modo offline (respuestas básicas)

## 🔧 Solución de Problemas

### El chatbot no responde

1. Verifica que el backend esté ejecutándose en `http://localhost:8000`
2. Comprueba que la API key de Groq esté configurada en `.env`
3. Revisa la consola del navegador para errores

### Error de CORS

El backend ya tiene CORS configurado para permitir todas las conexiones. Si persiste el error, verifica que ambos servidores estén corriendo.

### Productos no se muestran

Verifica que el archivo `src/data/inventory.json` exista y tenga formato JSON válido.

## 📝 Personalización

### Agregar productos

Edita `src/data/inventory.json`:

```json
{
  "id": 5,
  "nombre": "Nuevo Producto",
  "categoria": "Salud",
  "precio": 99.99,
  "stock": 10,
  "imagen": "https://...",
  "descripcion": "Descripción del producto"
}
```

### Modificar el chatbot

Edita el `SYSTEM_PROMPT` en `backend/main.py` para cambiar la personalidad o instrucciones del chatbot.

## 🎨 Diseño

El diseño utiliza:
- **Paleta de colores**: Cyan (#5ce1e6) como color primario
- **Tipografía**: Outfit (Google Fonts)
- **Efectos**: Glassmorphism, animaciones suaves
- **Responsive**: Adaptado para móviles y desktop

## 📄 Licencia

Este proyecto es de código abierto y está disponible bajo la licencia MIT.

## 👨‍💻 Autor

Desarrollado para PetTech Caracas - Tecnología para el Mejor Amigo

---

**¿Necesitas ayuda?** Abre un issue o contacta al equipo de desarrollo.
