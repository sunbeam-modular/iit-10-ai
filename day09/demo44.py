# DirectoryLoader + TextLoader demo
from langchain_community.document_loaders import DirectoryLoader
from langchain_community.document_loaders import TextLoader
dirpath = r"D:\Nilesh\Internship\IIT-10\iit-10-mern\private\books"

loader = DirectoryLoader(dirpath, 
                glob=["**/*.txt"],
                loader_cls=TextLoader)
docs = loader.load()
for doc in docs:
    print(doc.metadata, "\n")
    print(doc.page_content)
    print("=" * 60)
