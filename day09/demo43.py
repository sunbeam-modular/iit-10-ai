# CSVLoader demo
from langchain_community.document_loaders import CSVLoader
filepath = r"D:\Nilesh\Internship\IIT-10\iit-10-ai\private\emp_hdr.csv"
loader = CSVLoader(filepath, source_column="empno")
docs = loader.load()
for doc in docs:
    print(doc.metadata, "\n")
    print(doc.page_content)
    print("=" * 60)
