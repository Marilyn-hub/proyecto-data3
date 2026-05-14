# 🤖 Chatbot AI con DeepSeek - Documentación

## 📋 Descripción del Proyecto

Chatbot inteligente desarrollado con Streamlit y el modelo DeepSeek R1, diseñado con una interfaz profesional, moderna y totalmente funcional.

![image_alt](https://github.com/Marilyn-hub/proyecto-data3/blob/537b5ec3a29226903f565876ede999fa5922acc9/chatbot.png)

## ✨ Características Principales

### Implementadas en el Código:

1. **🎨 Tema Oscuro/Claro**

2. **💬 Interfaz de Chat**
  
3. **📊 Estadísticas en Tiempo Real**
   - Contador de mensajes totales
   - Separación por usuario/asistente
   - Estado del modelo

4. **🔧 Funcionalidades Avanzadas**
   - Limpiar conversación
   - Guardar conversación
   - Exportar chat como archivo .txt
   - Historial de contexto (últimos 10 mensajes)

5. **📱 Diseño Responsivo**
   
6. **🎯 Mejores Prácticas de Código**
   - Docstrings en funciones
   - Type hints
   - Separación en funciones modulares
   - Comentarios descriptivos
   - Manejo de errores robusto

## 🚀 Instalación y Uso

### Requisitos Previos

```bash
pip install streamlit ollama
```

### Ejecutar la Aplicación

```bash
streamlit run chatbot_mejorado.py
```

## 📈 Codigo adaptado para realizar Mejoras en Futuras Versiones


## 📊 Métricas

### Aspectos a Destacar:

1. **Arquitectura de Software**
   - Código modular y bien organizado
   - Separación de responsabilidades
   - Documentación completa

2. **UX/UI Design**
   - Interfaz intuitiva
   - Tema oscuro/claro
   - Diseño responsivo

3. **Manejo de Estado**
   - Session state de Streamlit
   - Gestión eficiente de memoria
   - Persistencia de datos

4. **Procesamiento de Texto**
   - Limpieza de respuestas
   - Manejo de contexto
   - Formateo inteligente

5. **Integración con IA**
   - Uso de modelos LLM
   - Optimización de prompts
   - Manejo de errores

## 🔍 Testing y Validación

### Tests Sugeridos:

```python
# test_chatbot.py
import unittest

class TestChatbot(unittest.TestCase):
    def test_limpiar_respuesta(self):
        texto = "<think>interno</think>Respuesta visible"
        resultado = limpiar_respuesta(texto)
        self.assertEqual(resultado, "Respuesta visible")
    
    def test_exportar_chat(self):
        # Verificar que se genera el archivo correctamente
        pass
```

## 📝 Documentación del Código

### Estructura del Proyecto:

```
chatbot_mejorado.py
├── Configuración de página
├── Estilos CSS personalizados
├── Funciones de procesamiento
│   ├── limpiar_respuesta()
│   └── obtener_respuesta_ia()
├── Componentes de interfaz
│   ├── renderizar_sidebar()
│   ├── mostrar_mensaje()
│   ├── guardar_conversacion()
│   └── exportar_chat()
└── Función principal main()
```


### Sección "Sobre este Proyecto":

```markdown
# Chatbot AI - DeepSeek

**Tecnologías:** Python, Streamlit, Ollama, DeepSeek R1

**Características clave:**
- ✅ Interfaz profesional con tema oscuro/claro
- ✅ Gestión de contexto conversacional
- ✅ Exportación de conversaciones
- ✅ Estadísticas en tiempo real
- ✅ Diseño responsivo y accesible

**Habilidades demostradas:**
- Desarrollo de aplicaciones web con Python
- Integración con modelos de IA
- Diseño UX/UI
- Manejo de estado y sesiones
- Clean Code y mejores prácticas
```


## 📜 Licencia

MIT License - Copyright (c) 2026 Flavia Suarez Bonahora

---

**Desarrollado con ❤️ pos Suarez Bonahora Flavia**
