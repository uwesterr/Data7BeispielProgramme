import os
from dataclasses import dataclass
from typing import List
from zlib import adler32

import bs4
import numpy as np
import streamlit as st
import tiktoken
from langchain_community.document_loaders import WebBaseLoader
from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter


DEFAULT_URL = "https://lilianweng.github.io/posts/2023-06-23-agent/"
DEFAULT_QUESTION = "What is Task Decomposition?"
DEFAULT_SAMPLE_TEXT = """Task decomposition is a strategy for solving complex problems by breaking them into smaller sub-problems.
In retrieval-augmented generation (RAG), documents are first split into chunks.
Each chunk is converted into an embedding, which is a numeric vector representation of meaning.
Those vectors are stored in a vector database so that similar chunks can be found later.
When a user asks a question, the question is embedded too.
The system retrieves the most relevant chunks and sends them as context to a language model.
LangSmith can trace each step of the chain so developers can debug prompts, retrieval quality, latency, and outputs.
"""
PROMPT_TEMPLATE = """Answer the question based only on the following context:
{context}

Question: {question}
"""


@dataclass
class RetrievalResult:
    chunk_id: int
    score: float
    text: str
    source: str


def configure_environment(openai_api_key: str, langsmith_api_key: str, langsmith_project: str) -> None:
    if openai_api_key:
        os.environ["OPENAI_API_KEY"] = openai_api_key
    if langsmith_api_key:
        os.environ["LANGSMITH_API_KEY"] = langsmith_api_key
        os.environ["LANGCHAIN_API_KEY"] = langsmith_api_key
        os.environ["LANGSMITH_TRACING"] = "true"
        os.environ["LANGSMITH_PROJECT"] = langsmith_project
    else:
        os.environ.pop("LANGSMITH_API_KEY", None)
        os.environ.pop("LANGCHAIN_API_KEY", None)
        os.environ["LANGSMITH_TRACING"] = "false"
        os.environ["LANGSMITH_PROJECT"] = langsmith_project


def get_encoding(encoding_name: str):
    return tiktoken.get_encoding(encoding_name)


def token_rows(text: str, encoding_name: str, limit: int = 80) -> List[dict]:
    encoding = get_encoding(encoding_name)
    token_ids = encoding.encode(text)
    rows = []
    for idx, token_id in enumerate(token_ids[:limit]):
        rows.append(
            {
                "token_index": idx,
                "token_id": token_id,
                "decoded": encoding.decode([token_id]),
            }
        )
    return rows


def count_tokens(text: str, encoding_name: str) -> int:
    return len(get_encoding(encoding_name).encode(text))


def cosine_similarity(vec1: List[float], vec2: List[float]) -> float:
    a = np.array(vec1)
    b = np.array(vec2)
    denom = np.linalg.norm(a) * np.linalg.norm(b)
    if denom == 0:
        return 0.0
    return float(np.dot(a, b) / denom)


def load_documents(source_mode: str, url: str, pasted_text: str) -> List[Document]:
    if source_mode == "Paste text":
        return [Document(page_content=pasted_text.strip(), metadata={"source": "pasted-text"})]

    targeted_loader = WebBaseLoader(
        web_paths=(url,),
        bs_kwargs=dict(
            parse_only=bs4.SoupStrainer(
                class_=("post-content", "post-title", "post-header")
            )
        ),
    )
    docs = targeted_loader.load()

    if docs and any(doc.page_content.strip() for doc in docs):
        return docs

    generic_loader = WebBaseLoader(web_paths=(url,))
    generic_docs = generic_loader.load()
    if generic_docs and any(doc.page_content.strip() for doc in generic_docs):
        return generic_docs

    raise ValueError("The URL was fetched, but no readable text content could be extracted.")


def build_chunks(docs: List[Document], chunk_size: int, chunk_overlap: int) -> List[Document]:
    splitter = RecursiveCharacterTextSplitter.from_tiktoken_encoder(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
    )
    return splitter.split_documents(docs)


def build_embeddings_for_chunks(chunks: List[Document], embeddings_model: OpenAIEmbeddings) -> List[List[float]]:
    texts = [doc.page_content for doc in chunks]
    return embeddings_model.embed_documents(texts)


def build_vectorstore(chunks: List[Document], embeddings_model: OpenAIEmbeddings) -> Chroma:
    return Chroma.from_documents(documents=chunks, embedding=embeddings_model)


def format_docs(docs: List[Document]) -> str:
    return "\n\n".join(doc.page_content for doc in docs)


def build_chain(llm_model: str, retriever):
    prompt = ChatPromptTemplate.from_template(PROMPT_TEMPLATE)
    llm = ChatOpenAI(model=llm_model, temperature=0)
    chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )
    return prompt, chain


def rank_chunks(question_embedding: List[float], chunk_embeddings: List[List[float]], chunks: List[Document], top_k: int) -> List[RetrievalResult]:
    scored = []
    for idx, (embedding, chunk) in enumerate(zip(chunk_embeddings, chunks)):
        scored.append(
            RetrievalResult(
                chunk_id=idx,
                score=cosine_similarity(question_embedding, embedding),
                text=chunk.page_content,
                source=chunk.metadata.get("source", "unknown"),
            )
        )
    return sorted(scored, key=lambda item: item.score, reverse=True)[:top_k]


def init_state() -> None:
    defaults = {
        "docs": None,
        "chunks": None,
        "chunk_embeddings": None,
        "vectorstore": None,
        "retriever": None,
        "prompt": None,
        "chain": None,
        "question_embedding": None,
        "retrieval_results": None,
        "retrieved_docs": None,
        "answer": None,
        "prompt_preview": None,
        "load_error": None,
    }
    for key, value in defaults.items():
        st.session_state.setdefault(key, value)


def reset_pipeline_outputs() -> None:
    for key in [
        "chunks",
        "chunk_embeddings",
        "vectorstore",
        "retriever",
        "prompt",
        "chain",
        "question_embedding",
        "retrieval_results",
        "retrieved_docs",
        "answer",
        "prompt_preview",
    ]:
        st.session_state[key] = None


def content_key(prefix: str, content: str) -> str:
    return f"{prefix}_{adler32(content.encode('utf-8'))}"


st.set_page_config(page_title="RAG Step-by-Step Teacher", layout="wide")
init_state()

st.title("RAG Step-by-Step Teaching App")
st.caption("A classroom-friendly Streamlit GUI that mirrors the notebook pipeline: tokenize, chunk, embed, store, retrieve, generate, and trace in LangSmith.")

with st.sidebar:
    st.header("Configuration")
    openai_api_key = st.text_input("OpenAI API key", value=os.getenv("OPENAI_API_KEY", ""), type="password")
    langsmith_api_key = st.text_input("LangSmith API key", value=os.getenv("LANGSMITH_API_KEY", ""), type="password")
    langsmith_project = st.text_input("LangSmith project", value=os.getenv("LANGSMITH_PROJECT", "rag-from-scratch-streamlit"))
    llm_model = st.text_input("Chat model", value="gpt-4o-mini")
    embedding_model_name = st.text_input("Embedding model", value="text-embedding-3-small")
    encoding_name = st.text_input("Tokenizer encoding", value="cl100k_base")
    top_k = st.slider("Top-k chunks to retrieve", min_value=1, max_value=5, value=3)
    chunk_size = st.slider("Chunk size (tokens)", min_value=100, max_value=1200, value=300, step=50)
    chunk_overlap = st.slider("Chunk overlap (tokens)", min_value=0, max_value=300, value=50, step=10)
    question = st.text_input("Question for retrieval and generation", value=DEFAULT_QUESTION)
    configure_environment(openai_api_key, langsmith_api_key, langsmith_project)

source_col, status_col = st.columns([2, 1])
with source_col:
    source_mode = st.radio("Source type", ["Notebook URL", "Paste text"], horizontal=True)
    source_url = st.text_input("Source URL", value=DEFAULT_URL, disabled=source_mode != "Notebook URL")
    pasted_text = st.text_area(
        "Source text",
        value=DEFAULT_SAMPLE_TEXT,
        height=220,
        disabled=source_mode != "Paste text",
    )
with status_col:
    st.subheader("Runtime status")
    st.metric("OpenAI key present", "Yes" if bool(openai_api_key or os.getenv("OPENAI_API_KEY")) else "No")
    st.metric("LangSmith tracing", "Enabled" if bool(langsmith_api_key or os.getenv("LANGSMITH_API_KEY")) else "Disabled")
    st.metric("LangSmith project", langsmith_project)

action_col1, action_col2, action_col3 = st.columns(3)
with action_col1:
    if st.button("1. Load source", use_container_width=True):
        reset_pipeline_outputs()
        st.session_state["load_error"] = None
        try:
            docs = load_documents(source_mode, source_url, pasted_text)
            st.session_state["docs"] = docs
        except Exception as exc:
            st.session_state["load_error"] = str(exc)
            if source_mode == "Notebook URL":
                st.session_state["docs"] = [Document(page_content=DEFAULT_SAMPLE_TEXT, metadata={"source": "fallback-sample"})]
with action_col2:
    if st.button("2. Build index", use_container_width=True):
        if not st.session_state["docs"]:
            st.warning("Load the source first.")
        elif not openai_api_key and not os.getenv("OPENAI_API_KEY"):
            st.warning("An OpenAI API key is required for embeddings and generation.")
        else:
            chunks = build_chunks(st.session_state["docs"], chunk_size, chunk_overlap)
            embeddings_model = OpenAIEmbeddings(model=embedding_model_name)
            chunk_embeddings = build_embeddings_for_chunks(chunks, embeddings_model)
            vectorstore = build_vectorstore(chunks, embeddings_model)
            retriever = vectorstore.as_retriever(search_kwargs={"k": top_k})
            prompt, chain = build_chain(llm_model, retriever)

            st.session_state["chunks"] = chunks
            st.session_state["chunk_embeddings"] = chunk_embeddings
            st.session_state["vectorstore"] = vectorstore
            st.session_state["retriever"] = retriever
            st.session_state["prompt"] = prompt
            st.session_state["chain"] = chain
with action_col3:
    if st.button("3. Retrieve + answer", use_container_width=True):
        if not st.session_state["chunks"] or not st.session_state["chain"]:
            st.warning("Build the index first.")
        else:
            embeddings_model = OpenAIEmbeddings(model=embedding_model_name)
            question_embedding = embeddings_model.embed_query(question)
            retrieval_results = rank_chunks(
                question_embedding=question_embedding,
                chunk_embeddings=st.session_state["chunk_embeddings"],
                chunks=st.session_state["chunks"],
                top_k=top_k,
            )
            retrieved_docs = st.session_state["retriever"].invoke(
                question,
                config={"run_name": "retrieval_step", "tags": ["streamlit", "rag", "retrieval"]},
            )
            prompt_preview = st.session_state["prompt"].format(
                context=format_docs(retrieved_docs),
                question=question,
            )
            answer = st.session_state["chain"].invoke(
                question,
                config={"run_name": "generation_step", "tags": ["streamlit", "rag", "generation"]},
            )

            st.session_state["question_embedding"] = question_embedding
            st.session_state["retrieval_results"] = retrieval_results
            st.session_state["retrieved_docs"] = retrieved_docs
            st.session_state["prompt_preview"] = prompt_preview
            st.session_state["answer"] = answer

if st.session_state["load_error"]:
    st.warning(f"Source loading issue: {st.session_state['load_error']}")
    st.info("A local fallback text was loaded so you can still demonstrate the pipeline.")

tabs = st.tabs(
    [
        "1 Source",
        "2 Tokenizing",
        "3 Chunking",
        "4 Embeddings",
        "5 Vector DB",
        "6 Retrieval",
        "7 Generation",
        "8 LangSmith",
    ]
)

with tabs[0]:
    st.subheader("Source document")
    docs = st.session_state["docs"]
    if not docs:
        st.info("Load a source to begin.")
    else:
        st.write(f"Loaded {len(docs)} document(s).")
        for idx, doc in enumerate(docs):
            st.markdown(f"**Document {idx + 1}**")
            st.write(
                {
                    "source": doc.metadata.get("source", "unknown"),
                    "title": doc.metadata.get("title", ""),
                    "characters": len(doc.page_content),
                }
            )
            st.text_area(
                f"Document preview {idx + 1}",
                value=doc.page_content[:3000],
                height=220,
                key=content_key(f"doc_preview_{idx}", doc.page_content[:3000]),
            )

with tabs[1]:
    st.subheader("Tokenizing")
    docs = st.session_state["docs"]
    if not docs:
        st.info("Load a source to inspect tokens.")
    else:
        source_text = docs[0].page_content
        st.write(
            {
                "encoding": encoding_name,
                "source_token_count": count_tokens(source_text, encoding_name),
                "question_token_count": count_tokens(question, encoding_name),
            }
        )
        token_preview_text = st.text_area(
            "Text to tokenize",
            value=source_text[:800],
            height=180,
            key=content_key("tokenize_text", source_text[:800]),
        )
        st.dataframe(token_rows(token_preview_text, encoding_name), use_container_width=True, hide_index=True)

with tabs[2]:
    st.subheader("Chunking")
    chunks = st.session_state["chunks"]
    if not chunks:
        st.info("Build the index to create chunks.")
    else:
        st.write({"number_of_chunks": len(chunks), "chunk_size": chunk_size, "chunk_overlap": chunk_overlap})
        chunk_table = []
        for idx, chunk in enumerate(chunks):
            chunk_table.append(
                {
                    "chunk_id": idx,
                    "source": chunk.metadata.get("source", "unknown"),
                    "chars": len(chunk.page_content),
                    "tokens": count_tokens(chunk.page_content, encoding_name),
                    "preview": chunk.page_content[:140].replace("\n", " "),
                }
            )
        st.dataframe(chunk_table, use_container_width=True, hide_index=True)
        if len(chunks) == 1:
            selected_chunk_id = 0
            st.caption("This source currently produces exactly one chunk.")
        else:
            selected_chunk_id = st.slider("Chunk preview", 0, len(chunks) - 1, 0)
        st.text_area(
            "Selected chunk content",
            value=chunks[selected_chunk_id].page_content,
            height=220,
            key=content_key("selected_chunk_content", chunks[selected_chunk_id].page_content),
        )

with tabs[3]:
    st.subheader("Embeddings")
    chunk_embeddings = st.session_state["chunk_embeddings"]
    chunks = st.session_state["chunks"]
    if not chunk_embeddings:
        st.info("Build the index to compute embeddings.")
    else:
        st.write(
            {
                "embedding_model": embedding_model_name,
                "embedding_dimensions": len(chunk_embeddings[0]),
                "embedded_chunks": len(chunk_embeddings),
            }
        )
        if len(chunks) == 1:
            selected_embedding_id = 0
            st.caption("Only one chunk embedding is available for this source.")
        else:
            selected_embedding_id = st.slider("Chunk embedding to inspect", 0, len(chunks) - 1, 0)
        vector_slice = chunk_embeddings[selected_embedding_id][:12]
        st.write(
            {
                "chunk_id": selected_embedding_id,
                "chunk_preview": chunks[selected_embedding_id].page_content[:180],
                "first_12_dimensions": [round(value, 4) for value in vector_slice],
                "vector_norm": round(float(np.linalg.norm(np.array(chunk_embeddings[selected_embedding_id]))), 4),
            }
        )
        if st.session_state["question_embedding"]:
            st.write(
                {
                    "question_preview": question,
                    "question_first_12_dimensions": [round(value, 4) for value in st.session_state["question_embedding"][:12]],
                }
            )

with tabs[4]:
    st.subheader("Vector database")
    vectorstore = st.session_state["vectorstore"]
    chunks = st.session_state["chunks"]
    if not vectorstore:
        st.info("Build the index to create the vector database.")
    else:
        st.write(
            "The app uses Chroma as the vector store. Each row below represents one chunk plus the metadata that is stored next to its embedding."
        )
        db_rows = []
        for idx, chunk in enumerate(chunks):
            db_rows.append(
                {
                    "id": idx,
                    "source": chunk.metadata.get("source", "unknown"),
                    "stored_text_preview": chunk.page_content[:120].replace("\n", " "),
                }
            )
        st.dataframe(db_rows, use_container_width=True, hide_index=True)
        st.code(
            "vectorstore = Chroma.from_documents(documents=chunks, embedding=OpenAIEmbeddings(...))",
            language="python",
        )

with tabs[5]:
    st.subheader("Retrieval")
    retrieval_results = st.session_state["retrieval_results"]
    retrieved_docs = st.session_state["retrieved_docs"]
    if not retrieval_results:
        st.info("Run retrieval to inspect similarity ranking.")
    else:
        st.write({"question": question, "top_k": top_k})
        st.dataframe(
            [
                {
                    "rank": rank + 1,
                    "chunk_id": item.chunk_id,
                    "cosine_similarity": round(item.score, 4),
                    "source": item.source,
                    "preview": item.text[:180].replace("\n", " "),
                }
                for rank, item in enumerate(retrieval_results)
            ],
            use_container_width=True,
            hide_index=True,
        )
        for idx, doc in enumerate(retrieved_docs):
            st.markdown(f"**Retrieved chunk {idx + 1}**")
            st.text_area(
                f"retrieved_chunk_{idx}",
                value=doc.page_content,
                height=180,
                key=content_key(f"retrieved_doc_{idx}", doc.page_content),
            )

with tabs[6]:
    st.subheader("Generation")
    if not st.session_state["answer"]:
        st.info("Run retrieval and generation to inspect the prompt and answer.")
    else:
        st.markdown("**Prompt sent to the model**")
        st.text_area(
            "Prompt preview",
            value=st.session_state["prompt_preview"],
            height=260,
            key=content_key("prompt_preview", st.session_state["prompt_preview"]),
        )
        st.markdown("**Model answer**")
        st.write(st.session_state["answer"])
        st.code(
            """rag_chain = (
    {"context": retriever | format_docs, "question": RunnablePassthrough()}
    | prompt
    | llm
    | StrOutputParser()
)""",
            language="python",
        )

with tabs[7]:
    st.subheader("LangSmith monitoring and debugging")
    tracing_enabled = bool(langsmith_api_key or os.getenv("LANGSMITH_API_KEY"))
    st.write(
        {
            "LANGSMITH_TRACING": os.getenv("LANGSMITH_TRACING", "false"),
            "LANGSMITH_PROJECT": os.getenv("LANGSMITH_PROJECT", ""),
            "tracing_enabled": tracing_enabled,
        }
    )
    st.markdown(
        """
Use this tab while teaching to explain what LangSmith adds on top of the RAG chain:

- It records each run of retrieval and generation.
- It lets students inspect inputs, outputs, prompt contents, tags, latency, and failures.
- This app sends tagged runs like `retrieval_step` and `generation_step` so they are easy to find.

What to do:

1. Enter a LangSmith API key in the sidebar.
2. Optionally change the project name.
3. Click `Retrieve + answer`.
4. Open your LangSmith project and inspect the trace for the current run.
"""
    )
    st.code(
        """config={"run_name": "generation_step", "tags": ["streamlit", "rag", "generation"]}""",
        language="python",
    )
    if tracing_enabled:
        st.success("Tracing is enabled. New chain invocations should appear in LangSmith.")
        st.markdown("[Open LangSmith](https://smith.langchain.com/)")
    else:
        st.info("Tracing is currently disabled. Add a LangSmith API key in the sidebar to turn it on.")
