import streamlit as st
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer

# ==========================================
# DOCCHAT AI - MIDNIGHT NEURAL GLASS THEME
# ==========================================

st.set_page_config(
    page_title="DocChat AI",
    page_icon="🧠",
    layout="wide"
)

st.markdown("""
<style>

/* MAIN BACKGROUND */

.stApp {
    background:
        radial-gradient(
            circle at 15% 15%,
            rgba(91, 52, 180, 0.24),
            transparent 35%
        ),
        radial-gradient(
            circle at 85% 25%,
            rgba(0, 170, 255, 0.19),
            transparent 35%
        ),
        radial-gradient(
            circle at 50% 90%,
            rgba(112, 45, 210, 0.18),
            transparent 40%
        ),
        #050817;

    color: #E8EDFF;
}

/* ANIMATED NEURAL NETWORK BACKGROUND */

[data-testid="stAppViewContainer"] {
    position: relative;
    background-image:
        radial-gradient(
            circle,
            rgba(65, 190, 255, 0.65) 1.5px,
            transparent 3px
        ),
        radial-gradient(
            circle,
            rgba(170, 85, 255, 0.55) 1.5px,
            transparent 3px
        ),
        linear-gradient(
            120deg,
            transparent 48%,
            rgba(60, 130, 255, 0.09) 49%,
            transparent 50%
        ),
        linear-gradient(
            45deg,
            transparent 48%,
            rgba(160, 75, 255, 0.08) 49%,
            transparent 50%
        );

    background-size:
        85px 85px,
        115px 115px,
        180px 180px,
        220px 220px;

    animation: neuralFlow 18s linear infinite;
}

@keyframes neuralFlow {
    0% {
        background-position:
            0 0, 30px 40px, 0 0, 0 0;
    }

    50% {
        background-position:
            85px 85px, -85px 100px, 90px 90px, -110px 110px;
    }

    100% {
        background-position:
            170px 170px, -170px 200px, 180px 180px, -220px 220px;
    }
}


/* MAIN CONTENT */

.block-container {
    padding-top: 2.5rem;
    padding-bottom: 3rem;
    max-width: 1150px;
}

/* HEADINGS */

h1 {
    color: #FFFFFF !important;
    font-weight: 800 !important;
    text-shadow: 0 0 18px rgba(90, 140, 255, 0.65);
    letter-spacing: 1px;
}

h2, h3 {
    color: #B9C9FF !important;
    font-weight: 700 !important;
}

/* NORMAL TEXT */

p, label, li {
    color: #D4DDF5 !important;
}

/* GLASS PANELS */

[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(16, 25, 54, 0.62);
    border: 1px solid rgba(112, 145, 255, 0.35);
    border-radius: 18px;
    backdrop-filter: blur(18px);
    box-shadow:
        0 8px 35px rgba(0, 0, 0, 0.30),
        inset 0 0 20px rgba(90, 120, 255, 0.06);
    padding: 15px;
}

/* NEURAL GLOW PDF UPLOAD BOX */

[data-testid="stFileUploader"] {
    position: relative;
    background: rgba(12, 24, 58, 0.78);
    border: 1px solid rgba(65, 170, 255, 0.65);
    border-radius: 18px;
    padding: 18px;

    box-shadow:
        0 0 12px rgba(40, 145, 255, 0.20),
        inset 0 0 18px rgba(80, 110, 255, 0.12);

    animation: uploadGlow 4s ease-in-out infinite;
    transition: all 0.4s ease;
}

[data-testid="stFileUploader"]:hover {
    border-color: #65E5FF;

    box-shadow:
        0 0 18px rgba(45, 190, 255, 0.55),
        0 0 35px rgba(125, 75, 255, 0.30),
        inset 0 0 25px rgba(65, 150, 255, 0.18);

    transform: translateY(-2px);
}

@keyframes uploadGlow {
    0%, 100% {
        box-shadow:
            0 0 10px rgba(45, 145, 255, 0.20),
            inset 0 0 12px rgba(100, 100, 255, 0.08);
    }

    50% {
        box-shadow:
            0 0 24px rgba(45, 190, 255, 0.40),
            0 0 35px rgba(130, 70, 255, 0.20),
            inset 0 0 20px rgba(80, 150, 255, 0.16);
    }
}


/* TEXT INPUT */

[data-testid="stTextInput"] input {
    background: rgba(12, 20, 45, 0.90) !important;
    color: white !important;
    border: 1px solid #5369C9 !important;
    border-radius: 12px !important;
    padding: 13px !important;
}

[data-testid="stTextInput"] input:focus {
    border-color: #53CFFF !important;
    box-shadow: 0 0 14px rgba(55, 190, 255, 0.35) !important;
}

/* BUTTONS */

.stButton > button {
    background: linear-gradient(
        110deg,
        #6336D9,
        #287DEB,
        #14B9D5
    );

    color: white !important;
    border: 1px solid rgba(140, 190, 255, 0.55);
    border-radius: 12px;
    padding: 10px 25px;
    font-weight: 700;
    transition: all 0.3s ease;
    box-shadow: 0 4px 18px rgba(45, 115, 255, 0.25);
}

.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 0 24px rgba(65, 170, 255, 0.55);
    border-color: #7AE6FF;
}

/* REMOVE ALL GREEN SUCCESS BACKGROUNDS */

[data-testid="stAlert"],
[data-testid="stAlert"] > div,
[data-baseweb="notification"],
.stAlert {
    background: linear-gradient(
        110deg,
        rgba(8, 17, 43, 0.98),
        rgba(28, 20, 67, 0.98)
    ) !important;

    background-color: #10152F !important;

    border: 1px solid #398DFF !important;
    border-radius: 15px !important;

    box-shadow:
        0 0 12px rgba(35, 145, 255, 0.35),
        0 0 22px rgba(135, 65, 255, 0.15),
        inset 0 0 15px rgba(75, 110, 255, 0.10) !important;

    color: #E8F4FF !important;
}

/* SUCCESS TEXT */

[data-testid="stAlert"] p,
[data-testid="stAlert"] span {
    color: #E8F4FF !important;
    font-weight: 600 !important;
}

/* SUCCESS ICON */

[data-testid="stAlert"] svg {
    color: #55DFFF !important;
}

/* REMOVE GREEN ACCENT */

[data-testid="stAlert"]::before,
[data-testid="stAlert"] > div::before {
    background: #45CFFF !important;
    border-color: #45CFFF !important;
}


/* DIVIDERS */

hr {
    border-color: rgba(120, 145, 255, 0.25);
}

/* EXPANDERS */

[data-testid="stExpander"] {
    background: rgba(15, 25, 55, 0.75);
    border: 1px solid rgba(105, 140, 255, 0.35);
    border-radius: 14px;
}

/* REMOVE TOP HEADER BACKGROUND */

[data-testid="stHeader"] {
    background: rgba(5, 8, 23, 0.35);
}

/* FOOTER */

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)

st.title("🚀DocChat-AI")
st.write("Chat with your PDF😊!!")

Upload_file = st.file_uploader("Upload your file",type ="pdf")

if Upload_file is not None:
    pdf = PdfReader(Upload_file)
    text = ""

    for page in pdf.pages:
        text += page.extract_text() or ""
        if not text.strip():
            st.warning("No readable text found in this PDF.")

    st.success("PDF Upload Scessfully 💥🎉")
def split_text (text,chunk_size=500,overlap=100):
    chunks = []
    start = 0
    while start <len(text): 
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)
        if end >=len(text):
            break
        start = end - overlap
    return chunks 

if Upload_file is not None:
   chunks = split_text(text) 

   st.success("Text Chucks created successfully🎊!")
   st.write("Total chucks:",len(chunks))     

   model = SentenceTransformer('all-miniLM-L6-v2') 
   embeddings = model.encode(chunks)
   print(embeddings.shape)
     
   import faiss
   import numpy as np
   embeddings = np.array(embeddings).astype("float32")
   dimension = embeddings.shape[1]
   index = faiss.IndexFlatL2(dimension)
   index.add(embeddings)
   st.success("🎯Embeddings stored successfully!")
   st.write("Total vector:",index.ntotal)

question = st.text_input("Ask a question about your PDF 📑")
if st.button("Search"):
    if question.strip():
        st.write("Your question:",question)

        question_embedding = model.encode([question])
        question_embedding = np.array(question_embedding).astype("float32")
        distances,indices = index.search(question_embedding,k=3)
        retrived_chunks = [ chunks[i] for i in indices[0] if i>=0]
        st.subheader("⚡relavent information")

        for chunk in retrived_chunks:
             st.write(chunk)
    context = "\n\n".join(retrived_chunks)
    prompt = f"""
you are a helpful PDF assistent.
Answer the question using only the provided context.
if the answer is not avaliable in the context,say"the answer is not avaliable in the uploaded PDF".
context:{context}
question:{question}
Answer:"""
    st.subheader("📌AI Generated Answer")
    st.write(prompt)

from dotenv import load_dotenv
from google import genai
import os

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    st.error("Gemini API key not found!")
else:
    try:
        client = genai.Client(api_key=api_key)
        if st.button("Test Gemini"): 
             response = client.models.generate_content(model = "gemini-3.5-flash-lite",contents="Hello gemini!")
             st.success("Gemini connected!")
             st.write(response.text)
    except Exception as e:
         st.error(f"Gemini Error:{e}")    

