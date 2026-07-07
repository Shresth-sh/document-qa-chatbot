from src.pdf_processor import process_pdf
from src.vector_store import create_vector_store
from src.retriever import retrieve_context
from src.prompt import build_prompt
from src.chatbot import ask_gemini

import streamlit as st

# ==========================================================
# PAGE CONFIG
# ==========================================================

st.set_page_config(
    page_title="AI Document Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ==========================================================
# CUSTOM CSS
# ==========================================================

st.markdown("""
<style>

html, body, [class*="css"]{
    font-family: "Inter", sans-serif;
}

.block-container{
    padding-top:2rem;
    padding-bottom:2rem;
}

.main-title{
    text-align:center;
    font-size:46px;
    font-weight:700;
    color:#4F8BF9;
}

.sub-title{
    text-align:center;
    color:#A0A0A0;
    font-size:18px;
    margin-bottom:30px;
}

.answer-box{
    background:#1F2937;
    color:white;
    padding:22px;
    border-radius:15px;
    border-left:6px solid #4F8BF9;
    font-size:18px;
    line-height:1.8;
}

.stButton>button{
    width:100%;
    height:55px;
    border-radius:12px;
    font-size:18px;
    font-weight:bold;
    background:#4F8BF9;
    color:white;
}

.stButton>button:hover{
    background:#2563EB;
    color:white;
}

footer{
    visibility:hidden;
}

header{
    visibility:hidden;
}

</style>
""", unsafe_allow_html=True)

# ==========================================================
# SESSION STATE
# ==========================================================

if "vector_store" not in st.session_state:
    st.session_state.vector_store = None

if "pdf_name" not in st.session_state:
    st.session_state.pdf_name = None

# ==========================================================
# SIDEBAR
# ==========================================================

with st.sidebar:

    st.title("🤖 AI Assistant")

    st.success("🟢 Ready")

    st.divider()

    st.subheader("Technology")

    st.write("✅ Google Gemini")
    st.write("✅ LangChain")
    st.write("✅ FAISS")
    st.write("✅ Streamlit")

    st.divider()

    st.subheader("Project")

    st.info("""
AI Document Question Answering System

Upload any PDF

Ask Questions

Get AI Answers

Built using RAG Architecture.
""")

# ==========================================================
# HEADER
# ==========================================================

st.markdown(
    """
<div class="main-title">
🤖 AI Document Assistant
</div>
""",
    unsafe_allow_html=True,
)

st.markdown(
    """
<div class="sub-title">
Powered by Gemini • LangChain • FAISS
</div>
""",
    unsafe_allow_html=True,
)

st.divider()

st.subheader("📄 Upload Document")

uploaded_file = st.file_uploader(
    "Choose your PDF",
    type=["pdf"],
)

question = st.text_input(
    "💬 Ask a question..."
)
# ==========================================================
# PDF PROCESSING
# ==========================================================

if uploaded_file is not None:

    # Process PDF only once
    if st.session_state.pdf_name != uploaded_file.name:

        with st.spinner("📄 Processing your document..."):

            chunks = process_pdf(uploaded_file)

            st.session_state.vector_store = create_vector_store(
                chunks
            )

            st.session_state.pdf_name = uploaded_file.name

        st.success("✅ PDF processed successfully!")

    else:

        st.success("✅ PDF already loaded.")

    st.info(f"📂 Current Document : {uploaded_file.name}")

    st.divider()

    st.subheader("🚀 Ask AI")

    ask_button = st.button(
        "Ask AI",
        use_container_width=True,
    )

else:

    st.warning("📄 Please upload a PDF to begin.")

    ask_button = False
    # ==========================================================
# ASK AI
# ==========================================================

if ask_button:

    # Empty Question Validation
    if question.strip() == "":

        st.warning("⚠️ Please enter a question.")

    else:

        with st.spinner("🧠 AI is thinking..."):

            # -------------------------------
            # Retrieve Context
            # -------------------------------

            context = retrieve_context(
                st.session_state.vector_store,
                question,
            )

            # -------------------------------
            # Build Prompt
            # -------------------------------

            prompt = build_prompt(
                context,
                question,
            )

            # -------------------------------
            # Ask Gemini
            # -------------------------------

            answer = ask_gemini(
                prompt
            )

        st.divider()

        st.subheader("🤖 AI Response")

        st.markdown(
            f"""
<div class="answer-box">

{answer}

</div>
""",
            unsafe_allow_html=True,
        )

        st.divider()

        with st.expander(
            "📚 Retrieved Context",
            expanded=False,
        ):

            st.text(context)

        st.download_button(
            label="📥 Download Answer",
            data=answer,
            file_name="answer.txt",
            mime="text/plain",
            use_container_width=True,
        )
        # ==========================================================
# FOOTER
# ==========================================================

st.divider()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Vector Database",
        "FAISS"
    )

with col2:
    st.metric(
        "LLM",
        "Gemini 2.5 Flash"
    )

with col3:
    st.metric(
        "Embedding",
        "Gemini Embedding"
    )

st.divider()

with st.expander("💡 Tips", expanded=False):

    st.markdown("""
### Best Results

- Ask clear questions.
- Upload text-based PDFs.
- Avoid scanned image PDFs.
- Ask one question at a time.

Examples

- How many annual leaves?
- What is the maternity leave policy?
- How many sick leaves are available?
- Explain the leave approval process.
""")

st.markdown(
"""
<div style="text-align:center;
padding:20px;
color:gray;
font-size:15px;">

Made with ❤️ using

<b>LangChain</b> • <b>Google Gemini</b> • <b>FAISS</b> • <b>Streamlit</b>

</div>
""",
unsafe_allow_html=True,
)