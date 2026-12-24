# RAG - Retrieval + Augentation + Generation
import os
from langchain.embeddings import init_embeddings
from langchain.chat_models import init_chat_model
import chromadb

llm = init_chat_model(
    model="google_genai:gemini-2.5-flash",
    api_key=os.getenv("GEMINI_API_KEY")
)

emb_model = init_embeddings(
    model="google_genai:gemini-embedding-2",
    api_key=os.getenv("GEMINI_API_KEY")
)

VECDB_PATH = "./knowledge_base"
db = chromadb.PersistentClient(VECDB_PATH)
VECDB_COLLECTION = "resumes"
collection = db.get_or_create_collection(VECDB_COLLECTION)

while True:
    question = input("Enter your query/job description: ")
    if question == "exit":
        break
    question_emb_vector = emb_model.embed_query(question)
    results = collection.query(question_emb_vector, n_results=3) # top 3 similar docs
    # for i in range(len(results["ids"][0])):
    #     print(f"Rank: {i+1}")
    #     print("ID: ", results["ids"][0][i])
    #     print("Metadata: ", results["metadatas"][0][i])
    #     print("\nResume: ", results["documents"][0][i])

    prompt = f"""
        You are HR expert in Information Technology.
        Choose the best candicate based on given Job description and available candidate resumes.
        Display resume Id or Name of the candidates and their suitable skills.

        Job description: {question}

        Available Resumes:
            {results["documents"][0]}
    """

    answer = llm.invoke(prompt)
    print("Best Candidate:", answer.content)
