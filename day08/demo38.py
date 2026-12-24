# load all resume pdfs in given folder
from pathlib import Path
from langchain_docling.loader import DoclingLoader
from langchain_docling.loader import ExportType
 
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

for id in resume_ids:
    print("id:", id)
print("-" * 40)
for info in resume_infos:
    print("info:", info, "\n")
print("-" * 40)
for text in resume_texts:
    print("text:", text, "\n\n")
