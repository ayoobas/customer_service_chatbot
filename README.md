# 🤖 AI-Powered Customer Service Chatbot

An intelligent Customer Service Chatbot developed using LangChain, Retrieval-Augmented Generation (RAG), ChromaDB, and OpenAI to provide context-aware responses to customer inquiries.

The application enables companies to upload internal documents in PDF and Microsoft Word formats. These documents are processed, converted into vector embeddings, and stored in ChromaDB.

When a customer submits a question, the system retrieves relevant company information from ChromaDB and supplies it to the Large Language Model (LLM) to generate context-aware responses. LangChain's `StructuredOutputParser` organizes the generated responses into structured data for human-readable presentation.

## 🚀 Features

- AI-powered customer service chatbot
- Retrieval-Augmented Generation (RAG)
- PDF and Microsoft Word document upload
- Automated document processing and chunking
- OpenAI vector embedding generation
- ChromaDB vector storage
- Semantic similarity search
- Context-aware response generation
- Prompt engineering
- StructuredOutputParser integration
- Human-readable customer responses
- Company-specific information retrieval

## 🏗️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| LangChain | RAG pipeline and LLM orchestration |
| OpenAI | Embedding and response generation |
| ChromaDB | Vector storage and semantic search |
| RAG | Context-aware information retrieval |
| PyPDFLoader | PDF document processing |
| Docx2txtLoader | Microsoft Word document processing |
| RecursiveCharacterTextSplitter | Document chunking |
| StructuredOutputParser | Structured response parsing |
| Prompt Engineering | Response optimization |

## 🧠 Retrieval-Augmented Generation (RAG)

The chatbot utilizes RAG to retrieve relevant information from company documents before generating responses to customer inquiries.

This approach improves response relevance and grounding while reducing dependence on the pretrained knowledge of the LLM.

### Document Processing

- Upload PDF and Microsoft Word documents.
- Extract textual information.
- Split documents into smaller chunks.
- Generate vector embeddings using OpenAI.
- Store embeddings and document metadata in ChromaDB.

### Information Retrieval

- Receive customer inquiries.
- Perform semantic similarity searches in ChromaDB.
- Retrieve relevant company information.
- Supply retrieved information to the OpenAI LLM.
- Generate context-aware customer responses.

## 🗄️ ChromaDB Integration

ChromaDB serves as the vector database for storing and retrieving company information.

```python
from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings

embeddings = OpenAIEmbeddings()

vector_store = Chroma(
    collection_name="company_documents",
    embedding_function=embeddings,
    persist_directory="./chroma_db"
)

vector_store.add_documents(chunks)

retriever = vector_store.as_retriever(
    search_kwargs={"k": 4}
)
```

## 📝 Prompt Engineering

Structured prompts guide the LLM in providing professional and relevant customer service responses.

```python
SYSTEM_PROMPT = """
You are a professional customer service assistant.

Answer customer inquiries using the retrieved
company information.

Provide clear, accurate and professional responses.

Do not invent company policies, products or services.

If sufficient information is unavailable,
inform the customer politely.

Context:
{context}

Customer Question:
{question}

{format_instructions}
"""
```

## 📋 StructuredOutputParser

LangChain's `StructuredOutputParser` is implemented to organize LLM-generated responses into a consistent structure.

```python
from langchain_classic.output_parsers import (
    ResponseSchema,
    StructuredOutputParser
)

response_schemas = [
    ResponseSchema(
        name="answer",
        description="Response to the customer inquiry"
    ),
    ResponseSchema(
        name="key_points",
        description="Important information",
        type="List[string]"
    ),
    ResponseSchema(
        name="sources",
        description="Relevant company documents",
        type="List[string]"
    )
]

output_parser = StructuredOutputParser.from_response_schemas(
    response_schemas
)

format_instructions = output_parser.get_format_instructions()
```

The parsed information can then be displayed in a clear, professional, human-readable format.

## 🔗 RAG Chain

```python
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate

llm = ChatOpenAI(
    model="gpt-4.1-mini",
    temperature=0
)

prompt = PromptTemplate.from_template(
    SYSTEM_PROMPT
).partial(
    format_instructions=format_instructions
)

rag_chain = prompt | llm | output_parser
```

## 🏛️ System Architecture

### Document Ingestion

```text
Company Documents (PDF / Word)
              │
              ▼
      Document Loading
              │
              ▼
       Document Chunking
              │
              ▼
       OpenAI Embeddings
              │
              ▼
           ChromaDB
```

### Customer Inquiry Processing

```text
       Customer Question
              │
              ▼
      Semantic Search
              │
              ▼
           ChromaDB
              │
              ▼
    Relevant Company Information
              │
              ▼
       Prompt Augmentation
              │
              ▼
          OpenAI LLM
              │
              ▼
     StructuredOutputParser
              │
              ▼
     Human-Readable Response
              │
              ▼
           Customer
```

## 🔄 Application Workflow

1. Company documents are uploaded into the system.
2. Documents are processed and divided into smaller chunks.
3. OpenAI generates vector embeddings.
4. Embeddings and document content are stored in ChromaDB.
5. A customer submits an inquiry.
6. Relevant company information is retrieved from ChromaDB.
7. Retrieved information is supplied to the LLM.
8. The LLM generates a context-aware response.
9. StructuredOutputParser organizes the generated response.
10. The customer receives a human-readable answer.

## 📁 Project Structure

```text
customer_service_chatbot/
│
├── main.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
│
├── documents/
├── chroma_db/
├── prompts/
├── services/
├── parsers/
└── utils/
```

## ⚙️ Installation and Configuration

Clone the repository:

```bash
git clone https://github.com/yourusername/customer_service_chatbot.git

cd customer_service_chatbot
```

Create a virtual environment:

```bash
python -m venv env
```

Activate the environment on Windows:

```bash
env\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### Environment Variables

Create a `.env` file:

```env
OPENAI_API_KEY=your_openai_api_key
```

Run the application:

```bash
python main.py
```

## 💬 Example Customer Inquiries

- What products and services does the company offer?
- What is your refund policy?
- How can I contact customer support?
- What payment methods do you accept?
- What are your business operating hours?
- How can I register for your services?
- What is your delivery policy?

## 🛡️ Security Considerations

- Secure OpenAI API key management.
- Document upload validation.
- Confidential company information protection.
- Protection against prompt injection.
- Authorized document access.
- Prevention of unsupported company information.
- Validation of structured AI responses.

## 📈 Business Benefits

- Automates repetitive customer service inquiries.
- Reduces customer support workload.
- Improves customer response time.
- Provides context-aware customer assistance.
- Reduces conventional document search time.
- Improves accessibility to company information.
- Supports consistent customer communication.
- Enhances operational efficiency and customer experience.

## 🏆 Project Achievements

- Developed an intelligent RAG-based customer service chatbot.
- Implemented PDF and Microsoft Word document ingestion.
- Integrated OpenAI embeddings with ChromaDB.
- Implemented semantic search and contextual information retrieval.
- Integrated OpenAI for company-specific response generation.
- Implemented StructuredOutputParser for consistent response formatting.
- Demonstrated practical expertise in Generative AI, RAG, vector databases, prompt engineering, and customer service automation.

## 👨‍💻 Author

**AI/ML Engineer & Django Developer**

Specializing in Generative AI, Agentic AI, LangChain, LangGraph, RAG, Machine Learning, Django, FastAPI, Docker, AWS, and intelligent business process automation.

**GitHub:** [https://github.com/ayoobas](https://github.com/ayoobas)

## 📌 Conclusion

The AI-Powered Customer Service Chatbot demonstrates the practical application of Retrieval-Augmented Generation, ChromaDB, OpenAI, and structured response parsing to automate customer support, improve information accessibility, and deliver context-aware customer service responses.