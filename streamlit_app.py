import streamlit as st
import uuid
from pathlib import Path
from dotenv import load_dotenv
from PyPDF2 import PdfReader

from langchain_text_splitters import RecursiveCharacterTextSplitter

# Import graph and vector store
from src.graph.builder import graph
from src.vectorstore.pinecone_store import insert


# ----------------- Load ENV -----------------
load_dotenv()


# ----------------- Page Config -----------------
st.set_page_config(
    page_title="Multi-Agent RAG Chatbot",
    page_icon="🤖",
    layout="wide"
)


# ----------------- Title -----------------
st.title("🤖 Multi-Agent RAG Chatbot")

st.markdown("""
### Instructions:
• Ask general questions → Chat Agent  
• Ask about uploaded document → RAG Agent  
• Ask latest news → News Agent  
• Ask realtime info → Web Agent  

Upload a PDF/TXT and ask questions about it.
""")


# ----------------- Session State -----------------

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Thread ID for LangGraph memory persistence
if "thread_id" not in st.session_state:
    st.session_state.thread_id = str(uuid.uuid4())

# Track uploaded files to prevent duplicate insert
if "uploaded_files" not in st.session_state:
    st.session_state.uploaded_files = set()

# Track document availability (CRITICAL FOR RAG ROUTING)
if "document_available" not in st.session_state:
    st.session_state.document_available = False


# ----------------- File Upload -----------------

uploaded_file = st.file_uploader(
    "Upload a PDF or TXT file",
    type=["pdf", "txt"]
)


if uploaded_file:

    filename = Path(uploaded_file.name).name

    # Prevent duplicate upload
    if filename not in st.session_state.uploaded_files:

        try:

            text = ""

            # ---------------- PDF Processing ----------------
            if uploaded_file.type == "application/pdf":

                reader = PdfReader(uploaded_file)

                for page in reader.pages:

                    extracted = page.extract_text()

                    if extracted:
                        text += extracted + "\n"


            # ---------------- TXT Processing ----------------
            elif uploaded_file.type == "text/plain":

                text = uploaded_file.read().decode("utf-8")


            # ---------------- Split into chunks ----------------
            splitter = RecursiveCharacterTextSplitter(
                chunk_size=1000,
                chunk_overlap=200,
                separators=["\n\n", "\n", ".", " ", ""]
            )

            chunks = splitter.split_text(text)


            # ---------------- Insert into Pinecone ----------------
            for chunk in chunks:

                insert(
                    chunk,
                    metadata={
                        "text": chunk,
                        "source": filename
                    }
                )


            # ---------------- Update session state ----------------
            st.session_state.uploaded_files.add(filename)

            # CRITICAL: Enable RAG routing
            st.session_state.document_available = True


            st.success(
                f"✅ Uploaded {len(chunks)} chunks from '{filename}'"
            )


        except Exception as e:

            st.error(f"Upload failed: {str(e)}")


# ----------------- Display Chat History -----------------

for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):

        st.markdown(msg["content"])


# ----------------- Chat Input -----------------

user_input = st.chat_input("Type your question...")


# ----------------- Handle User Input -----------------

if user_input:

    # Display user message immediately
    with st.chat_message("user"):
        st.markdown(user_input)


    try:

        # ---------------- Invoke LangGraph ----------------

        result = graph.invoke(

            {

                "user_input": user_input,

                "messages": st.session_state.messages,

                "documents": [],

                # CRITICAL FIX: Always pass document status
                "document_available": st.session_state.document_available,

                "next_agent": "",

                "response": "",

                "source": None

            },

            config={

                "configurable": {

                    # Enables persistent memory per session
                    "thread_id": st.session_state.thread_id

                }

            }

        )


        assistant_reply = result.get(
            "response",
            "No response generated."
        )


    except Exception as e:

        assistant_reply = f"Error: {str(e)}"


    # Display assistant reply
    with st.chat_message("assistant"):

        st.markdown(assistant_reply)


    # ---------------- Save conversation memory ----------------

    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": assistant_reply
        }
    )