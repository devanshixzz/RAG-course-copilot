import streamlit as st
from utils.rag import ask_rag

# =====================================
# PAGE CONFIG
# =====================================

st.set_page_config(
    page_title="Himshikhar Agentic AI Copilot",
    page_icon="HM",
    layout="wide"
)

# =====================================
# SESSION STATE
# =====================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "question" not in st.session_state:
    st.session_state.question = ""

# =====================================
# SIDEBAR
# =====================================

with st.sidebar:
    st.title("Himshikhar Copilot")
    st.caption("AI-Powered Learning Assistant")
    st.divider()

    dark_mode = st.checkbox("Dark Mode", value=True)

    st.divider()

    if st.button("➕ New Chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.question = ""
        st.rerun()

    st.markdown("### Suggested Questions")

    suggestions = [
        "What is Agentic AI?",
        "Explain Perceptron",
        "What is RAG?",
        "Explain CNN",
        "What are Hyperparameters?",
        "Summarize today's lecture"
    ]

    for q in suggestions:
        if st.button(q, use_container_width=True):
            st.session_state.question = q

    st.divider()

    st.markdown(
        """
### About

Ask questions from:

* Course Notes
* Assignments
* Research Papers
* Lecture Material

Answers are grounded in your uploaded Himshikhar content.
"""
    )

# =====================================
# THEME COLORS
# =====================================

if dark_mode:
    BG = "#0B1220"
    CARD = "#111827"
    BORDER = "#374151"
    TEXT = "#F8FAFC"

else:
    BG = "#F8FAFC"
    CARD = "#FFFFFF"
    BORDER = "#D1D5DB"
    TEXT = "#111827"

# =====================================
# CSS
# =====================================

st.markdown(
    f"""
<style>

.stApp {{
    background-color: {BG};
    color: {TEXT};
}}

.hero {{
    padding: 20px;
    border-radius: 24px;
    text-align: center;
    background: linear-gradient(135deg, #4F46E5, #7C3AED);
    color: white;
    margin-bottom: 25px;
}}

.answer-card {{
    background: {CARD};
    border: 1px solid {BORDER};
    padding: 20px;
    border-radius: 16px;
}}

.source-card {{
    background: {CARD};
    border: 1px solid {BORDER};
    padding: 10px;
    border-radius: 12px;
    margin-bottom: 8px;
}}

</style>
""",
    unsafe_allow_html=True,
)

# =====================================
# HERO
# =====================================

st.markdown(
    """
<div class="hero">
    <h1>Himshikhar Copilot</h1>
    <p>AI-Powered Learning Assistant for the Himshikhar Agentic AI Program</p>
</div>
""",
    unsafe_allow_html=True,
)


# =====================================
# CHAT HISTORY
# =====================================

for msg in st.session_state.messages:

    if msg["role"] == "user":

        with st.chat_message("user"):
            st.write(msg["content"])

    else:

        with st.chat_message("assistant"):

            st.markdown(
                f"""
<div class="answer-card">
{msg["content"]}
</div>
""",
                unsafe_allow_html=True,
            )

            st.download_button(
                "📥 Download Answer",
                data=msg["content"],
                file_name="himshikhar_answer.txt",
                key=f"download_{hash(msg['content'])}"
            )

            with st.expander("📚 Sources & References"):

                for source in msg.get("sources", []):

                    st.markdown(
                        f"""
<div class="source-card">
📄 {source}
</div>
""",
                        unsafe_allow_html=True,
                    )

# =====================================
# CHAT INPUT
# =====================================

question = st.chat_input(
    "Ask anything about your Himshikhar material..."
)

if question:

    # Show user message immediately

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):

        thinking = st.empty()

        thinking.info(
            "🔍 Searching course material..."
        )

        result = ask_rag(question)

        thinking.empty()

        st.markdown(
            f"""
<div class="answer-card">
{result["answer"]}
</div>
""",
            unsafe_allow_html=True,
        )

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": result["answer"],
            "sources": result["sources"]
        }
    )

    st.rerun()

# =====================================
# FOOTER
# =====================================

st.divider()

st.caption(
    "Himshikhar Agentic AI Course Assistant • Powered by Ollama, FAISS and Local RAG"
)