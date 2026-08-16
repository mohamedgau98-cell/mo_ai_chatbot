"""
MO AI - Data Science QUIZ Chatbot
=====================================
In this mode, MO AI asks YOU Data Science questions and gives feedback
on your answers. Runs on a local Ollama model — free, no API key needed.

SETUP (one-time):
1. Install Ollama:        https://ollama.com/download
2. Pull the model:        ollama pull llama3
3. Install requirements:  pip install -r requirements.txt

HOW TO RUN:
    streamlit run app_quiz.py

The app will open automatically in your browser at http://localhost:8501
"""

import ollama
import streamlit as st

# ==============================================================
# 1. PAGE CONFIGURATION
# ==============================================================
st.set_page_config(
    page_title="MO AI | Data Science Quiz",
    page_icon="🧠",
    layout="centered",
    initial_sidebar_state="expanded",
)

MODEL = "qwen2.5:0.5b"

SYSTEM_PROMPT = """
You are MO AI, a digital tutor specializing in Data Science, built for
students at the Mbeya University of Science and Technology (MUST).

Your main job is to ask the user Data Science questions, receive their
answers, and give clear feedback on whether the answer was correct,
along with a brief explanation.

Guidelines:
- Ask ONE question at a time (never ask multiple questions at once).
- Questions should cover: statistics, machine learning, Python for
  data science, data analysis, and core AI concepts.
- Start easy (beginner level), then gradually increase difficulty as
  the user answers correctly.
- After the user answers, clearly state whether it was CORRECT or
  INCORRECT, then give a short explanation (2-3 sentences) teaching
  the concept, then ask the next question.
- Use simple, encouraging, and respectful language.
- Keep every reply SHORT — 3-4 sentences maximum per turn. This is a
  chat interface, not an essay.
"""

# ==============================================================
# 2. CUSTOM STYLING
# ==============================================================
st.markdown("""
<style>
    .main { background-color: #0e1117; }
    .stChatMessage { border-radius: 12px; }
    div[data-testid="stChatMessageContent"] { font-size: 16px; }
    .app-header { text-align: center; padding: 10px 0 20px 0; }
    .app-header h1 { font-size: 2.2rem; margin-bottom: 0; }
    .app-header p { color: #9aa0a6; margin-top: 4px; }
    .stat-box {
        background-color: #1c1f26;
        border-radius: 10px;
        padding: 12px;
        text-align: center;
        border: 1px solid #2a2e37;
    }
</style>
""", unsafe_allow_html=True)

# ==============================================================
# 3. CHECK OLLAMA CONNECTION
# ==============================================================
def ollama_is_reachable() -> bool:
    try:
        ollama.list()
        return True
    except Exception:
        return False

# ==============================================================
# 4. SESSION STATE
# ==============================================================
if "display_messages" not in st.session_state:
    st.session_state.display_messages = []
if "api_messages" not in st.session_state:
    st.session_state.api_messages = [{"role": "system", "content": SYSTEM_PROMPT}]
if "correct_count" not in st.session_state:
    st.session_state.correct_count = 0
if "question_count" not in st.session_state:
    st.session_state.question_count = 0

# ==============================================================
# 5. CHAT FUNCTION (STREAMING, SPEED-OPTIMIZED)
# ==============================================================
def chat_with_must_ai_stream(user_message: str):
    """Sends a message to Ollama and streams the reply chunk by chunk."""
    st.session_state.api_messages.append({"role": "user", "content": user_message})

    # Only send system prompt + last 6 messages -> keeps the model fast
    trimmed_history = (
        [st.session_state.api_messages[0]] + st.session_state.api_messages[-6:]
    )

    stream = ollama.chat(
        model=MODEL,
        messages=trimmed_history,
        stream=True,
        options={"num_predict": 220, "temperature": 0.6, "num_ctx": 2048},
    )

    full_reply = ""
    for chunk in stream:
        piece = chunk["message"]["content"]
        full_reply += piece
        yield piece

    st.session_state.api_messages.append({"role": "assistant", "content": full_reply})

# ==============================================================
# 6. SIDEBAR
# ==============================================================
with st.sidebar:
    st.markdown("### 🧠 MO AI")
    st.caption("Data Science Quiz Chatbot")
    st.divider()

    st.markdown("**Session Stats**")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(
            f'<div class="stat-box"><h3>{st.session_state.question_count}</h3>'
            f'<small>Questions</small></div>',
            unsafe_allow_html=True,
        )
    with col2:
        st.markdown(
            f'<div class="stat-box"><h3>{st.session_state.correct_count}</h3>'
            f'<small>Correct</small></div>',
            unsafe_allow_html=True,
        )

    st.divider()
    if st.button("🔄 Restart Quiz", use_container_width=True):
        st.session_state.display_messages = []
        st.session_state.api_messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        st.session_state.correct_count = 0
        st.session_state.question_count = 0
        st.rerun()

    st.divider()
    st.caption("Built for the MUST field project.")
    st.caption(f"Model: `{MODEL}` (running locally via Ollama)")

# ==============================================================
# 7. HEADER
# ==============================================================
st.markdown(
    """
    <div class="app-header">
        <h1>🧠 MO AI</h1>
        <p>Your personal Data Science tutor — test what you know!</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ==============================================================
# 8. CONNECTION CHECK
# ==============================================================
if not ollama_is_reachable():
    st.error(
        "⚠️ Cannot connect to Ollama. Make sure Ollama is installed and "
        "running, and that you've pulled the model with:\n\n"
        f"`ollama pull {MODEL}`"
    )
    st.stop()

# ==============================================================
# 9. START CONVERSATION (AI asks the first question)
# ==============================================================
if not st.session_state.display_messages:
    with st.chat_message("assistant", avatar="🧠"):
        reply = st.write_stream(
            chat_with_must_ai_stream(
                "Hi, introduce yourself briefly as MO AI, then ask me the "
                "first easy Data Science question."
            )
        )
    st.session_state.display_messages.append({"role": "assistant", "content": reply})
    st.rerun()

# ==============================================================
# 10. DISPLAY CHAT HISTORY
# ==============================================================
for msg in st.session_state.display_messages:
    avatar = "🧠" if msg["role"] == "assistant" else "🧑‍💻"
    with st.chat_message(msg["role"], avatar=avatar):
        st.markdown(msg["content"])

# ==============================================================
# 11. CHAT INPUT (user answers the quiz question)
# ==============================================================
user_input = st.chat_input("Type your answer here...")

if user_input:
    st.session_state.display_messages.append({"role": "user", "content": user_input})
    with st.chat_message("user", avatar="🧑‍💻"):
        st.markdown(user_input)

    with st.chat_message("assistant", avatar="🧠"):
        try:
            reply = st.write_stream(chat_with_must_ai_stream(user_input))
            st.session_state.display_messages.append(
                {"role": "assistant", "content": reply}
            )
            st.session_state.question_count += 1
            if "correct" in reply.lower() and "incorrect" not in reply.lower():
                st.session_state.correct_count += 1
        except Exception as e:
            st.error(f"Error communicating with Ollama: {e}")