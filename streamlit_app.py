import streamlit as st
import chromadb
from sentence_transformers import SentenceTransformer
import google.generativeai as genai
import os
from dotenv import load_dotenv

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AI Research Mentor Finder",
    page_icon="🎓",
    layout="wide"
)

# ---------------- SESSION STATE (HISTORY FIX) ----------------
if "history" not in st.session_state:
    st.session_state.history = []

# ---------------- CSS ----------------
st.markdown("""
<style>
.card {
    background-color: #1e1e2f;
    padding: 20px;
    border-radius: 12px;
    margin: 10px 0px;
    box-shadow: 0px 0px 8px rgba(0,255,200,0.2);
}

.title {
    text-align: center;
    font-size: 38px;
    color: #00ffcc;
    font-weight: bold;
}

.subtitle {
    text-align: center;
    color: #cccccc;
    margin-bottom: 20px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown("<div class='title'>🎓 AI Research Mentor Finder</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Find the best faculty based on your research interest using AI</div>", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
st.sidebar.title("📂 Student Panel")

student_name = st.sidebar.text_input("👤 Name")
dept = st.sidebar.selectbox("🏢 Department", ["CSE", "AI/ML", "DS", "ECE"])
year = st.sidebar.selectbox("📘 Year", ["1st", "2nd", "3rd", "4th"])

st.sidebar.markdown("---")
st.sidebar.write("📜 Search History")

if len(st.session_state.history) == 0:
    st.sidebar.info("No history yet")
else:
    for item in reversed(st.session_state.history[-10:]):
        st.sidebar.markdown(f"- {item}")

# ---------------- INPUT ----------------
query = st.text_area("💬 Enter your research interest")
search = st.button("🔍 Find Faculty")

# ---------------- MODELS ----------------
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

client = chromadb.PersistentClient(path="chroma_db")
collection = client.get_collection("faculty_profiles")

# OPTIONAL GEMINI (SAFE HANDLING)
load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

genai.configure(api_key=api_key)
model = genai.GenerativeModel("gemini-2.5-flash")

# ---------------- RAG FUNCTION ----------------
def search_faculty(query):
    query_embedding = embedding_model.encode(query).tolist()

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=3
    )

    docs = results["documents"][0]
    distances = results["distances"][0]

    return docs, distances

# ---------------- MAIN LOGIC ----------------
if search:

    if query.strip() == "":
        st.warning("⚠ Please enter a research interest")

    else:

        # Save history
        if query not in st.session_state.history:
            st.session_state.history.append(query)

        with st.spinner("🤖 Searching best faculty..."):
            docs, distances = search_faculty(query)

        # ---------------- FILTER ----------------
        valid_results = []
        valid_distances = []

        for doc, dist in zip(docs, distances):
            if dist < 1.2:
                valid_results.append(doc)
                valid_distances.append(dist)

        # ---------------- NO MATCH ----------------
        if len(valid_results) == 0:
            st.error("❌ No matching faculty found for your research interest.")
            st.stop()

        st.success("✅ Best Matches Found!")

        # ---------------- GEMINI EXPLANATION ----------------
        prompt = f"""
You are a university AI assistant.

Student Interest:
{query}

Faculty Data:
{valid_results}

Explain why these faculty are suitable.
"""

        response = model.generate_content(prompt)

        # ---------------- DISPLAY RESULTS ----------------
        for i, doc in enumerate(valid_results):

            lines = doc.split("\n")

            faculty_name = ""
            department = ""
            designation = ""
            research = ""
            projects = ""
            keywords = ""

            for line in lines:
                if "Faculty Name" in line:
                    faculty_name = line.split("Faculty Name:")[-1].strip()
                elif "Department" in line:
                    department = line.split("Department:")[-1].strip()
                elif "Designation" in line:
                    designation = line.split("Designation:")[-1].strip()
                elif "Research Areas" in line:
                    research = line.split("Research Areas:")[-1].strip()
                elif "Projects" in line:
                    projects = line.split("Projects:")[-1].strip()
                elif "Keywords" in line:
                    keywords = line.split("Keywords:")[-1].strip()

            score = max(0, (1 - valid_distances[i]) * 100)

            st.markdown(f"""
            <div class="card">

            <h3>👨‍🏫 {faculty_name}</h3>

            <p>🏢 <b>Department:</b> {department}</p>
            <p>🎓 <b>Designation:</b> {designation}</p>
            <p>🧠 <b>Research Areas:</b> {research}</p>
            <p>📂 <b>Projects:</b> {projects}</p>
            <p>🔑 <b>Keywords:</b> {keywords}</p>

            <p style="color:#00ff99;"><b>⭐ Match Score: {round(score, 2)}%</b></p>

            </div>
            """, unsafe_allow_html=True)

        st.markdown("### 🤖 AI Explanation")
        st.write(response.text)