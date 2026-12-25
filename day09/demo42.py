# TextLoader demo
from langchain_community.document_loaders import TextLoader
filepath = r"D:\Nilesh\Internship\IIT-10\iit-10-mern\private\books\book1.txt"
loader = TextLoader(filepath)
docs = loader.load()
for doc in docs:
    print(doc.metadata, "\n")
    print(doc.page_content)
    print("=" * 60)
