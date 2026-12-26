# 🤖 Agente BimBam Buy - Challenge Alura Agente

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![Status](https://img.shields.io/badge/Status-Activo-brightgreen)
![License](https://img.shields.io/badge/License-MIT-yellow)

Agente de inteligencia artificial conversacional para responder preguntas sobre la documentación de BimBam Buy usando un LLM (`openai/gpt-oss-20b`) vía Groq API.

---

## 🌐 Aplicación en Vivo

🔗 **URL del deploy:** [https://challenge-alura-agente.onrender.com/](https://challenge-alura-agente.onrender.com/)

&gt; ⚠️ **Nota:** El plan gratuito de Render "se duerme" después de 15 minutos de inactividad. La primera carga puede tardar 30-50 segundos.

---

## 🎯 Sobre el Proyecto

BimBam Buy es un e-commerce ficticio. Este agente permite a cualquier persona hacer preguntas sobre políticas de reembolso, envíos, garantías, métodos de pago y programa de afiliados sin necesidad de abrir los documentos.

### Decisión de Arquitectura: De RAG a Contexto en Memoria

El challenge original proponía una arquitectura **RAG** (Retrieval-Augmented Generation) usando:
- Carga de PDFs con `PyPDFLoader`
- Embeddings con `HuggingFace` (all-MiniLM-L6-v2)
- Vector Store con `ChromaDB`
- LLM con `Google Gemini`

Sin embargo, el plan gratuito de Render ofrece 512 MB de RAM, insuficiente para cargar ChromaDB y los embeddings de HuggingFace.

**Solución implementada:** el contenido de los 5 PDF se resumió y se incluye como contexto dentro del prompt. Esto elimina dependencias pesadas y permite el deploy en el plan gratuito.

**Lo que se sacrifica:** el agente responde con un resumen, no con el texto completo. Si los documentos crecieran o cambiaran seguido, convendría regresar a RAG.

### Mejoras de la versión 2 (diciembre 2026)

Al revisar las respuestas contra los PDF originales aparecieron dos problemas:

| Problema | Corrección |
|----------|------------|
| Groq retiró el modelo Llama 3.1 8B y la app dejó de responder | Se migró a `openai/gpt-oss-20b`; ahora el modelo se puede cambiar con la variable `GROQ_MODEL` |
| El contexto tenía datos que no estaban en los PDF o los contradecían (por ejemplo, 30 días para devolver, cuando el documento dice 10 días corridos) | Se rehízo el contexto a partir de los 5 PDF, y el prompt pide no inventar datos y citar el documento fuente |

---

## 📸 Demostración Visual

El agente responde preguntas de manera clara, concisa y profesional basándose en la documentación de BimBam Buy.

![Agente BimBam Buy funcionando](respuesta.png)

---

## ✨ Características Técnicas Principales

- **🧠 Contexto en Memoria:** Los 5 documentos de BimBam Buy (reembolsos, afiliados, métodos de pago, envíos, garantías) se cargan como contexto en el prompt, sin necesidad de base de datos vectorial.
- **💬 Interfaz Conversacional:** Frontend interactivo desarrollado con Streamlit, con campo de entrada, indicador de "pensando" y visualización de respuestas en formato Markdown.
- **⚡ Integración con Groq API:** Conexión directa a la API de Groq para usar el modelo `openai/gpt-oss-20b` en el plan gratuito.
- **🔍 Transparencia de Fuentes:** Se pide al modelo citar el PDF de origen, e incluye un panel expandible "Ver contexto utilizado" para que el usuario pueda verificar la información base de cada respuesta.
- **☁️ Deploy en Render:** Configuración optimizada para el plan gratuito de Render con variables de entorno seguras.
- **🛡️ Manejo de Errores:** Validación de API Key y captura de excepciones para evitar que la app se caiga.

---

## 🏗️ Stack Tecnológico

| Capa | Tecnología | Descripción |
|------|-----------|-------------|
| **Frontend** | Streamlit | Interfaz web interactiva para el chatbot |
| **LLM** | openai/gpt-oss-20b (vía Groq API) | Modelo de lenguaje |
| **Framework** | Python 3.10+ | Lógica de la aplicación |
| **Contexto** | Documentos en memoria | Información de BimBam Buy cargada en el prompt |
| **Deploy** | Render (Free Tier) | Plataforma de hosting gratuita |
| **API Key** | Groq | Proveedor de API para modelos LLM gratuitos |

---

## 📁 Estructura del Proyecto

challenge-alura-agente/
- README.md                 # Este archivo
- requirements.txt          # Dependencias del proyecto
- app.py                    # Aplicación principal (Streamlit + Groq)
- bim_bam_buy_agent.ipynb   # Notebook original del desarrollo
- data/                     # Documentos PDF de BimBam Buy
  - afiliados.pdf
  - manual_garantias.pdf
  - preguntas_frecuentes.pdf
  - reembolsos_devoluciones.pdf
  - tiempos_costos.pdf
- agente_bimbam.jpg         # Captura de la interfaz
- respuesta.png             # Evidencia del deploy funcionando


## 🚀 Guía de Instalación Local

Sigue estos pasos para ejecutar el proyecto en tu computadora.

### 1. Clonar el repositorio

git clone https://github.com/caroiglesias/challenge-alura-agente.git
cd challenge-alura-agente

### 2. Crear entorno virtual (Recomendado)

python -m venv venv

En Windows:
venv\Scripts\activate

En Mac/Linux:
source venv/bin/activate

### 3. Instalar dependencias

pip install -r requirements.txt

### 4. Configurar variables de entorno

Crea un archivo .env en la raíz del proyecto o exporta la variable directamente:

export GROQ_API_KEY="tu-clave-de-groq-aqui"

Obtén tu API Key gratuita en: https://console.groq.com/keys

### 5. Ejecutar la aplicación

streamlit run app.py

La aplicación se abrirá automáticamente en tu navegador en: http://localhost:8501

## 🌐 Deploy en Render

### Pasos para desplegar:

1. Conecta tu repositorio de GitHub a Render
2. Configura:
   - Build Command: pip install -r requirements.txt
   - Start Command: streamlit run app.py
3. Agrega la variable de entorno GROQ_API_KEY (opcional: GROQ_MODEL para cambiar de modelo)
4. Listo! Render hara el deploy automaticamente


## 💡 Preguntas de Prueba y Respuesta Esperada

Sirven para comprobar que el agente respeta los documentos:

| Pregunta | Lo que debe decir | Fuente |
|----------|-------------------|--------|
| ¿Cuántos días tengo para devolver si cambié de opinión? | 10 días corridos desde la recepción | reembolsos_devoluciones.pdf |
| ¿Cuánto tarda un envío? | 2 a 5, 4 a 8 o 6 a 12 días hábiles, según la zona | tiempos_costos.pdf |
| ¿Qué comisión ganan los afiliados? | Varía; no hay un porcentaje único | afiliados.pdf |
| ¿Cuánto dura la garantía? | Depende del producto, la categoría y el país | manual_garantias.pdf |
| ¿Aceptan PayPal? | Los documentos no lo mencionan; hay billeteras digitales según el país | preguntas_frecuentes.pdf |

## ⚠️ Notas Importantes

- Plan gratuito de Render: La aplicacion "se duerme" despues de 15 minutos de inactividad. La primera vez que alguien la abre despues de dormirse, tarda aproximadamente 30-50 segundos en despertar.
- Sin RAG tradicional: Este proyecto usa contexto en memoria en lugar de una base de datos vectorial (ChromaDB) debido a las limitaciones de RAM del plan gratuito de Render.
- Documentacion base: Las respuestas del agente se basan en un resumen de 5 documentos PDF de BimBam Buy que cubren reembolsos, afiliados, metodos de pago, envios y garantias.

## 📝 Licencia

Este proyecto fue creado con fines educativos para el Challenge Alura Agente - ONE IA FOR TECH.

## 👤 Contacto

- Autor: Laura Carolina Iglesias Anguiano
- Challenge: Alura Agente - ONE IA FOR TECH
