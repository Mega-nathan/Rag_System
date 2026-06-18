from preprocessing  import process_all_Pdfs,split_documents
from embeddings import EmbeddingManager
from vectorstore import VectorStore

def ingest_pipeline():

    all_pdf_document = process_all_Pdfs("../data/pdfs")
    chunks = split_documents(all_pdf_document)

    embedding_manager = EmbeddingManager(model_name="BAAI/bge-small-en-v1.5")
    vectorstore = VectorStore()

    texts = [doc.page_content for doc in chunks]
    embeddings = embedding_manager.generate_embeddings(
        texts,
        batch_size=256
    )

    vectorstore.add_documents(chunks, embeddings)


if __name__ == "__main__":
    ingest_pipeline()
