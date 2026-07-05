import chromadb
from sentence_transformers import SentenceTransformer
import google.generativeai as genai
from dotenv import load_dotenv
import os

# Load API Key
load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# Gemini Model
model = genai.GenerativeModel("gemini-2.5-flash")

# Embedding Model
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

# ChromaDB
client = chromadb.PersistentClient(path="chroma_db")
collection = client.get_collection("faculty_profiles")

print("🎓 Research Matching Chatbot Started!")

while True:

    query = input("\nStudent: ")

    if query.lower() == "exit":
        break

    # Convert student query into embedding
    query_embedding = embedding_model.encode(query).tolist()

    # Search ChromaDB
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=3
    )

    context = "\n\n".join(results["documents"][0])

    prompt = f"""
You are a university research assistant.

Using ONLY the faculty information below, recommend the most suitable faculty member.

Faculty Information:
{context}

Student Interest:
{query}

Answer in a friendly manner.
Mention:
1. Faculty Name
2. Department
3. Why they are suitable
4. Research Areas
"""

    response = model.generate_content(prompt)

    print("\n🤖 Chatbot:\n")
    print(response.text)