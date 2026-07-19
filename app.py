import streamlit as st
from groq import Groq
import re

# --- CONFIGURACIÓN DE LA PÁGINA ---
st.set_page_config(page_title="LegalAI - Evaluación Jurídica", page_icon="⚖️", layout="centered")

# --- FUNCIÓN PARA CARGAR CSS EXTERNO ---
def local_css(file_name):
    with open(file_name) as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

# Cargamos el archivo de diseño
try:
    local_css("style.css")
except:
    st.error("No se encontró el archivo style.css")

# --- CONFIGURACIÓN DE IA ---
def iniciar_ia():
    try:
        api_key = st.secrets["GROQ_KEY"]
        client = Groq(api_key=api_key)
        return client
    except Exception as e:
        st.error("Error: Configura GROQ_KEY en .streamlit/secrets.toml")
        return None

client = iniciar_ia()

# --- ESTADO DE SESIÓN ---
if 'paso' not in st.session_state:
    st.session_state.paso = 0
if 'notas' not in st.session_state:
    st.session_state.notas = []
if 'feedback_acumulado' not in st.session_state:
    st.session_state.feedback_acumulado = []

# --- CONTENIDO DE LAS MISIONES ---
casos = [
    {
        "mision": "MISIÓN 1 — BASE DE DATOS JURÍDICA",
        "problema": "En una institución pública existen miles de leyes, sentencias y documentos almacenados. Un ciudadano necesita encontrar jurisprudencia sobre un tema específico, pero los documentos están mal organizados, no existen criterios claros de búsqueda y la información no está estructurada.",
        "pregunta": "¿Cómo organizarías el sistema para almacenar y recuperar información jurídica de manera eficiente?",
        "esperado": "Crear un banco de datos jurídico, usar motores de búsqueda, permitir recuperación rápida y precisa, usar criterios lógicos en lugar de clasificación manual."
    },
    {
        "mision": "MISIÓN 2 — MÉTODOS DE BÚSQUEDA",
        "problema": "Un usuario busca información usando solo texto completo. El sistema devuelve demasiados resultados irrelevantes o no encuentra documentos importantes.",
        "pregunta": "¿Cómo mejorarías el sistema para hacerlo más preciso?",
        "esperado": "Usar Texto Completo, usar Indización, aplicar método combinado, utilizar operadores booleanos (Y, O, SALVO)."
    },
    {
        "mision": "MISIÓN 3 — PROBLEMAS DE LENGUAJE",
        "problema": "Un sistema no encuentra información porque el documento usa 'trabajador' y el usuario busca 'empleado'. Además, palabras con varios significados generan ruido o silencio.",
        "pregunta": "¿Cómo solucionarías estos problemas lingüísticos en un sistema jurídico?",
        "esperado": "Usar Léxico, usar Thesaurus, resolver sinonimia y polisemia, reducir ruido y silencio."
    },
    {
        "mision": "MISIÓN 4 — GESTIÓN JURÍDICA",
        "problema": "En un tribunal, los expedientes se registran manualmente, no hay seguimiento automático, los procesos se retrasan y existe una burocracia excesiva.",
        "pregunta": "¿Cómo usarías la informática para mejorar la gestión en tribunales y oficinas jurídicas?",
        "esperado": "Automatización de procesos, control de expedientes, gestión de agendas, reducción de burocracia."
    },
    {
        "mision": "MISIÓN 5 — SISTEMAS EXPERTOS",
        "problema": "Un abogado debe analizar manualmente muchas reglas tipo 'Si ocurre X, entonces se aplica Y'. Es un proceso difícil que requiere demasiada experiencia.",
        "pregunta": "¿Cómo podría un sistema ayudar en la toma de decisiones jurídicas?",
        "esperado": "Base de conocimientos, motor de inferencia, reglas tipo SI... ENTONCES, simulación del razonamiento humano."
    }
]

# --- FLUJO DEL SOFTWARE ---

if st.session_state.paso == 0:
    st.title("⚖️ Evaluación de Informática Jurídica")
    st.write("Bienvenido. Responde a los casos prácticos basándote en las 5 misiones.")
    if st.button("COMENZAR EVALUACIÓN"):
        st.session_state.paso = 1
        st.rerun()

elif 1 <= st.session_state.paso <= 5:
    idx = st.session_state.paso - 1
    st.header(casos[idx]['mision'])
    st.markdown(f"**📌 Problema:** {casos[idx]['problema']}")
    st.markdown(f"**🎯 Pregunta:** {casos[idx]['pregunta']}")
    
    respuesta = st.text_area("Tu respuesta:", key=f"in_{st.session_state.paso}", height=150)
    
    if len(st.session_state.notas) < st.session_state.paso:
        if st.button("CALIFICAR"):
            # NIVEL 1: Validación de longitud y contenido mínimo
            if len(respuesta.strip()) < 15:
                st.warning("⚠️ Tu respuesta es demasiado corta. Explica tu razonamiento con más detalle (mínimo 15 caracteres).")
            else:
                with st.spinner("Evaluando con Llama 3.1..."):
                    try:
                        # NIVEL 2: Prompt estructurado con reglas estrictas de penalización
                        prompt = f"""
                        Eres un profesor universitario estricto de Informática Jurídica. Evalúa la respuesta del estudiante para: {casos[idx]['mision']}.
                        
                        - Conceptos clave esperados: {casos[idx]['esperado']}
                        - Respuesta del alumno: "{respuesta}"
                        
                        REGLAS DE CALIFICACIÓN OBLIGATORIAS (Escala 1 al 20):
                        1. Si la respuesta es irrelevante, es un texto sin sentido, solo contiene signos de puntuación o no responde a la pregunta, la NOTA debe ser entre 1 y 3.
                        2. Si la respuesta es vaga o solo menciona un concepto sin explicarlo, la NOTA debe ser entre 5 y 10.
                        3. Si la respuesta desarrolla la mayoría de los conceptos clave esperados, la NOTA será entre 15 y 20.
                        
                        Responde ÚNICAMENTE usando este formato exacto:
                        NOTA: [número entero del 1 al 20]
                        FEEDBACK: [Explicación directa al alumno sobre por qué obtuvo esa nota y qué le faltó mencionar]
                        """
                        
                        chat = client.chat.completions.create(
                            messages=[
                                {"role": "system", "content": "Eres un evaluador académico riguroso. Sigues las reglas de formato y calificación al pie de la letra."},
                                {"role": "user", "content": prompt}
                            ],
                            model="llama-3.1-8b-instant",
                            temperature=0.3, # Temperatura baja para que sea más analítico y menos creativo
                        )
                        
                        resultado = chat.choices[0].message.content
                        
                        # Extracción más segura de la nota y el feedback
                        match = re.search(r"NOTA:\s*(\d+)", resultado)
                        nota = int(match.group(1)) if match else 5 # Nota baja por defecto si falla el formato
                        
                        # Limitar la nota al rango 1-20 por seguridad
                        nota = max(1, min(20, nota))
                        
                        if "FEEDBACK:" in resultado:
                            feedback = resultado.split("FEEDBACK:")[-1].strip()
                        else:
                            feedback = resultado.replace(f"NOTA: {nota}", "").strip()
                        
                        st.session_state.notas.append(nota)
                        st.session_state.feedback_acumulado.append(feedback)
                        st.rerun()
                        
                    except Exception as e:
                        st.error(f"Error en la evaluación: {e}")
    else:
        # Resultado usando las clases definidas en style.css
        st.markdown(f"""
            <div class="resultado-final-box">
                <span class="nota-titulo">Calificación: {st.session_state.notas[idx]} / 20</span>
                <div class="feedback-texto-final">{st.session_state.feedback_acumulado[idx]}</div>
            </div>
            """, unsafe_allow_html=True)
        
        if st.button("SIGUIENTE CASO" if st.session_state.paso < 5 else "FINALIZAR"):
            st.session_state.paso += 1
            st.rerun()

elif st.session_state.paso > 5:
    st.title("🎓 Resultado Final")
    promedio = sum(st.session_state.notas) / 5
    st.metric("Promedio General", f"{promedio} / 20")
    if st.button("REINICIAR"):
        st.session_state.paso = 0
        st.session_state.notas = []
        st.session_state.feedback_acumulado = []
        st.rerun()