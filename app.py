"""
Chatbot AI con DeepSeek
Aplicación de chat inteligente con interfaz profesional
Autor: Suarez Bonahora Flavia
"""

import re
import streamlit as st
import ollama
from datetime import datetime
from typing import Optional, Dict, List


# ============================================================================
# CONFIGURACIÓN DE LA PÁGINA
# ============================================================================

def configurar_pagina():
    """Configura los parámetros iniciales de la página."""
    st.set_page_config(
        page_title="AI Chatbot - DeepSeek",
        page_icon="🤖",
        layout="wide",
        initial_sidebar_state="expanded"
    )


# ============================================================================
# ESTILOS CSS PERSONALIZADOS
# ============================================================================

def aplicar_estilos_personalizados(tema: str = "claro"):
    """Aplica estilos CSS personalizados según el tema seleccionado."""
    
    if tema == "oscuro":
        background_color = "#0E1117"
        secondary_bg = "#262730"
        text_color = "#FAFAFA"
        border_color = "#4A4A4A"
        user_msg_bg = "#1E3A5F"
        assistant_msg_bg = "#2D2D2D"
        accent_color = "#00D4FF"
    else:
        background_color = "#FFFFFF"
        secondary_bg = "#F0F2F6"
        text_color = "#262730"
        border_color = "#E0E0E0"
        user_msg_bg = "#E3F2FD"
        assistant_msg_bg = "#F5F5F5"
        accent_color = "#1976D2"
    
    css = f"""
    <style>
        /* Estilos generales */
        .stApp {{
            background-color: {background_color};
        }}
        
        /* Título principal */
        .main-title {{
            text-align: center;
            color: {accent_color};
            font-size: 2.5rem;
            font-weight: 700;
            margin-bottom: 0.5rem;
            background: linear-gradient(90deg, {accent_color}, #00A8CC);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }}
        
        .subtitle {{
            text-align: center;
            color: {text_color};
            font-size: 1.1rem;
            margin-bottom: 2rem;
            opacity: 0.8;
        }}
        
        /* Mensajes del chat */
        .chat-message {{
            padding: 1.5rem;
            border-radius: 15px;
            margin-bottom: 1rem;
            border: 1px solid {border_color};
            box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
            color: {text_color};
        }}
        
        .user-message {{
            background-color: {user_msg_bg};
            border-left: 4px solid {accent_color};
        }}
        
        .assistant-message {{
            background-color: {assistant_msg_bg};
            border-left: 4px solid #4CAF50;
        }}
        
        /* Sidebar */
        .sidebar-info {{
            background-color: {secondary_bg};
            padding: 1rem;
            border-radius: 10px;
            border: 1px solid {border_color};
            margin-bottom: 1rem;
            color: {text_color};
        }}
        
        /* Botones */
        .stButton>button {{
            width: 100%;
            border-radius: 8px;
            font-weight: 600;
            transition: all 0.3s ease;
        }}
        
        .stButton>button:hover {{
            transform: translateY(-2px);
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
        }}
        
        /* Input del chat */
        .stChatInput {{
            border-radius: 25px;
        }}
        
        /* Métricas */
        .metric-card {{
            background-color: {secondary_bg};
            padding: 1rem;
            border-radius: 10px;
            text-align: center;
            border: 1px solid {border_color};
        }}
        
        /* Footer */
        .footer {{
            text-align: center;
            opacity: 0.6;
            padding: 2rem 0;
            font-size: 0.9rem;
        }}
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)


# ============================================================================
# FUNCIONES DE PROCESAMIENTO
# ============================================================================

def limpiar_respuesta(text: str) -> str:
    """
    Limpia el texto de respuesta eliminando etiquetas y formato innecesario.
    
    Args:
        text: Texto a limpiar
        
    Returns:
        Texto limpio y formateado
    """
    # Eliminar contenido entre etiquetas <think> y </think>
    cleaned = re.sub(r'<think>.*?</think>', '', text, flags=re.DOTALL)
    
    # Eliminar líneas vacías extra
    cleaned = re.sub(r'\n\s*\n+', '\n\n', cleaned)
    
    return cleaned.strip()


def obtener_respuesta_ia(mensaje: str, historial: List[Dict] = None) -> str:
    """
    Obtiene respuesta del modelo de IA con contexto del historial.
    
    Args:
        mensaje: Mensaje del usuario
        historial: Lista de mensajes previos para contexto
        
    Returns:
        Respuesta generada por la IA
    """
    try:
        # Preparar mensajes con historial limitado para no exceder tokens
        mensajes = []
        
        # Incluir últimos 5 mensajes del historial para contexto
        if historial and len(historial) > 0:
            mensajes = historial[-10:]
        
        # Agregar mensaje actual
        mensajes.append({"role": "user", "content": mensaje})
        
        # Llamar al modelo
        response = ollama.chat(
            model='deepseek-r1:1.5b',
            messages=mensajes
        )
        
        return limpiar_respuesta(response['message']['content'])
    
    except Exception as e:
        return f"⚠️ **Error al procesar la solicitud:** {str(e)}\n\nPor favor, intenta nuevamente."


# ============================================================================
# COMPONENTES DE LA INTERFAZ
# ============================================================================

def renderizar_sidebar():
    """Renderiza la barra lateral con controles y estadísticas."""
    with st.sidebar:
        st.markdown("### ⚙️ Configuración")
        
        # Selector de tema
        tema = st.radio(
            "🎨 Tema de la aplicación",
            ["Claro", "Oscuro"],
            index=1 if st.session_state.get('tema', 'claro') == 'oscuro' else 0,
            horizontal=True
        )
        st.session_state.tema = tema.lower()
        
        st.markdown("---")
        
        # Información del modelo
        st.markdown("### 🤖 Información del Modelo")
        st.markdown("""
        <div class="sidebar-info">
            <b>Modelo:</b> DeepSeek R1 1.5B<br>
            <b>Versión:</b> 1.0.0<br>
            <b>Estado:</b> <span style="color: #4CAF50;">● Activo</span>
        </div>
        """, unsafe_allow_html=True)
        
        # Estadísticas de la sesión
        st.markdown("### 📊 Estadísticas de Sesión")
        num_mensajes = len(st.session_state.get('messages', []))
        num_usuario = len([m for m in st.session_state.get('messages', []) if m['role'] == 'user'])
        num_asistente = len([m for m in st.session_state.get('messages', []) if m['role'] == 'assistant'])
        
        col1, col2 = st.columns(2)
        with col1:
            st.metric("💬 Total", num_mensajes)
        with col2:
            st.metric("👤 Usuario", num_usuario)
        
        st.markdown("---")
        
        # Botones de acción
        st.markdown("### 🔧 Acciones")
        
        if st.button("🗑️ Limpiar Conversación", use_container_width=True):
            st.session_state.messages = []
            st.rerun()
        
        if st.button("💾 Guardar Conversación", use_container_width=True):
            guardar_conversacion()
        
        if st.button("📤 Exportar Chat", use_container_width=True):
            exportar_chat()
        
        st.markdown("---")
        
        # Información adicional
        st.markdown("### ℹ️ Acerca de")
        st.markdown("""
        <div class="sidebar-info">
            Este chatbot utiliza <b>DeepSeek R1</b>, 🐋
            un modelo de lenguaje de última generación 
            para responder tus preguntas de forma inteligente.
        </div>
        """, unsafe_allow_html=True)
        
        # Footer
        st.markdown("""
        <div class="footer">
            Desarrollado con ❤️ por Suarez Bonahora Flavia<br>
            © 2026 - Chatbot AI
        </div>
        """, unsafe_allow_html=True)


def guardar_conversacion():
    """Guarda la conversación actual en el estado de sesión."""
    if 'conversaciones_guardadas' not in st.session_state:
        st.session_state.conversaciones_guardadas = []
    
    if st.session_state.messages:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        st.session_state.conversaciones_guardadas.append({
            'timestamp': timestamp,
            'messages': st.session_state.messages.copy()
        })
        st.success(f"✅ Conversación guardada exitosamente - {timestamp}")
    else:
        st.warning("⚠️ No hay conversación para guardar")


def exportar_chat():
    """Exporta el chat actual como texto plano."""
    if not st.session_state.messages:
        st.warning("⚠️ No hay mensajes para exportar")
        return
    
    # Crear contenido del archivo
    contenido = "=" * 50 + "\n"
    contenido += "EXPORTACIÓN DE CHAT - AI CHATBOT\n"
    contenido += f"Fecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
    contenido += "=" * 50 + "\n\n"
    
    for msg in st.session_state.messages:
        rol = "USUARIO" if msg['role'] == 'user' else "ASISTENTE"
        contenido += f"{rol}:\n{msg['content']}\n\n"
        contenido += "-" * 50 + "\n\n"
    
    # Crear botón de descarga
    st.download_button(
        label="⬇️ Descargar Chat",
        data=contenido,
        file_name=f"chat_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
        mime="text/plain"
    )


def mostrar_mensaje(rol: str, contenido: str):
    """
    Muestra un mensaje del chat con formato personalizado.
    
    Args:
        rol: 'user' o 'assistant'
        contenido: Contenido del mensaje
    """
    icono = "👤" if rol == "user" else "🤖"
    nombre = "Tú" if rol == "user" else "Asistente"
    clase_css = "user-message" if rol == "user" else "assistant-message"
    
    st.markdown(f"""
    <div class="chat-message {clase_css}">
        <b>{icono} {nombre}</b><br><br>
        {contenido.replace('\n', '<br>')}
    </div>
    """, unsafe_allow_html=True)


# ============================================================================
# FUNCIÓN PRINCIPAL
# ============================================================================

def main():
    """Función principal de la aplicación."""
    # Configurar página
    configurar_pagina()
    
    # Inicializar estado de sesión
    if 'messages' not in st.session_state:
        st.session_state.messages = []
    
    if 'tema' not in st.session_state:
        st.session_state.tema = 'oscuro'
    
    # Aplicar estilos según el tema
    aplicar_estilos_personalizados(st.session_state.tema)
    
    # Renderizar sidebar
    renderizar_sidebar()
    
    # Contenido principal
    st.markdown('<h1 class="main-title">🤖 Chatbot con Inteligencia Artificial</h1>', 
                unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Powered by DeepSeek R1 🐋 - Tu asistente inteligente de conversación</p>', 
                unsafe_allow_html=True)
    
    # Contenedor para el chat
    chat_container = st.container()
    
    # Mostrar historial de mensajes
    with chat_container:
        if not st.session_state.messages:
            st.info("👋 ¡Hola! Soy tu asistente de IA. Pregúntame lo que quieras.")
        else:
            for message in st.session_state.messages:
                mostrar_mensaje(message['role'], message['content'])
    
    # Input del usuario (siempre al final)
    if prompt := st.chat_input("✍️ Escribe tu mensaje aquí...", key="user_input"):
        # Agregar mensaje del usuario
        st.session_state.messages.append({
            "role": "user", 
            "content": prompt,
            "timestamp": datetime.now().isoformat()
        })
        
        # Mostrar mensaje del usuario inmediatamente
        with chat_container:
            mostrar_mensaje("user", prompt)
        
        # Obtener y mostrar respuesta del asistente
        with st.spinner("🤔 Pensando..."):
            respuesta = obtener_respuesta_ia(prompt, st.session_state.messages)
        
        # Agregar respuesta al historial
        st.session_state.messages.append({
            "role": "assistant", 
            "content": respuesta,
            "timestamp": datetime.now().isoformat()
        })
        
        # Mostrar respuesta
        with chat_container:
            mostrar_mensaje("assistant", respuesta)
        
        # Forzar actualización
        st.rerun()


# ============================================================================
# PUNTO DE ENTRADA
# ============================================================================

if __name__ == '__main__':
    main()
