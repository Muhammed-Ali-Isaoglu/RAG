import os
import streamlit as st
from dotenv import load_dotenv

from llama_index.llms.openai import OpenAI
from llama_index.embeddings.openai import OpenAIEmbedding
from llama_index.readers.wikipedia import WikipediaReader
from llama_index.core import VectorStoreIndex, StorageContext, load_index_from_storage

load_dotenv()
dir_name="AI"
Pages=[
    "Artificial intelligence",
    "Machine learning",
    "Deep learning",
    "Neural network",
    "Convolutional neural network",
    "Reinforcement learning",
    "Supervised learning",
    "Unsupervised learning",
    "Natural language processing",
    "Transformer (machine learning model)",
    "ChatGPT",
    "OpenAI",
    "Computer vision",
    "Generative adversarial network",
    "Support vector machine",
    "Decision tree learning",
    "Gradient boosting",
    "Bayesian network"
]

def get_index():
    if os.path.isdir(dir_name):
        storage=StorageContext.from_defaults(persist_dir=dir_name)
        return load_index_from_storage(storage)
    
    dosc=WikipediaReader().load_data(pages=Pages,auto_suggest=False)
    embedding=OpenAIEmbedding(model='text-embedding-3-small')
    index=VectorStoreIndex.from_documents(dosc,model=embedding)
    index.storage_context.persist(persist_dir=dir_name)

    return index


def engine():
    index=get_index()

    llm=OpenAI(model="gpt-4o-mini",temperature=0)

    return index.as_query_engine(llm=llm,similarity_top_k=3)


def follow_up(question,answer=None):
    prompt=f"""
    Given the question: "{question}"
    {'And the answer: "' + answer + '"' if answer else ''}
    Suggest 2 follow-up questions that would naturally come next.
    Return them as a list.
    """
    llm=OpenAI(model="gpt-4o-mini",temperature=0.3)
    response = llm.complete(prompt) 

    follow_ups = response.text.strip().split('\n')
    return [q.strip() for q in follow_ups if q.strip()][:2]


def interface():
    st.title("RAG System")

    if 'question' not in st.session_state:
        st.session_state.question = ""

    question=st.text_input("Ask question",value=st.session_state.question)
    st.session_state.question = question

    if question: 
        follow_ups=follow_up(question)
        st.markdown("you might also ask")

        for i, follow_up_q in enumerate(follow_ups):
            if st.button(follow_up_q, key=f"btn_{i}"):  
                st.session_state.question = follow_up_q 
                st.rerun()


    if st.button('Submit') :
        with st.spinner('Thinking...'):
            qa = engine()
            response = qa.query(question)
        
        st.subheader('Answer')
        st.write(response.response)
        s
        st.subheader('Retrieved context')

        for src in response.source_nodes:
            st.markdown(src.node.get_content())


if __name__=="__main__":
    interface()