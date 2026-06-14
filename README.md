# 🪶 Poetry AI Assistant

Aplikacja PoC demonstrujące wzorce: **LLM Chaining**, **RAG** i **Guardrails** w ekosystemie LangChain + Gemini.

## Wzorce architektoniczne

| Wzorzec | Opis |
|---|---|
| **Guardrails** | Walidacja wejścia (min. 3 wersy, 15 słów) przed wywołaniem LLM |
| **LLM Chaining** | Dwa niezależne wywołania Gemini (detekcja → analiza) |
| **RAG** | Pobranie realnych wierszy z `poetrydb.org` jako kontekst drugiego promptu |

## Instalacja

```bash
# 1. Sklonuj repo i przejdź do katalogu
cd streamlit_poetry-zaliczenie

# 2. Utwórz i aktywuj środowisko wirtualne
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# 3. Zainstaluj zależności
pip install -r requirements.txt

# 4. Skonfiguruj klucz API
cp .env.example .env
# → Otwórz .env i wpisz swój GOOGLE_API_KEY z Google AI Studio

# 5. Uruchom aplikację
streamlit run app.py
```

## Obsługiwani poeci

- Edgar Allan Poe
- William Shakespeare
- Emily Dickinson
- Walt Whitman
- Oscar Wilde

## Stos technologiczny

- **Frontend**: Streamlit 1.35+
- **LLM**: `gemini-1.5-flash` via LangChain + `langchain-google-genai`
- **RAG Source**: [poetrydb.org](https://poetrydb.org) (publiczne API, bez klucza)
- **Env**: `python-dotenv`
