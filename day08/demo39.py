# load all resume pdfs + convert to embedding vector + store in chromadb
import os
from pathlib import Path
from langchain_docling.loader import DoclingLoader
from langchain_docling.loader import ExportType
from langchain.embeddings import init_embeddings
import chromadb

folder_path = r"D:\Nilesh\Internship\IIT-10\GenAI\private\fake-resumes"
folder = Path(folder_path)
pdf_paths = [str(path) for path in folder.glob("*.pdf")]
# for pdf_path in pdf_paths:
#     print(pdf_path)

loader = DoclingLoader(pdf_paths, export_type=ExportType.MARKDOWN) # default export=DOC_CHUNCKS
docs = loader.load()
print("number of docs:", len(docs), "\n\n")

# separate -- pdf contents, metadata, pdf names
resume_texts = [doc.page_content for doc in docs]
resume_infos = [doc.metadata for doc in docs]
resume_ids = [Path(path).name for path in pdf_paths]

# for id in resume_ids:
#     print("id:", id)
# print("-" * 40)
# for info in resume_infos:
#     print("info:", info, "\n")
# print("-" * 40)
# for text in resume_texts:
#     print("text:", text, "\n\n")

# create embedding model and embed all the documents
emb_model = init_embeddings(
    model="google_genai:gemini-embedding-2",
    api_key=os.getenv("GEMINI_API_KEY")
)
emb_vectors = emb_model.embed_documents(resume_texts)

# create chromadb database and store all vectors in it.
try:
    VECDB_PATH = "./knowledge_base"
    db = chromadb.PersistentClient(VECDB_PATH)
    VECDB_COLLECTION = "resumes"
    collection = db.get_or_create_collection(VECDB_COLLECTION)
    collection.add(ids=resume_ids, embeddings=emb_vectors, metadatas=resume_infos, documents=resume_texts)
    print(f"Resume Emb Vectors Saved in Database: {len(docs)}")
except Exception as err:
    print("ERROR:", err)
