# GoggleSearch
This project demonstrates a **semantic search engine** built with [SpaCy](https://spacy.io/) and [Streamlit](https://streamlit.io/).  
Unlike traditional keyword search, this engine retrieves documents based on **semantic similarity** — i.e., **meaning**, not just matching words.


## Features

-  **Meaning-based search:** Uses vector embeddings from `en_core_web_lg` (SpaCy’s large English model).  
-  **Fast performance:** Precomputes document embeddings and caches the NLP model for quick querying.  
-  **Transformer-based similarity:** Computes cosine similarity between the query and corpus embeddings.  
-  **Interactive Streamlit UI:** Simple web interface for entering queries and viewing ranked results.


## How It Works

1. The app loads a small predefined **corpus** of text documents.  
2. Each document is converted into a SpaCy **Doc** object (vectorized).  
3. When you enter a query, SpaCy encodes it as well.  
4. The app calculates **semantic similarity scores** between the query and all corpus documents.  
5. The top 3 most semantically similar documents are displayed with their similarity scores.


##  Installation

### 1. Clone the repository
```bash
git clone https://github.com/ekmuji/GoggleSearch.git
cd GoggleSearch
```
### 2. Install dependencies
 - Spacy
 - Streamlit

### 3. Run using Streamlit
```bash
  python -m streamlit run app.py
```
 
