# app.py (full code combining all steps)

import os

import PyPDF2
import streamlit as st
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_cohere import ChatCohere
from langchain_google_genai import ChatGoogleGenerativeAI

try:
    from streamlit.runtime.scriptrunner_utils.script_run_context import get_script_run_ctx
except ImportError:
    def get_script_run_ctx():
        return None

load_dotenv()  # Load environment variables from .env

SUPPORTED_PROVIDERS = {"gemini", "cohere"}


def in_streamlit_app():
    """Return True when the code is running under `streamlit run`."""
    return get_script_run_ctx(suppress_warning=True) is not None


def normalize_provider(model_provider):
    """Return a supported provider name or raise a clear configuration error."""
    normalized_provider = model_provider.strip().lower()
    if normalized_provider not in SUPPORTED_PROVIDERS:
        raise ValueError("MODEL_PROVIDER must be 'gemini' or 'cohere'.")
    return normalized_provider


def is_quota_exceeded_error(error):
    """Detect quota exhaustion errors across provider client wrappers."""
    error_text = str(error).upper()
    return (
        "RESOURCE_EXHAUSTED" in error_text
        or "QUOTA EXCEEDED" in error_text
        or "429" in error_text
    )


def get_default_provider():
    """Use the configured provider when present, otherwise keep Gemini as the tutorial default."""
    configured_provider = os.getenv("MODEL_PROVIDER")
    if not configured_provider:
        return "gemini"
    return normalize_provider(configured_provider)


def get_fallback_provider(model_provider):
    """Return a secondary provider when the primary one is temporarily unavailable."""
    if model_provider == "gemini" and os.getenv("COHERE_API_KEY"):
        return "cohere"
    return None

def create_client(model_provider):
    """Build the chat model selected in the UI."""
    model_provider = normalize_provider(model_provider)
    if model_provider == "cohere":
        cohere_api_key = os.getenv("COHERE_API_KEY")
        if not cohere_api_key:
            raise ValueError("Set COHERE_API_KEY before using the Cohere option.")
        return ChatCohere(
            model=os.getenv("COHERE_MODEL", "command-a-03-2025"),
            temperature=0.3,
            cohere_api_key=cohere_api_key,
        )

    google_api_key = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
    if not google_api_key:
        raise ValueError("Set GOOGLE_API_KEY or GEMINI_API_KEY before using the Gemini option.")

    os.environ["GOOGLE_API_KEY"] = google_api_key
    return ChatGoogleGenerativeAI(
        model=os.getenv("GEMINI_MODEL", "gemini-2.5-flash"),
        temperature=0.3,
    )

# Function to extract text from a PDF file
def extract_text_from_pdf(pdf_file):
    pdf_reader = PyPDF2.PdfReader(pdf_file)
    text = ""
    for page_num in range(len(pdf_reader.pages)):
        text += pdf_reader.pages[page_num].extract_text()
    return text

# Function to process the uploaded file
def process_uploaded_file(uploaded_file):
    if uploaded_file.type == "application/pdf":
        return extract_text_from_pdf(uploaded_file)
    elif uploaded_file.type == "text/plain":
        return uploaded_file.getvalue().decode("utf-8")
    else:
        return "Unsupported file type. Please upload a TXT or PDF file."

def _response_to_text(content):
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        text_parts = []
        for item in content:
            if isinstance(item, str):
                text_parts.append(item)
            elif isinstance(item, dict) and item.get("text"):
                text_parts.append(item["text"])
        return "".join(text_parts)
    return str(content)


# Define a function to generate a response from the AI given a user message
def generate_response(user_prompt, file_content=None, model_provider="gemini"):
    """
    Sends the user prompt to the selected provider and returns the AI's response.

    Parameters:
    -----------
    user_prompt : str
        The input message from the user.
    file_content : str, optional
        Content extracted from an uploaded file.
    model_provider : str, optional
        Provider name to use for the current request.

    Returns:
    --------
    tuple[str, str, str | None]
        The AI response, the provider actually used, and an optional fallback note.
    """
    active_provider = normalize_provider(model_provider)
    messages = []

    # If file content is provided, add it as context
    if file_content:
        messages.append(
            SystemMessage(
                content=(
                    "The user has uploaded a file with the following content:\n\n"
                    f"{file_content}\n\n"
                    "Please consider this information when responding to their query."
                )
            )
        )

    # Add the user's prompt
    messages.append(HumanMessage(content=user_prompt))

    try:
        response = create_client(active_provider).invoke(messages)
        return _response_to_text(response.content), active_provider, None
    except Exception as error:
        fallback_provider = get_fallback_provider(active_provider)
        if fallback_provider and is_quota_exceeded_error(error):
            fallback_response = create_client(fallback_provider).invoke(messages)
            return (
                _response_to_text(fallback_response.content),
                fallback_provider,
                "Gemini quota was exhausted, so the app switched to Cohere for this response.",
            )

        if active_provider == "gemini" and is_quota_exceeded_error(error):
            raise RuntimeError(
                "Gemini quota is exhausted. Add COHERE_API_KEY and switch the sidebar to Cohere, "
                "or set MODEL_PROVIDER=cohere before launching the app."
            ) from error

        raise

if in_streamlit_app():
    st.set_page_config(page_title="AI Chatbot", page_icon="🤖", layout="wide")
    st.title("🤖 AI Chatbot Assistant")
    st.markdown("**Welcome!** Ask anything or upload a file for the bot to analyze.")

    # Let the user switch between supported chat providers.
    if "provider_choice" not in st.session_state:
        st.session_state.provider_choice = get_default_provider().title()

    provider_choice = st.sidebar.selectbox(
        "Model provider",
        ["Gemini", "Cohere"],
        key="provider_choice",
    )

    try:
        create_client(provider_choice.lower())
    except ValueError as error:
        st.sidebar.error(str(error))
        st.stop()

    st.sidebar.caption(f"Using {provider_choice} for chat responses.")

    # File upload section in the sidebar
    uploaded_file = st.sidebar.file_uploader("Upload a file (optional):", type=["txt", "pdf"])
    file_content = None

    if uploaded_file is not None:
        st.sidebar.write("Uploaded file:", f"**{uploaded_file.name}** ({uploaded_file.size} bytes)")
        
        # Process the file and store its content
        with st.sidebar.spinner("Processing file..."):
            file_content = process_uploaded_file(uploaded_file)
        
        # Show a preview of the file content
        with st.sidebar.expander("File Content Preview"):
            st.write(file_content[:500] + "..." if len(file_content) > 500 else file_content)

    if "messages" not in st.session_state:
        st.session_state.messages = []
    if not st.session_state.messages:
        st.session_state.messages.append({"role": "assistant", "content": "Hello! I'm here to help. Feel free to ask me anything or upload a file."})

    # Display existing chat messages
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # Chat input widget for new messages
    if user_msg := st.chat_input("Type your message here..."):
        # Add user message to history and display it
        st.session_state.messages.append({"role": "user", "content": user_msg})
        with st.chat_message("user"):
            st.markdown(user_msg)

        assistant_msg = None
        # Generate assistant response with spinner
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                try:
                    assistant_msg, used_provider, provider_note = generate_response(
                        user_msg,
                        file_content,
                        provider_choice.lower(),
                    )
                except Exception as error:
                    st.error(str(error))
                else:
                    if provider_note:
                        st.session_state.provider_choice = used_provider.title()
                        st.caption(provider_note)
                    st.markdown(assistant_msg)
        # Add assistant response to history
        if assistant_msg is not None:
            st.session_state.messages.append({"role": "assistant", "content": assistant_msg})
else:
    print("Run this app with `streamlit run app.py` to launch the Streamlit UI.")