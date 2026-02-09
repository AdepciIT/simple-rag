from config import RAGConfig, KNOWLEDGE_BASE
from engine import Embedder, VectorStore, Generator

def run_rag_pipeline(query: str):
    """
    Główna funkcja uruchamiająca cały proces RAG.
    1. Inicjalizacja komponentów.
    2. Indeksowanie bazy wiedzy (Embedding).
    3. Wyszukiwanie (Retrieval).
    4. Generowanie odpowiedzi (Generation).
    """
    print(f"\n--- URUCHAMIANIE PIPELINE RAG ---")
    print(f"Pytanie użytkownika: '{query}'")
    
    # Wczytujemy ustawienia
    config = RAGConfig()
    
    # Sprawdzamy czy klucz API został ustawiony
    if config.api_key == "YOUR_API_KEY_HERE" or not config.api_key:
        print("BŁĄD: Proszę ustawić klucz GEMINI_API_KEY w pliku config.py lub w zmiennych środowiskowych.")
        return

    # --- KROK 1: Inicjalizacja Komponentów ---
    # Tworzymy obiekty odpowiedzialne za model embeddingów, bazę wektorową i generator Gemini.
    embedder = Embedder(config.embedding_model_name)
    vector_store = VectorStore()
    generator = Generator(config.api_key, config.llm_model_name)

    # --- KROK 2: Indeksowanie ---
    print("\n[1] Przetwarzanie bazy wiedzy (tworzenie wektorów)...")
    # Zamieniamy wszystkie teksty z bazy wiedzy na wektory liczb
    embeddings = embedder.embed_batch(KNOWLEDGE_BASE)
    # Zapisujemy je w naszym magazynie wektorowym
    vector_store.add_documents(KNOWLEDGE_BASE, embeddings)
    print(f"    --> Zaindeksowano {len(KNOWLEDGE_BASE)} dokumentów.")

    # --- KROK 3: Wyszukiwanie (Retrieval) ---
    print("\n[2] Szukanie najbardziej pasujących fragmentów...")
    # Zamieniamy pytanie użytkownika na wektor (ten sam model co dla bazy wiedzy)
    query_vector = embedder.embed(query)
    # Szukamy top-K (domyślnie 3) dokumentów, które mają najbardziej zbliżony wektor
    retrieved_docs = vector_store.search(query_vector, top_k=config.top_k)
    
    print(f"    --> Znaleziono {len(retrieved_docs)} pasujące dokumenty:")
    for i, doc in enumerate(retrieved_docs):
        # Wynik podobieństwa (score) pokazuje jak bardzo model jest pewny dopasowania
        print(f"        {i+1}. [Wynik: {doc['score']:.4f}] \"{doc['text'][:60]}...\"")

    # --- KROK 4: Generowanie (Generation) ---
    print("\n[3] Generowanie odpowiedzi przez model Gemini...")
    # Przesyłamy pytanie i znalezione fragmenty wiedzy do LLM
    final_answer = generator.generate_answer(query, retrieved_docs)
    
    print("\n=== FINALNA ODPOWIEDŹ ===")
    print(final_answer)
    print("=========================")


if __name__ == "__main__":
    # Przykładowe pytania do przetestowania:
    # "Czy wstęp jest płatny?"
    # "O czym będą prelekcje?"
    # "Jak mogę zdobyć indeks na studia?"
    
    user_query = "Kto jest organizatorem konferencji Adepci IT?"
    run_rag_pipeline(user_query)
