import streamlit as st
import google.generativeai as genai
from pypdf import PdfReader
from dotenv import load_dotenv
from vector import create_vector_store
import os


load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel(
    "gemini-3-flash-preview"
)


st.set_page_config(
    page_title="AI Knowledge Assistant",
    page_icon="🤖",
    layout="wide"
)


st.sidebar.title("🤖 AI Knowledge Assistant")

st.sidebar.write(
    """
    AI powered PDF chatbot using:

    • Gemini API  
    • RAG Architecture  
    • FAISS Vector Search  
    • Streamlit
    """
)


st.sidebar.info(
    "Upload a PDF and ask questions from your document."
)



st.title("📄 AI PDF Knowledge Assistant")





if "messages" not in st.session_state:
    st.session_state.messages = []


if "vector_store" not in st.session_state:
    st.session_state.vector_store = None



uploaded_file = st.file_uploader(
    "Upload your document",
    type=["pdf"]
)



if uploaded_file:


    if st.session_state.vector_store is None:


        with st.spinner("Reading and understanding PDF..."):


            reader = PdfReader(uploaded_file)


            text = ""


            for page in reader.pages:

                content = page.extract_text()

                if content:
                    text += content



            st.session_state.vector_store = create_vector_store(text)



        st.success("Document ready! Ask anything 🚀")




    for message in st.session_state.messages:


        with st.chat_message(message["role"]):

            st.write(message["content"])




    question = st.chat_input(
        "Ask something about your PDF..."
    )



    if question:


        st.session_state.messages.append(
            {
                "role":"user",
                "content":question
            }
        )


        with st.chat_message("user"):

            st.write(question)




        docs = st.session_state.vector_store.similarity_search(
            question,
            k=2
        )


        context = ""


        for doc in docs:

            context += doc.page_content + "\n"



        prompt = f"""

Answer using only the provided document context.

Context:

{context}


Question:

{question}

"""



        with st.chat_message("assistant"):


            with st.spinner("Thinking..."):


                response = model.generate_content(prompt)


                answer = response.text



            st.write(answer)



        st.session_state.messages.append(
            {
                "role":"assistant",
                "content":answer
            }
        )




if st.sidebar.button("🗑 Clear Chat"):

    st.session_state.messages = []

    st.session_state.vector_store = None

    st.rerun()