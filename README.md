# Prosty System RAG (Retrieval-Augmented Generation)

Witaj! To jest minimalistyczna, ale w pełni funkcjonalna implementacja systemu **RAG**, stworzona specjalnie dla osób, które chcą zrozumieć, jak działają nowoczesne aplikacje AI (takie jak asystenci bazujący na własnych dokumentach).

---

## 🚀 Co to jest RAG?

**RAG (Retrieval-Augmented Generation)** to technika, która pozwala modelom językowym (np. Gemini) korzystać z Twoich prywatnych danych bez konieczności ich "douczania" (ponownego trenowania). 

Działa to w trzech krokach:
1. **Wyszukiwanie (Retrieval):** System przeszukuje Twoją bazę wiedzy w poszukiwaniu fragmentów pasujących do pytania.
2. **Rozszerzanie (Augmentation):** Znalezione fragmenty są dodawane do Twojego pytania jako kontekst.
3. **Generowanie (Generation):** Model AI czyta pytanie wraz z kontekstem i udziela precyzyjnej odpowiedzi.

---

## 🛠️ Przygotowanie Środowiska

Zanim uruchomisz projekt, musisz przygotować swój komputer.

### 1. Instalacja Pythona
Jeśli nie masz jeszcze Pythona, pobierz go i zainstaluj:
1. Wejdź na [python.org/downloads](https://www.python.org/downloads/).
2. Pobierz najnowszą wersję (np. Python 3.11 lub nowszy).
3. **Ważne:** Podczas instalacji zaznacz pole **"Add Python to PATH"**.

### 2. Utworzenie Środowiska Wirtualnego
Środowisko wirtualne pozwala trzymać biblioteki tego projektu oddzielnie od innych programów.
1. Otwórz folder projektu w terminalu.
2. Uruchom komendę:
   ```bash
   python -m venv venv
   ```
3. Aktywuj środowisko:
   - **Windows:**
     ```bash
     .\venv\Scripts\activate
     ```
   - **macOS / Linux:**
     ```bash
     source venv/bin/activate
     ```
   (Po aktywacji powinieneś zobaczyć napis `(venv)` na początku linii w terminalu).

### 3. Instalacja Bibliotek
Gdy środowisko jest aktywne, zainstaluj wymagane dodatki:
```bash
pip install -r requirements.txt
```

---

## 🔑 Jak zdobyć Gemini API Key?

Do działania programu potrzebujesz darmowego klucza od Google.
1. Wejdź na stronę [Google AI Studio](https://aistudio.google.com/).
2. Zaloguj się swoim kontem Google.
3. Kliknij przycisk **"Get API key"** w lewym dolnym rogu.
4. Kliknij **"Create API key"** (możesz wybrać nowy projekt lub istniejący).
5. Skopiuj wygenerowany klucz.

---

## ⚙️ Konfiguracja i Uruchomienie

### Konfiguracja
Otwórz plik `config.py` i wklej swój klucz zastępując "YOUR_API_KEY_HERE" swoim kluczem:
  ```python
  api_key: str = os.getenv("GEMINI_API_KEY", "YOUR_API_KEY_HERE")
  ```

### Uruchomienie
Upewnij się, że masz aktywne środowisko wirtualne i wpisz:
```bash
python main.py
```

---

## 📂 Struktura Projektu

- **`config.py`**: Tu zmieniasz klucze i dodajesz własne teksty do bazy wiedzy.
- **`engine.py`**: "Serce" systemu – zajmuje się zamianą tekstu na liczby (wektory) i wyszukiwaniem.
- **`main.py`**: Główny plik, który uruchamiasz. Możesz w nim zmienić treść pytania.
- **`requirements.txt`**: Lista narzędzi, które program musi pobrać.

---

## 💡 Dlaczego to jest ciekawe?

Ten system zawiera kluczowe technologie współczesnego AI:
- **Embeddingi:** Zamiana słów na wartości matematyczne, aby komputer "rozumiał" podobieństwo znaczeń (a nie tylko te same litery).
- **Baza Wektorowa:** Sposób na błyskawiczne przeszukiwanie tysięcy dokumentów.
- **Kontekstowy Prompt:** Instrukcja dla Gemini, która zmusza model do trzymania się faktów z Twoich dokumentów.
