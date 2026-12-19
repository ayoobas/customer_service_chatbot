# import os

# from typing import List
# from dotenv import load_dotenv
# from pinecone import Pinecone

# from langchain_core.documents import Document
# from langchain_openai import OpenAIEmbeddings
# from langchain_pinecone import PineconeVectorStore
# from langchain_text_splitters import RecursiveCharacterTextSplitter

# from langchain_community.document_loaders import (
#     PyPDFLoader,
#     Docx2txtLoader,
#     UnstructuredHTMLLoader
# )

# load_dotenv()

# # Initialize text splitter
# text_splitter = RecursiveCharacterTextSplitter(
#     chunk_size=1000,
#     chunk_overlap=200,
#     length_function=len
# )

# # Initialize embedding function
# embedding_function = OpenAIEmbeddings(
#     model="text-embedding-3-small"
# )

# # Initialize Pinecone
# pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))

# index_name = os.getenv("PINECONE_INDEX_NAME")

# index = pc.Index(index_name)

# namespace = "documents"

# # Initialize Pinecone vector store
# vectorstore = PineconeVectorStore(
#     index=index,
#     embedding=embedding_function,
#     namespace=namespace
# )


# # Load and split documents
# def load_and_split_document(file_path: str) -> List[Document]:

#     if file_path.endswith('.pdf'):
#         loader = PyPDFLoader(file_path)

#     elif file_path.endswith('.docx'):
#         loader = Docx2txtLoader(file_path)

#     elif file_path.endswith('.html'):
#         loader = UnstructuredHTMLLoader(file_path)

#     else:
#         raise ValueError(f"Unsupported file type: {file_path}")

#     documents = loader.load()

#     return text_splitter.split_documents(documents)


# # Index documents to Pinecone
# def index_document_to_pinecone(file_path: str, file_id: int) -> bool:

#     try:
#         splits = load_and_split_document(file_path)

#         # Add metadata to each split
#         for split in splits:
#             split.metadata['file_id'] = file_id

#         # Store document chunks in Pinecone
#         vectorstore.add_documents(splits)

#         print(f"Indexed {len(splits)} chunks for file_id {file_id}")

#         return True

#     except Exception as e:
#         print(f"Error indexing document: {e}")
#         return False


# # Delete documents from Pinecone
# def delete_doc_from_pinecone(file_id: int) -> bool:

#     try:
#         index.delete(
#             filter={"file_id": {"$eq": file_id}},
#             namespace=namespace
#         )

#         print(f"Deletion requested for file_id {file_id}")

#         return True

#     except Exception as e:
#         print(f"Error deleting document from Pinecone: {e}")
#         return False


# # Initialize retriever
# retriever = vectorstore.as_retriever(
#     search_kwargs={"k": 5}
# )