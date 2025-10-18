import spacy
import streamlit as st

@st.cache_resource
def load_model():
    """Load SpaCy's large English model."""
    return spacy.load("en_core_web_lg")

# Defining corpus 
def preprocess_documents(nlp_model):
    """Precompute document embeddings."""
    documents = [
        "The tilt of the Earth's axis by about 23.5 degrees is the primary cause for spring, summer, autumn, and winter.",
        "The 23.5-degree slant of our planet's rotational axis relative to its orbital plane is why we experience distinct weather periods.",
        "During the June solstice, the Northern Hemisphere is angled most directly toward the sun, resulting in summer.",
        "Our planet's orbit around the sun is elliptical, a fact often mistaken as the reason for seasons.",
        "Mars also has seasons, but they last much longer than on Earth.",
        "Seasonal changes in weather are a very noticeable reason for people to change their wardrobe.",
        "For our business, the main reason for a successful Q4 is often the holiday shopping season.",
        "Jupiter's massive gravitational pull protects the inner solar system from asteroids.",
        "Ocean tides are primarily caused by the gravitational pull of the moon.",
        "Learning a new programming language is a good reason to start a personal project."
    ]
    document_docs = list(nlp_model.pipe(documents))
    return documents, document_docs


# Search function
def search(query_text, nlp_model, docs, doc_docs, top_k=3):
    """Perform semantic similarity search."""
    query_doc = nlp_model(query_text)
    scores = [query_doc.similarity(doc) for doc in doc_docs]
    ranked_results = sorted(zip(docs, scores), key=lambda x: x[1], reverse=True)
    return ranked_results[:top_k] 

# Streamlit UI
st.title("Semantic Search Engine")
st.write("This demo uses **SpaCy's Transformer model** to perform semantic search based on meaning rather than keywords.")

# Load model and documents once
nlp = load_model()
docs, doc_docs = preprocess_documents(nlp)

# Query input
query = st.text_input("Enter your search query:")

#  What is the main reason for the changing of the seasons?

# Perform search
if query:
    results = search(query, nlp, docs, doc_docs)
    st.subheader("Results")
    for i, (doc, score) in enumerate(results, start=1):
        st.markdown(f"**{i}. Similarity score:** `{score:.4f}`")
        st.info(doc)
