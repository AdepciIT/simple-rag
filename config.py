import os
from dataclasses import dataclass

@dataclass
class RAGConfig:
    """
    Konfiguracja naszego systemu RAG.
    """
    # Klucz API do usług Google Gemini
    api_key: str = os.getenv("GEMINI_API_KEY", "YOUR_API_KEY_HERE`")
    
    # Model do tworzenia embeddingów (zamiany tekstu na liczby)
    # sdadas/mmlw-roberta-base to świetny model dla języka polskiego
    embedding_model_name: str = "sdadas/mmlw-roberta-base"
    
    # Model językowy do generowania odpowiedzi
    llm_model_name: str = "gemini-2.5-flash"
    
    # Liczba dokumentów, które system ma pobrać jako kontekst
    top_k: int = 3

# Nasza baza wiedzy w języku polskim. 
# W prawdziwym systemie te dane pochodziłyby z plików PDF, baz danych lub stron WWW.
# Każdy wiersz traktowany jest jako osobny dokument.
KNOWLEDGE_BASE = [
    "Konferencja Adepci IT to wydarzenie skierowane do młodzieży i studentów, skupiające się na kompetencjach przyszłości.",
    "Trzecia edycja konferencji Adepci IT organizowana jest przez Wyższą Szkołę Biznesu - National Louis University (WSB-NLU) oraz Tukano Software House.",
    "Głównym tematem edycji z 2026 roku jest wpływ sztucznej inteligencji na codzienność, bezpieczeństwo i pracę.",
    "Udział w konferencji jest całkowicie bezpłatny, jednak wymagana jest wcześniejsza rejestracja przez stronę internetową.",
    "Podczas wydarzenia odbędą się prelekcje na temat cyberbezpieczeństwa w dobie AI, w tym o zagrożeniach typu deepfake i phishing.",
    "Uczestnicy mogą dowiedzieć się, jak stworzyć własnego Asystenta AI – od modelu językowego do inteligentnego agenta.",
    "W programie przewidziano panele dyskusyjne, m.in.: 'Czy sztuczna inteligencja zabierze nam pracę?' oraz 'Dlaczego warto uczyć się programowania?'.",
    "Jednym z punktów programu jest wystąpienie o zarządzaniu zespołem w obliczu digitalizacji, automatyzacji i AI.",
    "Uczestnicy mają szansę zdobyć indeks WSB-NLU poprzez udział w konkursie Game Builders 2026 (zaprojektowanie edukacyjnej gry przyszłości).",
]
