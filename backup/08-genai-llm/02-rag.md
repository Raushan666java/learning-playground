# RAG Pipeline

---

## Learning Objectives
- Understand what RAG is
- Master document processing and embeddings
- Learn vector databases
- Practice with real examples

---

## 1. What is RAG?

Retrieval-Augmented Generation (RAG) combines retrieval with generation.

```
User Query → Retrieve Relevant Documents → Generate Answer
```

---

## 2. Complete RAG Pipeline

```python
from langchain.document_loaders import PyPDFLoader, DirectoryLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import Chroma
from langchain.chat_models import ChatOpenAI
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate

# 1. Load documents
loader = DirectoryLoader("./docs", glob="**/*.pdf", loader_cls=PyPDFLoader)
documents = loader.load()

# 2. Split into chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200,
    length_function=len,
    separators=["\n\n", "\n", " ", ""]
)
chunks = text_splitter.split_documents(documents)
print(f"Created {len(chunks)} chunks")

# 3. Create embeddings
embeddings = OpenAIEmbeddings()

# 4. Store in vector database
vectorstore = Chroma.from_documents(
    chunks,
    embeddings,
    persist_directory="./chroma_db"
)

# 5. Create retriever
retriever = vectorstore.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 3}
)

# 6. Create prompt template
prompt_template = """Use the following context to answer the question.
If you don't know the answer, say "I don't know."

Context: {context}
Question: {question}
Answer:"""

prompt = PromptTemplate(
    template=prompt_template,
    input_variables=["context", "question"]
)

# 7. Create QA chain
llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)
qa_chain = RetrievalQA.from_chain_type(
    llm=llm,
    chain_type="stuff",
    retriever=retriever,
    chain_type_kwargs={"prompt": prompt},
    return_source_documents=True
)

# 8. Query
result = qa_chain({"query": "What is this document about?"})
print("Answer:", result["result"])
print("Sources:", [doc.metadata for doc in result["source_documents"]])
```

---

## 3. Chunking Strategies

### Fixed Size
```python
from langchain.text_splitter import CharacterTextSplitter

splitter = CharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=0
)
```

### Recursive
```python
from langchain.text_splitter import RecursiveCharacterTextSplitter

splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)
```

### Semantic
```python
from langchain.text_splitter import SemanticChunker
from langchain.embeddings import OpenAIEmbeddings

splitter = SemanticChunker(OpenAIEmbeddings())
```

---

## 4. Vector Databases

### Chroma
```python
from langchain.vectorstores import Chroma

vectorstore = Chroma.from_documents(
    chunks,
    embeddings,
    persist_directory="./chroma_db"
)
```

### FAISS
```python
from langchain.vectorstores import FAISS

vectorstore = FAISS.from_documents(chunks, embeddings)
```

### Pinecone
```python
from langchain.vectorstores import Pinecone

vectorstore = Pinecone.from_documents(
    chunks,
    embeddings,
    index_name="my-index"
)
```

---

## 5. Similarity Search

```python
# Basic search
results = vectorstore.similarity_search("query", k=3)

# With scores
results = vectorstore.similarity_search_with_score("query", k=3)

# Hybrid search
from langchain.retrievers import EnsembleRetriever

keyword_retriever = BM25Retriever.from_documents(chunks)
semantic_retriever = vectorstore.as_retriever()
ensemble = EnsembleRetriever(
    retrievers=[keyword_retriever, semantic_retriever],
    weights=[0.3, 0.7]
)
```

---

## 6. Real-World Example

```python
from langchain.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import Chroma
from langchain.chat_models import ChatOpenAI
from langchain.chains import RetrievalQA

class RAGSystem:
    def __init__(self, api_key: str):
        self.embeddings = OpenAIEmbeddings(api_key=api_key)
        self.llm = ChatOpenAI(api_key=api_key, model="gpt-3.5-turbo")
        self.vectorstore = None
    
    def load_document(self, file_path: str):
        loader = PyPDFLoader(file_path)
        documents = loader.load()
        
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )
        chunks = text_splitter.split_documents(documents)
        
        self.vectorstore = Chroma.from_documents(
            chunks,
            self.embeddings,
            persist_directory="./chroma_db"
        )
        
        return len(chunks)
    
    def query(self, question: str, k: int = 3):
        retriever = self.vectorstore.as_retriever(
            search_kwargs={"k": k}
        )
        
        qa_chain = RetrievalQA.from_chain_type(
            llm=self.llm,
            retriever=retriever,
            return_source_documents=True
        )
        
        result = qa_chain({"query": question})
        return {
            "answer": result["result"],
            "sources": [doc.metadata for doc in result["source_documents"]]
        }

# Usage
rag = RAGSystem("your-api-key")
chunks_count = rag.load_document("document.pdf")
result = rag.query("What is this document about?")
print(result["answer"])
```

---

## 7. Exercises

### Exercise 1: Document Q&A
```python
# Create a document Q&A system
# Load PDF documents
# Answer questions

# Write your code here
```

### Exercise 2: Compare Chunking
```python
# Compare different chunking strategies
# Fixed vs Recursive vs Semantic

# Write your code here
```

### Exercise 3: Hybrid Search
```python
# Implement hybrid search
# Combine keyword and semantic search

# Write your code here
```

---

## 8. Interview Questions

### Q1: What is RAG?
**Answer:**
Retrieval-Augmented Generation combines retrieval with generation.

**Why RAG?**
- LLMs have knowledge cutoff and can hallucinate
- RAG provides up-to-date, factual responses
- Makes LLM usable on private/domain data

### Q2: What are embeddings?
**Answer:**
Vector representations of text that capture semantic meaning.

- Similar texts have similar vectors
- Cosine similarity measures semantic closeness
- Generated by models like OpenAI embeddings, sentence-transformers

### Q3: What is the difference between similarity search and keyword search?
**Answer:**
- Similarity: Semantic meaning (finds "car" for "automobile")
- Keyword: Exact word match (finds only "car")

### Q4: What is chunking and why is it important?
**Answer:**
Splitting documents into smaller pieces for better retrieval.

**Why better than whole documents?**
- LLM context limit
- Relevant information more focused
- Better embedding quality (less noise)

### Q5: What is a vector database?
**Answer:**
Database optimized for storing and querying vector embeddings.

**Examples:** Chroma, FAISS, Pinecone, Weaviate, Milvus, Qdrant

### Q6: What are the components of a RAG pipeline?
**Answer:**
```
1. Document Loading: Read documents from various sources
2. Text Splitting: Chunk into manageable pieces
3. Embedding: Convert chunks to vectors
4. Vector Store: Store embeddings for retrieval
5. Retrieval: Find relevant chunks for query
6. Generation: LLM generates answer from context
```

### Q7: What is chunk_size and chunk_overlap?
**Answer:**
- chunk_size: Max characters per chunk
- chunk_overlap: Characters shared between adjacent chunks (preserves context across boundaries)

### Q8: What is the difference between dense and sparse retrieval?
**Answer:**
- Dense: Semantic embeddings (BERT-based), captures meaning
- Sparse: Keyword/BM25, captures exact terms
- Best: Hybrid (combine both)

### Q9: What is re-ranking and why use it?
**Answer:** Re-ranking a larger candidate set with a more accurate (but slower) model to improve retrieval quality.

### Q10: What are the limitations of basic RAG?
**Answer:**
1. Chunk selection may miss relevant context
2. Semantic similarity not always accurate
3. Lost in the middle problem
4. No multi-hop reasoning
5. Query may be ambiguous

### Q11: What is Graph RAG?
**Answer:** RAG over knowledge graph. Captures relationships between entities for better multi-hop reasoning.

### Q12: What is the difference between RAG and fine-tuning?
**Answer:**
- RAG: Retrieves external knowledge at inference time (dynamic, transparent)
- Fine-tuning: Updates model weights (static, expensive)
- Use both for best results

### Q13: How to evaluate RAG performance?
**Answer:**
- Faithfulness: Is answer grounded in context?
- Relevancy: Is retrieved context relevant?
- Context precision/recall
- Answer correctness vs gold answer

### Q14: What is the "lost in the middle" problem?
**Answer:** LLMs tend to ignore middle context. Solutions: place most important info at start/end, use better chunking.

### Q15: How to handle multi-turn RAG conversations?
**Answer:** Use memory/context to reformulate queries with previous context.

---

## 9. RAG Evaluation

```python
from ragas import evaluate
from ragas.metrics import faithfulness, answer_relevancy, context_precision

# Create evaluation dataset
eval_data = {
    "question": ["What is RAG?"],
    "answer": ["RAG is retrieval-augmented generation"],
    "contexts": [[{"page_content": "RAG combines retrieval with generation"}]],
    "ground_truth": ["RAG is a technique that combines retrieval with generation"]
}

# Evaluate
results = evaluate(
    eval_data,
    metrics=[faithfulness, answer_relevancy, context_precision]
)
print(results)
```

---

## 10. Advanced RAG Techniques

### 1. Parent-Child Chunking
```python
from langchain.text_splitter import RecursiveCharacterTextSplitter

# Store small chunks for accurate retrieval
child_splitter = RecursiveCharacterTextSplitter(
    chunk_size=200, chunk_overlap=50
)

# Retrieve parent for more context
parent_splitter = RecursiveCharacterTextSplitter(
    chunk_size=2000, chunk_overlap=200
)
```

### 2. Query Transformation
```python
# Rewrite/expand query for better retrieval
from langchain.chat_models import ChatOpenAI
from langchain.prompts import PromptTemplate

query_prompt = PromptTemplate(
    template="Rewrite this query to be more specific: {query}",
    input_variables=["query"]
)
```

### 3. Hybrid Search
```python
from langchain.retrievers import BM25Retriever, EnsembleRetriever

keyword_retriever = BM25Retriever.from_documents(chunks)
semantic_retriever = vectorstore.as_retriever(search_kwargs={"k": 5})

ensemble = EnsembleRetriever(
    retrievers=[keyword_retriever, semantic_retriever],
    weights=[0.5, 0.5]
)
```

### 4. Re-ranking
```python
from langchain.retrievers import ContextualCompressionRetriever
from langchain.retrievers.document_compressors import CohereRerank

compressor = CohereRerank(top_n=3)
compression_retriever = ContextualCompressionRetriever(
    base_compressor=compressor,
    base_retriever=retriever
)
```

---

## 11. Summary

| Component | Description |
|-----------|-------------|
| Document Loading | Read documents |
| Text Splitting | Chunk documents |
| Embeddings | Create vector representations |
| Vector Store | Store embeddings |
| Retriever | Find relevant documents |
| QA Chain | Generate answers |
| Re-ranking | Improve retrieval quality |
| Evaluation | Measure RAG performance |

---

## 12. Cheat Sheet

```python
# Complete minimal RAG setup
from langchain.document_loaders import TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import Chroma
from langchain.chat_models import ChatOpenAI
from langchain.chains import RetrievalQA

# 1. Load
documents = TextLoader("file.txt").load()

# 2. Split
chunks = RecursiveCharacterTextSplitter(
    chunk_size=1000, chunk_overlap=200
).split_documents(documents)

# 3. Embed + store
vectorstore = Chroma.from_documents(
    chunks, OpenAIEmbeddings(), persist_directory="./db"
)

# 4. Query
qa = RetrievalQA.from_chain_type(
    llm=ChatOpenAI(),
    retriever=vectorstore.as_retriever(search_kwargs={"k": 3})
)
answer = qa.run("Your question here")
```

---

## Next: AI Agents
We'll cover tool calling, memory, and agent architectures.
