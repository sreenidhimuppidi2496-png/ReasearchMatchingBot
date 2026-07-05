# 🎓 AI Research Mentor Finder

## 📌 Project Overview

AI Research Mentor Finder is a Retrieval-Augmented Generation (RAG) based web application that helps students identify the most suitable faculty mentor based on their research interests.

Instead of relying on simple keyword matching, the system uses semantic search with vector embeddings to understand the meaning of a student's query and retrieve the most relevant faculty profiles. It then generates an AI-powered explanation describing why the recommended faculty members are a good match.

This project was developed as part of a hackathon to demonstrate the practical use of Generative AI and Retrieval-Augmented Generation in higher education.

---

# 🎯 Problem Statement

Students often struggle to identify the right faculty mentor whose research interests align with their own. Manually searching through faculty profiles is time-consuming and may overlook suitable mentors.

This project provides an intelligent recommendation system that simplifies faculty selection using AI.

---

# ✨ Features

* 🔍 Semantic search using Sentence Transformers
* 📚 Faculty profile retrieval using ChromaDB
* 🤖 AI-generated recommendation using Gemini
* 🎓 Faculty recommendation cards
* ⭐ Match score display
* 📜 Search history
* 🚫 No-match detection for unrelated queries
* 💻 Interactive Streamlit web interface
* 🎨 Clean and user-friendly UI

---

# 🛠️ Tech Stack

* Python
* Streamlit
* ChromaDB
* Sentence Transformers
* Google Gemini API
* python-dotenv

---

# 🧠 System Architecture

```text
Student Query
      │
      ▼
Sentence Transformer
      │
      ▼
Vector Embedding
      │
      ▼
ChromaDB Vector Database
      │
      ▼
Top Matching Faculty Profiles
      │
      ▼
Gemini AI
      │
      ▼
Faculty Recommendation + Explanation
      │
      ▼
Streamlit User Interface
```

---

# 📂 Project Structure

```text
ResearchMatchingBot/
│
├── streamlit_app.py
├── requirements.txt
├── README.md
├── .env
│
├── chroma_db/
│
├── data/
│   ├── faculty1.txt
│   ├── faculty2.txt
│   ├── faculty3.txt
│   └── ...
│
└── src/
    ├── build_vector_db.py
    └── query_vector_db.py
```

---

# ⚙️ Installation

Clone the repository:

```bash
git clone <repository-url>
```

Navigate to the project folder:

```bash
cd ResearchMatchingBot
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Create a `.env` file and add your Gemini API key:

```text
GOOGLE_API_KEY=YOUR_API_KEY
```

Run the application:

```bash
streamlit run streamlit_app.py
```

---

# 🚀 How to Use

1. Launch the Streamlit application.
2. Enter your research interest.
3. Click **Find Faculty**.
4. View the recommended faculty members.
5. Read the AI-generated explanation.
6. Review previous searches in the sidebar.

---

# 💡 Sample Queries

* Artificial Intelligence
* Machine Learning
* Data Analytics
* Cyber Security
* Blockchain
* Deep Learning
* Cloud Computing
* Internet of Things
* Natural Language Processing

---

# 📈 Example Output

The application displays:

* Faculty Name
* Department
* Designation
* Research Areas
* Projects
* Keywords
* Match Score
* AI-generated explanation

---

# 🔮 Future Enhancements

* Faculty profile images
* Email/contact integration
* Research paper recommendations
* Multi-language support
* Voice-based search
* Student authentication
* Advanced ranking and filtering
* PDF export of recommendations

---
## 📸 Screenshots

### 🏠 Home Page

![Home Page](screenshots/home_page.png)

---

### 🔍 Faculty Recommendation

![Faculty Recommendation](screenshots/search_result.png)

---

### ❌ No Match Found

![No Match](screenshots/no_match.png)

---

### 📜 Search History

![Search History](screenshots/search_history.png)
# 👥 Team

**Team Name:** *VISION AI*

**Members:**

* M. Sreenidhi
* K. Keerthana
* G. Ishwarya
* 

---

# 🙏 Acknowledgements

* Google Gemini API
* ChromaDB
* Sentence Transformers
* Streamlit
* Hugging Face

---

# 📜 License

This project was developed for educational and hackathon purposes.
