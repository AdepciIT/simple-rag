import numpy as np
from google import genai
from typing import List, Dict, Any
from sentence_transformers import SentenceTransformer

class Embedder:
    """
    Klasa odpowiedzialna za 'Embeddingi'.
    Embedding to zamiana tekstu na wektor (listę liczb), która reprezentuje sens logiczny tekstu.
    Dzięki temu system może 'rozumieć' treści i znajdować podobieństwa semantyczne.
    """
    def __init__(self, model_name: str):
        # Inicjalizacja modelu sentence-transformers
        print(f"Wczytywanie modelu embeddingów: {model_name}...")
        self.model = SentenceTransformer(model_name)

    def embed(self, text: str) -> np.ndarray:
        """Zamienia pojedynczy tekst na wektor liczb."""
        return self.model.encode(text)

    def embed_batch(self, texts: List[str]) -> np.ndarray:
        """Zamienia listę tekstów na macierz wektorów (wydajniejsze przy wielu dokumentach)."""
        return self.model.encode(texts)

class VectorStore:
    """
    Prosty magazyn wektorowy działający w pamięci RAM.
    W systemach produkcyjnych używa się baz takich jak Qdrant, Pinecone czy FAISS.
    Służy do przechowywania dokumentów i ich wektorowych reprezentacji.
    """
    def __init__(self):
        self.documents = []  # Tutaj trzymamy czysty tekst dokumentów
        self.vectors = []    # Tutaj trzymamy wektory (liczbowa reprezentacja tekstów)

    def add_documents(self, texts: List[str], embeddings: np.ndarray):
        """Dodaje dokumenty wraz z ich embeddingami do bazy."""
        self.documents.extend(texts)
        if len(self.vectors) == 0:
            self.vectors = embeddings
        else:
            # Łączymy nowe wektory z istniejącymi
            self.vectors = np.vstack([self.vectors, embeddings])
    
    def search(self, query_vector: np.ndarray, top_k: int = 3) -> List[Dict[str, Any]]:
        """
        Wyszukiwanie semantyczne przy użyciu podobieństwa cosinusowego.
        Mierzymy 'kąt' między wektorem pytania a wektorami dokumentów.
        Im mniejszy kąt (większy wynik), tym bardziej dokument jest podobny do pytania.
        """
        if len(self.vectors) == 0:
            return []

        # Obliczamy iloczyn skalarny (podstawa podobieństwa cosinusowego)
        dots = np.dot(self.vectors, query_vector)
        
        # Obliczamy normy wektorów, aby znormalizować wyniki
        norm_query = np.linalg.norm(query_vector)
        norm_vectors = np.linalg.norm(self.vectors, axis=1)
        
        # Obliczamy podobieństwo cosinusowe
        cosine_similarities = dots / (norm_vectors * norm_query + 1e-10)
        
        # Pobieramy indeksy dokumentów z najwyższym wynikiem (posortowane malejąco)
        top_indices = np.argsort(cosine_similarities)[::-1][:top_k]

        results = []
        for idx in top_indices:
            results.append({
                "text": self.documents[idx],
                "score": float(cosine_similarities[idx]),
                "id": int(idx)
            })
        
        return results

class Generator:
    """
    Klasa obsługująca kontakt z modelem językowym (LLM) - w tym przypadku Gemini.
    Otrzymuje pytanie oraz znaleziony kontekst i generuje finalną odpowiedź.
    """
    def __init__(self, api_key: str, model_name: str):
        # Inicjalizacja klienta Google GenAI
        self.client = genai.Client(api_key=api_key)
        self.model_name = model_name

    def generate_answer(self, query: str, context_docs: List[Dict[str, Any]]) -> str:
        """Konstruuje prompt (polecenie) i wysyła je do modelu."""
        
        # Łączymy znalezione dokumenty w jeden tekstowy blok (kontekst)
        context_text = "\n\n".join([f"Dokument {i+1}: {doc['text']}" for i, doc in enumerate(context_docs)])
        
        # Tworzymy prompt w formacie: ROLA + KONTEKST + PYTANIE
        # To jest kluczowy moment RAG: nakazujemy modelowi bazować na dostarczonych danych.
        prompt = f"""
Jesteś oficjalnym asystentem konferencji 'Adepci IT'. 
Twoim zadaniem jest odpowiadanie na pytania użytkowników Wyłącznie na podstawie dostarczonego kontekstu.

Zasady:
1. Jeśli odpowiedzi nie ma w kontekście, odpowiedz: "Przepraszam, ale nie mam informacji na ten temat w mojej bazie wiedzy o konferencji."
2. Nie wymyślaj faktów.
3. Bądź uprzejmy i profesjonalny.

Kontekst:
---------------------
{context_text}
---------------------

Pytanie użytkownika: {query}

Odpowiedź:
"""     
        # Wywołanie modelu Gemini przez SDK
        response = self.client.models.generate_content(
            model=self.model_name, contents=prompt
        )
        return response.text.strip()
