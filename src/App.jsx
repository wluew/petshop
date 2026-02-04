import React, { useState, useEffect, useRef } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { ShoppingCart, MessageCircle, MapPin, Clock, Phone, X, Send, Dog } from 'lucide-react';
import './App.css';
import inventory from './data/inventory.json';

const App = () => {
  const [filter, setFilter] = useState('Todos');
  const [isChatOpen, setIsChatOpen] = useState(false);
  const [chatMessage, setChatMessage] = useState('');
  const [chatHistory, setChatHistory] = useState([
    { role: 'assistant', text: '¡Hola! Soy Max de PetTech. ¿En qué dispositivo inteligente puedo ayudarte a configurar para tu mascota hoy?' }
  ]);

  const messagesEndRef = useRef(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(() => {
    if (isChatOpen) {
      scrollToBottom();
    }
  }, [chatHistory, isChatOpen]);

  const categories = ['Todos', 'Alimentos', 'Juguetes', 'Salud'];

  const filteredProducts = filter === 'Todos'
    ? inventory
    : inventory.filter(p => p.categoria === filter);

  const handleSendMessage = async (e) => {
    e.preventDefault();
    if (!chatMessage.trim()) return;

    const userMessage = chatMessage;
    const newHistory = [...chatHistory, { role: 'user', text: userMessage }];
    setChatHistory(newHistory);
    setChatMessage('');

    // Añadimos un mensaje de "escribiendo..." temporal
    setChatHistory(prev => [...prev, { role: 'assistant', text: '...', loading: true }]);

    try {
      const response = await fetch('/api/chat', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          user_id: 'user_123',
          text: userMessage
        }),
      });

      if (!response.ok) {
        throw new Error(`Error del servidor: ${response.status}`);
      }

      const data = await response.json();

      // Reemplazamos el "..." con la respuesta real
      setTimeout(() => {
        setChatHistory(prev => [
          ...prev.filter(m => !m.loading),
          { role: 'assistant', text: data.response }
        ]);
      }, 600); // Pequeño delay artificial para sentirlo más real
    } catch (error) {
      console.error('Error al contactar a Max:', error);

      let errorMessage = 'Lo siento, tengo problemas técnicos para responder ahora.';

      if (error.message.includes('Failed to fetch')) {
        errorMessage = '⚠️ No puedo conectarme al servidor. Asegúrate de que el backend esté ejecutándose en http://localhost:8000';
      }

      setChatHistory(prev => [
        ...prev.filter(m => !m.loading),
        { role: 'assistant', text: errorMessage }
      ]);
    }
  };

  return (
    <div className="app">
      {/* Navbar Minimalista */}
      <nav className="navbar">
        <div className="nav-logo">Pet<span>Tech</span></div>
        <div className="nav-links">
          <a href="#catalogue">Catálogo</a>
          <a href="#info">Nosotros</a>
          <button className="cart-btn"><ShoppingCart size={20} /><span>0</span></button>
        </div>
      </nav>

      {/* Hero Section */}
      <section className="hero">
        <motion.div
          initial={{ opacity: 0, y: 30 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8 }}
          className="hero-content"
        >
          <div className="hero-badge">Tecnología Animal 2026</div>
          <h1>Donde la Tecnología y el <span>Amor</span> se Encuentran</h1>
          <p>Potenciamos el bienestar de tu mascota con gadgets inteligentes y nutrición de precisión.</p>
          <div className="hero-btns">
            <button className="cta-btn primary" onClick={() => document.getElementById('catalogue').scrollIntoView({ behavior: 'smooth' })}>
              Explorar Catálogo
            </button>
            <button className="cta-btn secondary" onClick={() => setIsChatOpen(true)}>
              Hablar con Max
            </button>
          </div>
        </motion.div>

        <div className="hero-visual">
          <motion.div
            animate={{ y: [0, -20, 0] }}
            transition={{ duration: 4, repeat: Infinity, ease: "easeInOut" }}
            className="floating-img"
          >
            <Dog size={120} color="var(--primary)" strokeWidth={1} />
          </motion.div>
        </div>
      </section>

      {/* Catalogue Section First */}
      <section className="catalogue" id="catalogue">
        <div className="section-header">
          <h2 className="section-title">Nuestra Selección <span>Inteligente</span></h2>
          <div className="category-filters">
            {categories.map(cat => (
              <button
                key={cat}
                className={`filter-btn ${filter === cat ? 'active' : ''}`}
                onClick={() => setFilter(cat)}
              >
                {cat}
              </button>
            ))}
          </div>
        </div>

        <motion.div layout className="product-grid">
          <AnimatePresence mode="popLayout">
            {filteredProducts.map(product => (
              <motion.div
                layout
                initial={{ opacity: 0, scale: 0.9 }}
                animate={{ opacity: 1, scale: 1 }}
                exit={{ opacity: 0, scale: 0.9 }}
                transition={{ duration: 0.3 }}
                className="product-card"
                key={product.id}
              >
                <div className="product-img-container">
                  <img src={product.imagen} alt={product.nombre} className="product-image" onError={(e) => { e.target.src = 'https://images.unsplash.com/photo-1516734212186-a967f81ad0d7?q=80&w=600'; }} />
                  <div className="category-badge">{product.categoria}</div>
                </div>
                <div className="product-info">
                  <h3>{product.nombre}</h3>
                  <p>{product.descripcion}</p>
                  <div className="product-footer">
                    <div className="product-price">${product.precio.toFixed(2)}</div>
                    <button className="add-btn">+</button>
                  </div>
                  <div className="stock-info">Stock: {product.stock} unidades</div>
                </div>
              </motion.div>
            ))}
          </AnimatePresence>
        </motion.div>
      </section>

      {/* Info Section moved after Catalogue */}
      <section className="info-section" id="info">
        <div className="info-grid">
          <motion.div whileHover={{ scale: 1.05 }} className="info-item">
            <div className="info-icon"><Clock size={24} /></div>
            <h4>Horarios Flexibles</h4>
            <p>Lun - Sáb: 8am - 7pm</p>
          </motion.div>
          <motion.div whileHover={{ scale: 1.05 }} className="info-item">
            <div className="info-icon"><MapPin size={24} /></div>
            <h4>Showroom Tech</h4>
            <p>Las Mercedes, Caracas</p>
          </motion.div>
          <motion.div whileHover={{ scale: 1.05 }} className="info-item">
            <div className="info-icon"><Phone size={24} /></div>
            <h4>Soporte VIP</h4>
            <p>Atención por WhatsApp</p>
          </motion.div>
        </div>
      </section>

      {/* Floating Chat Widget */}
      <div className="chat-widget">
        <AnimatePresence>
          {isChatOpen && (
            <motion.div
              initial={{ opacity: 0, y: 100, scale: 0.8 }}
              animate={{ opacity: 1, y: 0, scale: 1 }}
              exit={{ opacity: 0, y: 100, scale: 0.8 }}
              className="chat-window"
              style={{ transformOrigin: 'bottom right' }}
            >
              <div className="chat-header">
                <div className="chat-user">
                  <div className="avatar">M</div>
                  <div>
                    <h6>Max Expert</h6>
                    <span>Online</span>
                  </div>
                </div>
                <button onClick={() => setIsChatOpen(false)} className="close-chat"><X size={18} /></button>
              </div>
              <div className="chat-messages">
                {chatHistory.map((h, i) => (
                  <div key={i} className={`message ${h.role} ${h.loading ? 'typing' : ''}`}>
                    {h.text}
                  </div>
                ))}
                <div ref={messagesEndRef} />
              </div>
              <div className="quick-actions">
                <button onClick={() => setChatMessage('¿Qué métodos de pago aceptan?')}>💳 Pagos</button>
                <button onClick={() => setChatMessage('¿Dónde están ubicados?')}>📍 Ubicación</button>
                <button onClick={() => setChatMessage('¿Qué comida tienen?')}>🦴 Comida</button>
              </div>
              <form onSubmit={handleSendMessage} className="chat-input-area">
                <input
                  type="text"
                  placeholder="Escribe tu mensaje..."
                  value={chatMessage}
                  onChange={(e) => setChatMessage(e.target.value)}
                  autoFocus
                />
                <button type="submit" disabled={!chatMessage.trim()}><Send size={18} /></button>
              </form>
            </motion.div>
          )}
        </AnimatePresence>

        <motion.button
          whileHover={{ scale: 1.1 }}
          whileTap={{ scale: 0.9 }}
          onClick={() => setIsChatOpen(!isChatOpen)}
          className="whatsapp-btn"
        >
          {!isChatOpen && <span className="notification-dot"></span>}
          {isChatOpen ? <X size={30} strokeWidth={2.5} /> : <MessageCircle size={30} strokeWidth={2.5} />}
        </motion.button>
      </div>

      {/* Footer */}
      <footer className="footer">
        <div className="footer-content">
          <div className="footer-brand">
            <div className="nav-logo">Pet<span>Tech</span></div>
            <p>Llevando el cuidado animal al siglo XXI.</p>
          </div>
          <div className="footer-links">
            <h6>Comunidad</h6>
            <a href="#">Instagram</a>
            <a href="#">Twitter</a>
            <a href="#">Blog Tech</a>
          </div>
        </div>
        <div className="footer-bottom">
          <p>© 2026 PetTech Caracas - Tecnología para el Mejor Amigo.</p>
        </div>
      </footer>
    </div>
  );
};

export default App;
