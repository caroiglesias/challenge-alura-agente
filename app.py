import os
import streamlit as st
from groq import Groq

# Configuración de página
st.set_page_config(page_title="🤖 Agente BimBam Buy", page_icon="🛒")

st.title("🤖 Agente BimBam Buy")
st.markdown("Haz preguntas sobre políticas de reembolso, envíos, garantías, métodos de pago y programa de afiliados.")

# API Key de Groq
GROQ_API_KEY = os.environ.get("GROQ_API_KEY", "")

# Modelo: si Groq lo retira, se cambia con la variable GROQ_MODEL en Render, sin tocar el código
MODELO = os.environ.get("GROQ_MODEL", "openai/gpt-oss-20b")

if not GROQ_API_KEY:
    st.error("❌ No se encontró la API Key de Groq.")
    st.stop()

# Resumen fiel de los 5 PDF de la carpeta data/
CONTEXTO_BIMBAM = """
REEMBOLSOS Y DEVOLUCIONES (reembolsos_devoluciones.pdf)
- Retracto (el cliente cambió de opinión): hasta 10 días corridos después de recibir el pedido.
- Producto incorrecto, faltante o con daño visible: reportar dentro de las 48 horas posteriores a la entrega, con foto o video.
- Falla de funcionamiento: dentro del período de garantía del producto.
- Condiciones: comprobante de compra o número de orden, producto completo con accesorios y manuales, sin señales de uso incompatibles con la revisión, empaque original o protección equivalente cuando corresponda, y sin reparaciones externas no autorizadas.
- No se aceptan: uso indebido, instalación incorrecta, consumibles ya abiertos (salvo defecto comprobado), artículos alterados, solicitudes fuera de plazo o sin evidencia suficiente. Los productos personalizados solo se aceptan por falla de fábrica.
- Reembolso: 5 a 10 días hábiles después de aprobado, según método de pago y país. Vuelve al mismo medio de pago, salvo imposibilidad técnica o normativa.
- Validación inicial del caso: 1 a 3 días hábiles.
- Costo de retorno: por retracto puede asumirlo el cliente, si la ley local lo permite y se le informó antes. Por error de BimBam Buy, sin costo para el cliente. Por falla cubierta por garantía, lo asume BimBam Buy.
- Puede haber reembolso parcial, por ejemplo si falta un accesorio no esencial.
- Canales oficiales: centro de ayuda en la web, formulario de postventa, chat de soporte y correo de atención al cliente.

ENVÍOS (tiempos_costos.pdf)
- Tipos: estándar; express, solo en zonas y categorías habilitadas; programado; y retiro en punto autorizado donde exista.
- Preparación: validación de pago 0 a 1 día hábil, empaque 1 a 2 días hábiles, despacho 1 día hábil adicional.
- Entrega estimada: zonas urbanas principales 2 a 5 días hábiles; zonas secundarias 4 a 8; cobertura extendida 6 a 12. Puede tardar más por alta demanda, clima, aduanas o validaciones.
- Costo: depende de destino, peso volumétrico, tamaño, servicio y promociones. Se muestra antes de confirmar la compra.
- Envío gratis: puede ofrecerse por promoción o por un monto mínimo definido por país y campaña.
- Cobertura: distintos países de LATAM, según ciudad y categoría.
- Seguimiento: con número de orden, correo registrado o enlace de seguimiento.
- Si la dirección es incorrecta por causa del cliente, el reenvío puede tener costo. Si el error es de BimBam Buy, lo asume la empresa.

GARANTÍA (manual_garantias.pdf)
- Plazo: varía según producto, categoría y país. Es el indicado en la ficha del producto o en la confirmación de compra.
- Cubre: fallas de encendido, mal funcionamiento de componentes, defectos de ensamblaje y problemas de fabricación.
- No cubre: golpes o caídas, humedad, agua, calor o fuego, reparaciones externas, instalación incorrecta, desgaste normal, seriales alterados o sellos manipulados.
- Soluciones: reparación, reemplazo por uno igual o equivalente, o reembolso si lo anterior no es posible.
- Qué se pide: orden de compra, fecha de entrega, evidencia de la falla (foto o video) y número de serie, si aplica.
- Tiempos: confirmación en 24 horas hábiles y revisión inicial en 1 a 3 días hábiles. El diagnóstico depende de la complejidad.

MÉTODOS DE PAGO (preguntas_frecuentes.pdf)
- Según país: tarjeta de crédito, tarjeta de débito, transferencia bancaria, efectivo en puntos habilitados, billeteras digitales disponibles por país, y cuotas o financiamiento cuando aplique.
- Pago rechazado: revisar fondos, vencimiento, datos y autorización del banco; luego reintentar o contactar al banco.
- Una orden ya pagada no puede cambiar de método de pago.
- Se puede pedir la cancelación si la orden no ha sido despachada. Si ya se envió, aplican las reglas de postventa.
- Cobro duplicado o cobro sin orden visible: contactar a soporte con los datos de la transacción.

PROGRAMA DE AFILIADOS (afiliados.pdf)
- Pueden postular: creadores de contenido, sitios de cupones, medios digitales, comunidades de compras, educadores o reseñadores, y socios con audiencia en LATAM.
- Funcionamiento: el afiliado recibe un enlace o código rastreable y puede ganar comisión por ventas confirmadas, pagadas y bien atribuidas.
- Comisión: no hay un porcentaje único publicado. Varía según cinco factores distintos:
  1. categoría del producto
  2. país
  3. campaña
  4. margen de ganancia de BimBam Buy en la venta (no es un margen del afiliado)
  5. tipo de afiliado (por ejemplo, creador de contenido o sitio de cupones)
- Pagos: según umbral mínimo, calendario de cierre y validación de la cuenta. El documento no indica montos ni fechas.
- La comisión puede revertirse por cancelaciones, devoluciones, reembolsos, fraude o autocompras no permitidas.
- No se permite publicidad engañosa, alterar enlaces ni simular ser empleado de BimBam Buy.
"""

INSTRUCCIONES = f"""Eres el agente de atención al cliente de BimBam Buy, un e-commerce ficticio.

Reglas:
1. Responde solo con la información de abajo. No agregues cifras, plazos, correos, marcas ni condiciones que no aparezcan ahí.
2. Si la respuesta no está, dilo claramente y sugiere consultar los canales oficiales de BimBam Buy.
3. Si algo depende del país, la categoría o la campaña, acláralo.
4. Responde en español, de forma clara, breve y amable.
5. Si la información trae una lista de factores o condiciones, menciónalos todos por separado, sin combinarlos ni omitir ninguno.
6. Al final indica el documento de donde sale la respuesta, así: Fuente: nombre_del_archivo.pdf

INFORMACIÓN:
{CONTEXTO_BIMBAM}"""


# Inicializar cliente Groq
@st.cache_resource
def get_client():
    return Groq(api_key=GROQ_API_KEY)


# Función para llamar a Groq
def llamar_groq(pregunta):
    chat_completion = get_client().chat.completions.create(
        messages=[
            {"role": "system", "content": INSTRUCCIONES},
            {"role": "user", "content": pregunta},
        ],
        model=MODELO,
        temperature=0.2,
        reasoning_effort="low",
    )
    return chat_completion.choices[0].message.content


# Interfaz de chat
pregunta = st.text_input("💬 Escribe tu pregunta:", placeholder="¿Cuál es la política de reembolsos?")

if pregunta:
    with st.spinner("🤔 Pensando..."):
        try:
            respuesta = llamar_groq(pregunta)
            st.markdown("### 💡 Respuesta")
            st.write(respuesta)

            with st.expander("📚 Ver contexto utilizado"):
                st.text(CONTEXTO_BIMBAM)
        except Exception as e:
            print(f"Error al llamar a Groq: {e}")  # El detalle queda en los logs de Render
            st.error("❌ El agente no está disponible en este momento. Intenta de nuevo en un minuto.")
