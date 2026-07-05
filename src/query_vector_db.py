import chromadb
from sentence_transformers import SentenceTransformer

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Connect to ChromaDB
client = chromadb.PersistentClient(path="chroma_db")

# Open collection
collection = client.get_collection("faculty_profiles")

print("Faculty Research Chatbot Ready!")

while True:

    query = input("\nEnter your research interest (type 'exit' to quit): ")

    if query.lower() == "exit":
        break

    # Convert query to embedding
    query_embedding = model.encode(query).tolist()

    # Search
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=3
    )

    print("\nTop Matching Faculty:\n")

    documents = results["documents"][0]
    ids = results["ids"][0]

    for i in range(len(documents)):
        print(f"Result {i+1}")
        print("----------------------------")
        print(f"File : {ids[i]}")
        print(documents[i])
        print("----------------------------")