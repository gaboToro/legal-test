# LegalAI - Evaluador de Informática Jurídica

LegalAI es una aplicación web interactiva desarrollada con **Streamlit** y potenciada por inteligencia artificial (**Llama 3.1 vía Groq**). Su objetivo es evaluar el conocimiento técnico de estudiantes sobre las 5 misiones de la informática jurídica, basándose en la doctrina de **Julio Téllez Valdés**.

## 🚀 Características

- **Flujo Secuencial:** Evaluación paso a paso a través de 5 misiones críticas.
- **Feedback Inmediato:** Calificación automática (1-20 puntos) y retroalimentación técnica tras cada respuesta.
- **Arquitectura Limpia:** Separación de lógica (`app.py`) y diseño (`style.css`).
- **Promedio Automático:** Cálculo del desempeño global al finalizar el examen.
- **Diseño Personalizado:** Interfaz con alto contraste y optimizada para lectura técnica.

## 🛠️ Tecnologías utilizadas

* [Streamlit](https://streamlit.io/) - Framework para la interfaz web.
* [Groq Cloud SDK](https://console.groq.com/) - Motor de inferencia para el modelo Llama-3.1-8b-instant.
* [Python 3.12+](https://www.python.org/) - Lenguaje de programación.

## 📋 Requisitos previos

Antes de comenzar, asegúrate de tener instalado Python y de contar con una **API Key de Groq**. Se puede obtener gratis en [GroqCloud Console](https://console.groq.com/).

## 🔧 Instalación y Ejecución Local

Sigue estos pasos para correr el software en tu máquina:

1. **Clonar el repositorio:**
   ```bash
   git clone [https://github.com/gaboToro/legal-test.git](https://github.com/gaboToro/legal-test.git)
   cd legal-test

2. **Crear y activar un entorno virtual:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # En Windows: venv\Scripts\activate

3. **Instalar dependencias**
    ```bash
    pip install streamlit groq

4. **Configurar las credenciales**

    Crea una carpeta llamada .streamlit en la raíz del proyecto y dentro un archivo secrets.toml:
    ```bash
    mkdir .streamlit
    touch .streamlit/secrets.toml
    ```

    Añade tu clave dentro del archivo **secrets.toml**

    ```bash
    GROQ_KEY = "tu_api_key_aqui"

5. **Iniciar la aplicación:**

    ```bash
    streamlit run app.py

## ⚠️ Notas de Seguridad
Este proyecto utiliza un archivo secrets.toml para manejar información sensible. Asegúrate de añadir **.streamlit/** y **.env** a tu archivo **.gitignore** antes de subir el código a un repositorio público para evitar la exposición de tus llaves de API.