import chromadb
chroma_client = chromadb.Client()

collection_name = "test_collection"

collection = chroma_client.get_or_create_collection(collection_name)

documents = [
    {
        "id": "doc_1",
        "text": "Retrieval-Augmented Generation (RAG) combines an embedding-based retriever with a generative LLM to answer questions grounded in external documents."
    },
    {
        "id": "doc_2",
        "text": "Vector embeddings convert text chunks into dense numerical arrays so semantic similarity can be measured using cosine similarity."
    },
    {
        "id": "doc_3",
        "text": "Smaller chunk sizes improve retrieval precision for specific facts, while overlapping tokens preserve context across chunk boundaries."
    }
]


#add text document to collection

for doc in documents:
    collection.upsert(ids=doc["id"],documents=[doc["text"]]) #upsert not add same docs again again when we run the python script, (refer chromadb documentations)


#efine a query text
query_text = "Hello, World"

results = collection.query(
    query_texts=[query_text],
    n_results=3,
)

print(results)