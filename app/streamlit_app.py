
import os
import requests
import streamlit as st


# --------------------------------------------------
# Configuration
# --------------------------------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

APP_ICON = os.path.abspath(
    os.path.join(BASE_DIR, "..", "assets", "arabic_english.png")
)

API_URL = os.getenv(
    "API_URL",
    "http://127.0.0.1:8000/ask"
)


# Page configuration must come before other Streamlit commands
st.set_page_config(
    page_title="Arabic-English RAG Assistant",
    page_icon=APP_ICON,
    layout="centered"
)


# --------------------------------------------------
# Application Header
# --------------------------------------------------

col1, col2 = st.columns(
    [1, 4],
    vertical_alignment="center"
)

with col1:
    st.image(APP_ICON, width=1200)

with col2:
    st.title("Arabic-English Assistant")

st.subheader("Your bilingual AI document assistant")


# --------------------------------------------------
# Language Selection
# --------------------------------------------------

if "language" not in st.session_state:
    st.session_state.language = "English"

col1, col2 = st.columns(2)

with col1:
    if st.button("🇬🇧 English", use_container_width=True):
        st.session_state.language = "English"

with col2:
    if st.button("🇸🇦 العربية", use_container_width=True):
        st.session_state.language = "Arabic"


# Welcome messages
welcome_messages = {
    "English": "Ask me anything about your uploaded documents.",
    "Arabic": "يمكنك طرح أي سؤال حول المستندات التي قمت بتحميلها."
}

st.write(welcome_messages[st.session_state.language])


# --------------------------------------------------
# Conversation History
# --------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []


# Clear conversation
if st.button("🗑️ Clear conversation"):

    st.session_state.messages = []
    st.rerun()


# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# --------------------------------------------------
# Chat Interface
# --------------------------------------------------

input_placeholders = {
    "English": "Ask your question...",
    "Arabic": "اكتب سؤالك هنا..."
}

question = st.chat_input(
    input_placeholders[st.session_state.language]
)


# --------------------------------------------------
# FastAPI Communication
# --------------------------------------------------

if question:

    # Display user question
    st.session_state.messages.append(
        {"role": "user", "content": question}
    )

    with st.chat_message("user"):
        st.markdown(question)

    # Generate assistant response
    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            try:

                response = requests.post(
                    API_URL,
                    json={"question": question},
                    timeout=120
                )

                response.raise_for_status()

                answer = response.json()["answer"]

                st.markdown(answer)

                st.session_state.messages.append(
                    {"role": "assistant", "content": answer}
                )

            except requests.exceptions.Timeout:

                st.error(
                    "The request timed out. Please try again."
                )

            except requests.exceptions.RequestException as error:

                st.error(
                    f"Could not contact the AI assistant: {error}"
                )

            except (ValueError, KeyError):

                st.error(
                    "The API returned an invalid response."
                )
