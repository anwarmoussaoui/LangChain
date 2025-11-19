from langchain_ollama import OllamaEmbeddings, OllamaLLM
from langchain_community.document_loaders import PyPDFLoader
from langchain_ollama import OllamaEmbeddings, OllamaLLM
from langchain_community.vectorstores import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_community.vectorstores import Chroma
from langchain_community.document_loaders import PyPDFLoader

emb = OllamaEmbeddings(model="nomic-embed-text")
splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=100)

def index_pdf(path):
    loader = PyPDFLoader(path)
    docs = loader.load()
    chunks = splitter.split_documents(docs)
    Chroma.from_documents(chunks, emb, persist_directory="db")

# Index all PDFs you want
#index_pdf("CV_Moussaoui_Anwar.pdf")


# Load Vector Store
db = Chroma(persist_directory="db", embedding_function=emb)

# LLM
llm = OllamaLLM(model="llama3.2")

def ask(q):
    docs = db.similarity_search(q, k=4)
    context = "\n".join([d.page_content for d in docs])
    prompt = f"Use ONLY the following context:\n{context}\n\nAnswer the question: {q}"
    return llm.invoke(prompt)

print(ask("what companies should anwar shpuld apply to and for what field?")) 
