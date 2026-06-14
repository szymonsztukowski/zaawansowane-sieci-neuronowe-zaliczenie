# 🪶 Poetycki Asystent AI

Aplikacja demonstrująca wzorce: **LLM Chaining**, **RAG** i **Guardrails** w ekosystemie LangChain z użyciem modeli Google Generative AI (Gemma 4).

## Wzorce architektoniczne

| Wzorzec | Opis |
|---|---|
| **Guardrails** | Walidacja wejścia (min. 3 wersy, 15 słów) przed wywołaniem LLM chroniąca przed halucynacjami i pustymi promptami. |
| **LLM Chaining** | Dwa niezależne wywołania modelu LLM: pierwsze do detekcji stylu i autora, a drugie do właściwej głębokiej analizy porównawczej. |
| **RAG** | Pobranie realnych utworów referencyjnych z biblioteki Wolne Lektury (`wolnelektury.pl`) jako bezpośredni kontekst drugiego promptu, pozwalający na uwiarygodnienie i poparcie analizy dowodami. |

## Obsługiwani poeci (zgodnie z listą API Wolnych Lektur)

- Adam Mickiewicz
- Wisława Szymborska
- Maria Pawlikowska-Jasnorzewska
- Czesław Miłosz
- Juliusz Słowacki
- Zbigniew Herbert
- Cyprian Kamil Norwid
- Leopold Staff
- Bolesław Leśmian
- Konstanty Ildefons Gałczyński
- Stanisław Wyspiański

## Stos technologiczny

- **Frontend**: Streamlit
- **LLM**: `gemma-4-31b-it` via LangChain (`langchain-google-genai`)
- **RAG Source**: API [wolnelektury.pl](https://wolnelektury.pl) (publiczne API, open source)
- **Env**: `python-dotenv`

## Instalacja i uruchomienie

```bash
# 1. Klonowanie repozytorium
git clone https://github.com/szymonsztukowski/zaawansowane-sieci-neuronowe-zaliczenie.git
cd zaawansowane-sieci-neuronowe-zaliczenie

# 2. Utworzenie środowiska wirtualnego
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# 3. Instalacja pakietów
pip install -r requirements.txt

# 4. Plik konfiguracyjny 
# Wymagane jest utworzenie pliku .env w głównym katalogu projektu z kluczem API
# GOOGLE_API_KEY=twój_klucz_z_google_ai_studio

# 5. Odpalenie apki
streamlit run app.py
```
