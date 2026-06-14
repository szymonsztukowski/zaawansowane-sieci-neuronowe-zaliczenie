import random
from datetime import date
import requests
import streamlit as st
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, SystemMessage

# CONFIG
load_dotenv()

st.set_page_config(
    page_title="Poetry AI Assistant",
    page_icon="🪶",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# CUSTOM CSS FOR STREAMLIT
st.markdown(
    """
    <style>
    /* Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,700;1,400&family=Inter:wght@300;400;500;600&display=swap');

    /* Hide default Streamlit chrome */
    #MainMenu, footer, header { visibility: hidden; }
    .stDeployButton { display: none !important; }

    /* Page background */
    .stApp {
        background: linear-gradient(135deg, #0f0c29 0%, #1a1040 50%, #24243e 100%);
        min-height: 100vh;
        font-family: 'Inter', sans-serif;
    }
    
    /* Remove huge default Streamlit bottom padding */
    .block-container {
        padding-bottom: 2rem !important;
    }

    /* Hero section – seamlessly blends with page background */
    .hero-container {
        text-align: center;
        padding: 2.5rem 2rem 1.5rem;
        margin-bottom: 0;
    }
    .hero-badge {
        display: inline-block;
        background: rgba(138,43,226,0.2);
        border: 1px solid rgba(138,43,226,0.4);
        color: #c084fc;
        font-size: 0.72rem;
        font-weight: 600;
        letter-spacing: 0.15em;
        text-transform: uppercase;
        padding: 0.35rem 1rem;
        border-radius: 999px;
        margin-bottom: 1.4rem;
    }
    .hero-title {
        font-family: 'Playfair Display', serif;
        font-size: clamp(2.4rem, 5vw, 3.8rem);
        font-weight: 700;
        background: linear-gradient(135deg, #e2c4ff 0%, #a78bfa 50%, #818cf8 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        line-height: 1.2;
        margin-bottom: 1rem;
    }
    .hero-subtitle {
        color: rgba(196,181,253,0.68);
        font-size: 1.05rem;
        font-weight: 300;
        max-width: 600px;
        margin: 0 auto 1rem;
        line-height: 1.75;
        text-align: center;
    }
    /* Thin decorative separator below hero – much subtler than a full border */
    .hero-divider {
        width: 60px;
        height: 2px;
        background: linear-gradient(90deg, transparent, rgba(167,139,250,0.5), transparent);
        margin: 0 auto 1rem;
        border-radius: 999px;
    }

    /* Panel labels */
    .panel-label {
        font-family: 'Inter', sans-serif;
        font-size: 0.72rem;
        font-weight: 600;
        letter-spacing: 0.12em;
        text-transform: uppercase;
        color: #a78bfa;
        margin-bottom: 0.6rem;
    }

    /* Textarea styling */
    .stTextArea textarea {
        background: rgba(15,12,41,0.8) !important;
        border: 1px solid rgba(138,43,226,0.35) !important;
        border-radius: 12px !important;
        color: #e2e8f0 !important;
        font-family: 'Playfair Display', serif !important;
        font-size: 0.95rem !important;
        line-height: 1.75 !important;
        padding: 1rem 1.1rem !important;
        caret-color: #a78bfa;
        transition: border-color 0.25s ease, box-shadow 0.25s ease;
    }
    .stTextArea textarea:focus {
        border-color: #a78bfa !important;
        box-shadow: 0 0 0 3px rgba(167,139,250,0.18) !important;
    }
    .stTextArea textarea::placeholder { color: rgba(148,163,184,0.45) !important; }

    /* Primary action button */
    div.stButton > button {
        width: 100%;
        background: linear-gradient(135deg, #7c3aed 0%, #5b21b6 100%);
        color: #fff;
        border: none;
        border-radius: 12px;
        padding: 0.85rem 1.5rem;
        font-family: 'Inter', sans-serif;
        font-size: 1rem;
        font-weight: 600;
        letter-spacing: 0.03em;
        cursor: pointer;
        box-shadow: 0 4px 20px rgba(124,58,237,0.4);
        transition: all 0.25s ease;
        margin-top: 0.6rem;
    }
    div.stButton > button:hover {
        background: linear-gradient(135deg, #8b5cf6 0%, #6d28d9 100%);
        box-shadow: 0 6px 28px rgba(124,58,237,0.55);
        transform: translateY(-1px);
    }
    div.stButton > button:active { transform: translateY(0); }

    /* Result box placeholder */
    .result-box-placeholder {
        background: rgba(30, 41, 59, 0.5);
        border: 1px solid rgba(148, 163, 184, 0.15);
        border-radius: 12px;
        padding: 1.5rem;
        color: rgba(148,163,184,0.55);
        font-style: italic;
        font-size: 1.05rem;
        line-height: 1.8;
    }
        background: rgba(30, 41, 59, 0.5);
        border: 1px solid rgba(148, 163, 184, 0.15);
        border-radius: 12px;
        padding: 1.5rem;
        color: rgba(148,163,184,0.55);
        font-style: italic;
        font-size: 1.05rem;
        line-height: 1.8;
    }

    /* Detected author pill/chip */
    .author-chip {
        display: inline-flex;
        align-items: center;
        gap: 0.5rem;
        background: linear-gradient(135deg, rgba(167,139,250,0.25), rgba(99,102,241,0.2));
        border: 1px solid rgba(167,139,250,0.4);
        border-radius: 999px;
        padding: 0.4rem 1.1rem;
        font-size: 1rem;
        font-weight: 600;
        color: #c4b5fd;
        margin-bottom: 1rem;
    }

    /* Alert / error boxes */
    .stAlert { border-radius: 12px !important; }

    /* Expander */
    .streamlit-expanderHeader {
        background: rgba(255,255,255,0.04) !important;
        border: 1px solid rgba(138,43,226,0.2) !important;
        border-radius: 10px !important;
        color: #a78bfa !important;
        font-family: 'Inter', sans-serif;
        font-size: 0.9rem;
    }
    .streamlit-expanderContent {
        background: rgba(15,12,41,0.6) !important;
        border: 1px solid rgba(138,43,226,0.15) !important;
        border-top: none !important;
        border-radius: 0 0 10px 10px !important;
        color: #cbd5e1 !important;
        font-family: 'Playfair Display', serif;
        font-size: 0.88rem;
        line-height: 1.9;
    }

    /* Horizontal rule */
    hr { border-color: rgba(138,43,226,0.2) !important; }

    /* Status widget */
    .stStatus { border-radius: 12px !important; }
    </style>
    """,
    unsafe_allow_html=True,
)

###########
# CONSTANTS

# Poets available for detection.
# Keys - display name shown to user and passed to the LLM.
# Values - URL slug used by the Wolne Lektury API.
# All slugs verified live against wolnelektury.pl/api (min. 15 lyric works each).
SUPPORTED_AUTHORS: dict[str, str] = {
    "Jan Kochanowski":               "jan-kochanowski",              # 465 lyric works
    "Adam Mickiewicz":               "adam-mickiewicz",              # 132 lyric works
    "Juliusz Słowacki":              "juliusz-slowacki",             #  85 lyric works
    "Cyprian Kamil Norwid":          "cyprian-kamil-norwid",         #  37 lyric works
    "Adam Asnyk":                    "adam-asnyk",                   #  84 lyric works
    "Maria Konopnicka":              "maria-konopnicka",             # 245 lyric works
    "Kazimierz Przerwa-Tetmajer":    "kazimierz-przerwa-tetmajer",   #  86 lyric works
    "Jan Kasprowicz":                "jan-kasprowicz",               #  65 lyric works
    "Stanisław Wyspiański":          "stanislaw-wyspianski",         #  18 lyric works
    "Julian Tuwim":                  "julian-tuwim",                 # 114 lyric works
    "Maria Pawlikowska-Jasnorzewska":"maria-pawlikowska-jasnorzewska",# 144 lyric works
    "Bolesław Leśmian":              "boleslaw-lesmian",             # 274 lyric works
    "Konstanty Ildefons Gałczyński": "konstanty-ildefons-galczynski",#  34 lyric works
    "Zuzanna Ginczanka":             "zuzanna-ginczanka",            #  32 lyric works
    "Krzysztof Kamil Baczyński":     "krzysztof-kamil-baczynski",    # 195 lyric works
    "Tadeusz Gajcy":                 "tadeusz-gajcy",                #  41 lyric works
}

WL_API_BASE = "https://wolnelektury.pl/api"

# FUNCTIONS

def extract_text(content: str | list) -> str:
    """
    Safely extract plain text from an LLM response content field.

    LangChain 4.x + Gemma/Gemini thinking models may return content as a list
    of blocks, including internal 'thinking' blocks. This helper:
    - Normalises both str and list inputs into a single string.
    - Skips blocks whose type is 'thinking' (model's internal reasoning).
    """
    if isinstance(content, str):
        return content.strip()

    parts = []
    for block in content:
        if isinstance(block, dict):
            # Skip the model's internal chain-of-thought
            if block.get("type") == "thinking":
                continue
            parts.append(block.get("text", str(block)))
        else:
            parts.append(str(block))
    return " ".join(parts).strip()


def validate_poem(text: str) -> tuple[bool, str]:
    """
    Guardrail: validate that the submitted text is a plausible poem.

    Rules:
    - At least 3 non-empty lines
    - At least 15 words total

    Returns:
    (is_valid, error_message)
    """
    lines = [line for line in text.strip().splitlines() if line.strip()]
    words = text.split()

    if len(lines) < 3:
        return False, (
            "**Text too short.** Your poem must contain at least **3 lines**. "
            "Please paste a more complete excerpt and try again."
        )
    if len(words) < 15:
        return False, (
            "**Too few words.** Your poem must contain at least **15 words**. "
            "Make sure you are pasting a complete fragment."
        )
    return True, ""


def detect_author(poem: str, llm: ChatGoogleGenerativeAI) -> str:
    """
    LLM Call 1 - identify which supported poet the submitted poem most resembles.

    The model is instructed to return ONLY the poet's name with no extra text.
    A post-processing step maps the raw response to one of the known authors.

    Parameters:
    poem : str
        The user-submitted poem.
    llm : ChatGoogleGenerativeAI
        Initialised LangChain chat model.

    Returns:
    str
        Display name of the detected author.
    """
    authors_list = ", ".join(SUPPORTED_AUTHORS.keys())

    today = date.today().strftime("%d %B %Y")  # e.g. "14 June 2026"
    system_msg = SystemMessage(content=(
        f"Today's date is {today}. "
        "You are an expert in Polish and world literature. "
        "Your response must contain ONLY the poet's full name — "
        "no extra text, no punctuation, no commentary whatsoever."
    ))
    human_msg = HumanMessage(content=(
        f"Identify which of the following poets this poem most closely resembles: "
        f"[{authors_list}].\n\n"
        f"User's poem:\n{poem}\n\n"
        "Return ONLY the poet's full name."
    ))

    response = llm.invoke([system_msg, human_msg])
    raw = extract_text(response.content)

    # Map the raw response to one of the supported authors (case-insensitive)
    for author in SUPPORTED_AUTHORS:
        if author.lower() in raw.lower():
            return author

    # Fallback: return the raw model output if no match found
    return raw


def fetch_reference_poems(author_name: str, n: int = 2) -> list[dict]:
    """
    RAG Retrieval - fetch n random lyric poems by the detected author
    from the Wolne Lektury public API (wolnelektury.pl).

    The retrieval performs three HTTP hops:
      1. List all lyric books for the author slug.
      2. Fetch the book detail to obtain the `.txt` download URL.
      3. Download the plain-text file and split it into lines.

    Parameters:
    author_name : str
        Display name of the author (key in SUPPORTED_AUTHORS).
    n : int
        Number of reference poems to retrieve (default: 2).

    Returns:
    list[dict]
        List of dicts with keys 'title' (str) and 'lines' (list[str]).

    Raises
    
    ValueError
        If the author slug is unknown or the API returns no results.
    requests.HTTPError
        If any HTTP request fails.
    """
    slug = SUPPORTED_AUTHORS.get(author_name)
    if not slug:
        raise ValueError(f"Unknown author: {author_name}")

    # 1. list lyric books for this author
    books_url = f"{WL_API_BASE}/authors/{slug}/kinds/liryka/books/"
    resp = requests.get(books_url, timeout=10)
    resp.raise_for_status()
    books = resp.json()

    if not books:
        raise ValueError(f"No lyric works found for author slug '{slug}' on Wolne Lektury.")

    # Pick a random sample (up to n) from the full book list
    selected = random.sample(books, min(n, len(books)))

    poems: list[dict] = []
    for book in selected:
        book_slug = book.get("slug", "")
        title = book.get("title", "Untitled")

        # 2. fetch book detail to get the .txt URL
        detail_url = f"{WL_API_BASE}/books/{book_slug}/"
        detail_resp = requests.get(detail_url, timeout=10)
        detail_resp.raise_for_status()
        detail = detail_resp.json()

        txt_url = detail.get("txt")
        if not txt_url:
            continue  # skip books without a plain-text version

        # 3. download the plain-text poem
        txt_resp = requests.get(txt_url, timeout=15)
        txt_resp.raise_for_status()
        # Wolne Lektury .txt files use UTF-8
        raw_text = txt_resp.content.decode("utf-8", errors="replace")

        # Strip the WL license footer that starts after the poem text.
        # The footer begins with a line like "Ta lektura, podobnie jak..."
        # or a dashed separator "--"
        license_markers = [
            "Ta lektura, podobnie",
            "Wszystkie zasoby Wolnych Lektur",
            "Ten utwór jest w domenie",
        ]
        for marker in license_markers:
            idx = raw_text.find(marker)
            if idx != -1:
                raw_text = raw_text[:idx]
                break

        lines = [ln.rstrip() for ln in raw_text.splitlines()]
        
        # 1. Pomiń nagłówek Wolnych Lektur (Autor, Tytuł zbioru, Tytuł wiersza)
        start_idx = 0
        for i in range(min(15, len(lines))):
            ln = lines[i].strip()
            ln_lower = ln.lower()
            
            if not ln:
                start_idx = i + 1
                continue
                
            # Wolne Lektury dodają metadane w osobnych liniach, 
            # szukamy więc dokładnego dopasowania by nie uciąć linijek wiersza,
            # w których poetycko powtórzony jest np. tytuł.
            if ln_lower == author_name.lower() or ln_lower == title.lower():
                start_idx = i + 1
                continue
                
            # Jeśli to krótki tekst (np. nazwa zbioru jak "Pocałunki", zwykle < 40 znaków)
            # a w pobliżu występuje jeszcze czysty tytuł, traktujemy to jako nagłówek.
            is_header_part = False
            if len(ln) < 40:
                for j in range(i + 1, min(i + 4, len(lines))):
                    next_ln = lines[j].strip().lower()
                    if next_ln == title.lower() or next_ln == author_name.lower():
                        is_header_part = True
                        break
                    
            if is_header_part:
                start_idx = i + 1
                continue
                
            # Jeśli nic nie pasuje, trafiliśmy na pierwszą właściwą linijkę wiersza!
            break
            
        content_lines = lines[start_idx:]
        
        # 2. Usuń puste linie i separatory (--) z samego końca tekstu
        while content_lines and (not content_lines[-1].strip() or content_lines[-1].startswith("--")):
            content_lines.pop()

        poems.append({"title": title, "lines": content_lines})

    if not poems:
        raise ValueError(f"Could not retrieve poem text for any book by '{author_name}'.")

    return poems


def build_context_snippet(poems: list[dict]) -> str:
    """
    Build a formatted text block from the retrieved reference poems.

    Each poem is truncated to the first 20 lines to keep the LLM context concise.

    Parameters:
    poems : list[dict]
        Poem dicts returned by PoetryDB (keys: 'title', 'lines').

    Returns:
    str
        Formatted multi-poem string ready to inject into an LLM prompt.
    """
    snippets = []
    for poem in poems:
        title = poem.get("title", "Untitled")
        lines = poem.get("lines", [])
        body = "\n".join(lines[:20])  # limit to 20 lines to avoid token overflow
        snippets.append(f"**{title}**\n{body}")
    return "\n\n\n\n".join(snippets)


def analyze_similarity(
    poem: str,
    author: str,
    context: str,
    llm: ChatGoogleGenerativeAI,
) -> str:
    """
    LLM Call 2 - generate a detailed stylistic comparison using RAG context.

    The model receives the user's poem AND real reference poems from PoetryDB,
    then explains concretely why the user's style resembles the detected author.

    Parameters:
    poem : str
        The user-submitted poem.
    author : str
        Name of the detected author.
    context : str
        Reference poems retrieved from PoetryDB (RAG knowledge base).
    llm : ChatGoogleGenerativeAI
        Initialised LangChain chat model.

    Returns:
    str
        Detailed literary analysis as plain text.
    """
    today = date.today().strftime("%d %B %Y")  # e.g. "14 June 2026"
    system_msg = SystemMessage(content=(
        f"Today's date is {today}. "
        "You are an eminent literary critic specialising in Polish and world poetry. "
        "Write in an academic yet accessible style, using concrete examples from the provided reference texts. "
        "Detect the language of the user's poem and respond in that same language. "
        "If you cannot confidently detect the language, respond in Polish."
    ))
    human_msg = HumanMessage(content=(
        f"You are given a user's poem and sample works by **{author}**, "
        f"the poet whose style the user most closely resembles.\n\n"
        f"### User's poem\n{poem}\n\n"
        f"### RAG reference context (poems retrieved from Wolne Lektury)\n{context}\n\n"
        f"Explain in detail (minimum 4-5 sentences) why the user's poem resembles {author}'s style. "
        "Refer directly to rhyme schemes, mood, structure, vocabulary, and themes "
        "present in the provided reference poems. "
        "CRITICAL: Base your analysis and quotes EXCLUSIVELY on the 'RAG reference context' provided above. Do not hallucinate or reference poems outside of this context. "
        "Respond in the same language as the user's poem; if uncertain, respond in Polish."
    ))

    response = llm.invoke([system_msg, human_msg])
    return extract_text(response.content)


# UI

# Hero section
st.markdown(
    """
    <div class="hero-container">
        <div class="hero-badge">Projekt zaliczeniowy - zaawansowane sieci neuronowe</div>
        <h1 class="hero-title">Poetycki asystent AI</h1>
        <p class="hero-subtitle">
            Wklej swój wiersz, a AI odgadnie, którego klasycznego poetę przypominasz -
            i wyjaśni dlaczego, korzystając z prawdziwych tekstów z bazy Wolne Lektury. Narzędzie idealnie sprawdzi się w poszukiwaniu inspiracji, eksplorowaniu nowych pozycji literackich i analizowaniu stylu ulubionych twórców, co może być świetnym uzupełnieniem dla osób planujących rozwijać pasję do pisania.
        </p>
    </div>
    <div class="hero-divider"></div>
    """,
    unsafe_allow_html=True,
)

# Layout: Single column (everything stacked)
st.markdown('<div class="panel-label">Twój wiersz</div>', unsafe_allow_html=True)
poem_input = st.text_area(
    label="poem_input",
    label_visibility="collapsed",
    placeholder=(
        "Wklej tutaj swój wiersz lub fragment...\n\n"
    ),
    height=300,
    key="poem_textarea",
)
analyze_btn = st.button("Szukaj inspiracji", key="analyze_btn")

st.markdown("<br>", unsafe_allow_html=True)
st.markdown('<div class="panel-label">Wynik analizy</div>', unsafe_allow_html=True)

if not analyze_btn:
    # Placeholder shown before the user submits anything
    st.markdown(
        """
        <div class="result-box-placeholder">
            Wyniki pojawią się tutaj po kliknięciu przycisku analizy.
            Aplikacja przeprowadzi trzyetapowy potok analizy Twojego tekstu.
        </div>
        """,
        unsafe_allow_html=True,
    )
else:
    # Guardrail validation
    is_valid, error_message = validate_poem(poem_input)
    if not is_valid:
        st.error(error_message)
        st.stop()

    # Initialise the LLM (shared across both chain calls)
    # Gemma 4 31B instruction-tuned via Google AI Studio
    llm = ChatGoogleGenerativeAI(
        model="gemma-4-31b-it",
        temperature=0.3,
    )

    detected_author: str | None = None
    reference_poems: list[dict] = []
    context_text: str = ""
    analysis: str = ""

    with st.status("Analizuję Twój wiersz…", expanded=True) as status_widget:

        # Krok 1 - detekcja autora
        st.write("**Krok 1/3** – Identyfikacja stylu autora przez LLM…")
        try:
            detected_author = detect_author(poem_input, llm)
        except Exception as exc:
            status_widget.update(label="Błąd LLM", state="error")
            st.error(f"Nie udało się zidentyfikować autora: {exc}")
            st.stop()

        st.write(f"   Wykryty autor: **{detected_author}**")

        # RAG retrieval z API Wolnych Lektur
        st.write(f"**Krok 2/3** – Pobieranie wierszy referencyjnych z Wolne Lektury…")
        try:
            reference_poems = fetch_reference_poems(detected_author, n=2)
            context_text = build_context_snippet(reference_poems)
        except Exception as exc:
            status_widget.update(label="Brak danych z Wolne Lektury", state="error")
            st.error(
                f"Nie można pobrać wierszy dla autora **{detected_author}**: {exc}\n\n"
                "Sprawdź połączenie z internetem i spróbuj ponownie."
            )
            st.stop()

        st.write(f"   Pobrano {len(reference_poems)} utwory referencyjne.")

        # Krok 3 - Generowanie analizy porównawczej
        st.write("**Krok 3/3** – Generowanie szczegółowej analizy porównawczej…")
        try:
            analysis = analyze_similarity(poem_input, detected_author, context_text, llm)
        except Exception as exc:
            status_widget.update(label="Błąd analizy", state="error")
            st.error(f"Wystąpił problem podczas generowania analizy: {exc}")
            st.stop()

        st.write("Analiza gotowa!")
        status_widget.update(
            label="Analiza zakończona pomyślnie!",
            state="complete",
            expanded=False,
        )

    # Wyświetlanie wyników

    # Autor
    st.markdown(
        f'<div class="author-chip">{detected_author}</div>',
        unsafe_allow_html=True,
    )

    # Tekst analizy w natywnym kontenerze z obramowaniem (Streamlit 1.58+)
    with st.container(border=True):
        st.markdown(analysis)

    # Wiersze referencyjne ukryte w expanderze, żeby zachować przejrzystość interfejsu
    if reference_poems:
        with st.expander("Zobacz wiersze referencyjne (kontekst RAG - API Wolne Lektury)"):
            for poem in reference_poems:
                title = poem.get("title", "Bez tytułu")
                lines = poem.get("lines", [])
                # Tytuł wiersza - ostylowany jako wyraźny nagłówek
                st.markdown(
                    f"<div style='font-size: 1.25rem; font-weight: 700; color: #e2e8f0; margin-bottom: 0.5rem; font-family: \"Playfair Display\", serif;'>{title}</div>", 
                    unsafe_allow_html=True
                )
                
                # Używamy white-space: pre-wrap by zachować twarde spacje i łamanie linii poezji
                poem_text = "\n".join(lines[:80])
                poem_html = f'<div style="white-space: pre-wrap; font-family: \'Inter\', sans-serif; font-size: 0.95rem; line-height: 1.6; color: rgba(196,181,253,0.9); background: rgba(30, 41, 59, 0.4); padding: 1rem; border-radius: 8px; margin-bottom: 1rem;">{poem_text}</div>'
                st.markdown(poem_html, unsafe_allow_html=True)

# Footer
st.markdown(
    """
    <div style="text-align: center; margin-top: 3rem; padding-top: 1rem; border-top: 1px solid rgba(167,139,250,0.15); color: rgba(196,181,253,0.5); font-size: 0.85rem; font-family: 'Inter', sans-serif; padding-bottom: 0.5rem;">
        Projekt zaliczeniowy zrealizowany przez: <strong>Szymon Sztukowski</strong> i <strong>Michał Okopny</strong>
    </div>
    """,
    unsafe_allow_html=True,
)
