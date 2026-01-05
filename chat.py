from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

INDEX_PATH = "lease_index"

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vectorstore = FAISS.load_local(
    INDEX_PATH,
    embeddings,
    allow_dangerous_deserialization=True
)

def ask(question):
    docs = vectorstore.similarity_search(question, k=3)

    if not docs:
        return "The lease does not  have this information."

    answers = []
    for d in docs:
        page = d.metadata.get("page", "Unknown")
        text = d.page_content.strip()
        answers.append(f"{text}\n(Source: Page {page})")

    return "\n\n---\n\n".join(answers)


if __name__ == "__main__":
    print(ask("When does rent begin?"))
