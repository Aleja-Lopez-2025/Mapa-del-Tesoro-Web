import streamlit as st

st.set_page_config(page_title="Mapa del Tesoro", page_icon="🏴‍☠️", layout="wide")

QUESTIONS = [
    {
        "theme": "HTML",
        "question": "¿Qué significa HTML?",
        "options": [
            "Hyper Text Markup Language",
            "Home Tool Machine Language",
            "Hyper Transfer Machine Language",
        ],
        "answer": "Hyper Text Markup Language",
    },
    {
        "theme": "HTML",
        "question": "¿Cuál etiqueta crea un título?",
        "options": ["<h1>", "<p>", "<img>"],
        "answer": "<h1>",
    },
    {
        "theme": "HTML",
        "question": "¿Qué etiqueta inserta una imagen?",
        "options": ["<img>", "<link>", "<video>"],
        "answer": "<img>",
    },
    {
        "theme": "HTML",
        "question": "¿Qué etiqueta crea un enlace?",
        "options": ["<a>", "<div>", "<span>"],
        "answer": "<a>",
    },
    {
        "theme": "CSS",
        "question": "¿Qué hace CSS?",
        "options": ["Da estilo a la página", "Guarda información", "Hace cálculos"],
        "answer": "Da estilo a la página",
    },
    {
        "theme": "CSS",
        "question": "¿Cómo cambias el color del texto?",
        "options": ["color", "text-color", "font-color"],
        "answer": "color",
    },
    {
        "theme": "CSS",
        "question": "¿Cómo cambias el fondo?",
        "options": ["background-color", "color", "page-color"],
        "answer": "background-color",
    },
    {
        "theme": "CSS",
        "question": "¿Qué propiedad cambia el tamaño del texto?",
        "options": ["font-size", "text-size", "size"],
        "answer": "font-size",
    },
    {
        "theme": "JavaScript",
        "question": "¿Qué hace JavaScript?",
        "options": ["Agrega interactividad", "Cambia el color", "Guarda imágenes"],
        "answer": "Agrega interactividad",
    },
    {
        "theme": "JavaScript",
        "question": "¿Qué aparece en la consola?",
        "options": ["Hola", "Error", "Nada"],
        "answer": "Hola",
    },
    {
        "theme": "JavaScript",
        "question": "¿Qué palabra crea una variable?",
        "options": ["let", "make", "value"],
        "answer": "let",
    },
    {
        "theme": "JavaScript",
        "question": "¿Qué hace un botón con JavaScript?",
        "options": [
            "Puede reaccionar al hacer clic",
            "Cambia el idioma",
            "Guarda fotos",
        ],
        "answer": "Puede reaccionar al hacer clic",
    },
]

EVENTS = {
    3: "🦜 El loro pirata dice: ¡Ganaste una pista! La etiqueta <h1> crea un título.",
    6: "🐙 El pulpo gigante dice: Responde bien para escapar del arrecife.",
    9: "🦜 El loro pirata dice: ¡Casi llegas al tesoro! Sigue así.",
}


def initialize_state():
    if "started" not in st.session_state:
        st.session_state.started = False
    if "player_name" not in st.session_state:
        st.session_state.player_name = ""
    if "score" not in st.session_state:
        st.session_state.score = 0
    if "position" not in st.session_state:
        st.session_state.position = 0
    if "question_index" not in st.session_state:
        st.session_state.question_index = 0
    if "last_feedback" not in st.session_state:
        st.session_state.last_feedback = ""


def start_game():
    st.session_state.started = True
    st.session_state.player_name = st.session_state.player_name_input.strip() or "Capitán Pirata"
    st.session_state.score = 0
    st.session_state.position = 0
    st.session_state.question_index = 0
    st.session_state.last_feedback = ""


def reset_game():
    st.session_state.started = False
    st.session_state.player_name = ""
    st.session_state.score = 0
    st.session_state.position = 0
    st.session_state.question_index = 0
    st.session_state.last_feedback = ""


def answer_question(selected_option):
    current = QUESTIONS[st.session_state.question_index]
    if selected_option == current["answer"]:
        st.session_state.score += 10
        st.session_state.position += 1
        st.session_state.last_feedback = f"✅ Correcto. Avanzaste a la casilla {st.session_state.position}."
    else:
        st.session_state.last_feedback = "❌ Incorrecto. No avanzas."

    st.session_state.question_index += 1


initialize_state()

st.title("🏴‍☠️ Mapa del Tesoro Web")
st.write("Ayuda al pirata a responder preguntas de HTML, CSS y JavaScript para encontrar el tesoro.")

if not st.session_state.started:
    st.image(
        "https://images.unsplash.com/photo-1553481187-be93c21490a9?auto=format&fit=crop&w=1200&q=80",
        caption="Un mapa misterioso llena de pistas",
        use_column_width=True,
    )
    with st.form("start_form"):
        st.text_input("Nombre del jugador", key="player_name_input")
        st.form_submit_button("Comenzar aventura", on_click=start_game)

else:
    if st.session_state.question_index >= len(QUESTIONS):
        st.success("💰 ¡Felicidades!")
        st.balloons()
        st.write(f"{st.session_state.player_name} encontró el tesoro del Capitán Python.")
        st.write(f"Puntaje: {st.session_state.score}")
        if st.session_state.score == len(QUESTIONS) * 10:
            st.write("⭐⭐⭐⭐⭐")
        else:
            st.write("🌟 Buen intento, sigue practicando.")
        st.button("Jugar de nuevo", on_click=reset_game)
    else:
        current_question = QUESTIONS[st.session_state.question_index]
        progress = st.session_state.question_index / len(QUESTIONS)
        st.progress(progress)
        st.caption(
            f"Pregunta {st.session_state.question_index + 1} de {len(QUESTIONS)} · Puntuación: {st.session_state.score}"
        )

        if st.session_state.question_index in EVENTS:
            st.info(EVENTS[st.session_state.question_index])

        if st.session_state.last_feedback:
            st.write(st.session_state.last_feedback)

        st.subheader(f"{current_question['theme']} · {current_question['question']}")

        cols = st.columns(len(QUESTIONS) + 1)
        for idx, col in enumerate(cols):
            with col:
                if idx < st.session_state.position:
                    st.markdown("<div style='text-align:center;font-size:2rem'>🟩</div>", unsafe_allow_html=True)
                elif idx == st.session_state.position:
                    st.markdown("<div style='text-align:center;font-size:2rem'>🧭</div>", unsafe_allow_html=True)
                elif idx == len(QUESTIONS):
                    st.markdown("<div style='text-align:center;font-size:2rem'>💰</div>", unsafe_allow_html=True)
                else:
                    st.markdown("<div style='text-align:center;font-size:2rem'>⬜</div>", unsafe_allow_html=True)

        st.write("Elige una opción:")
        with st.form(f"question_{st.session_state.question_index}"):
            selected_option = st.radio(
                "Opciones",
                current_question["options"],
                key=f"option_{st.session_state.question_index}",
            )
            submitted = st.form_submit_button("Responder")

        if submitted:
            answer_question(selected_option)
            st.rerun()

        st.sidebar.header("🗺️ Tu aventura")
        st.sidebar.write(f"Jugador: {st.session_state.player_name}")
        st.sidebar.write(f"Casillas avanzadas: {st.session_state.position}")
        st.sidebar.write(f"Puntaje: {st.session_state.score}")
        st.sidebar.write("Cada respuesta correcta suma 10 puntos y te acerca al tesoro.")
