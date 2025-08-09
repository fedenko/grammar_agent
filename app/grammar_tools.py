import spacy
from langchain_core.tools import Tool

# Load spaCy models
_models = {}

def _load_model(lang_code: str, model_name: str):
    try:
        nlp = spacy.load(model_name)
        _models[lang_code] = nlp
        print(f"Loaded spaCy model for {lang_code}")
    except Exception as e:
        print(f"Failed to load {model_name}: {e}")
        _models[lang_code] = None

# Load available models
_load_model("en", "en_core_web_sm")
_load_model("uk", "uk_core_news_sm")

def analyze_grammar(text: str) -> str:
    """
    Analyze grammar structure of text using spaCy.
    """
    if not text or not text.strip():
        return "Error: No text provided for analysis."
    
    # Clean input text
    text = text.strip()
    
    # Try English first, then Ukrainian
    lang = "en" if "en" in _models and _models["en"] else "uk"
    nlp = _models.get(lang)
    
    if nlp is None:
        return f"spaCy model not available. Basic analysis: Text has {len(text.split())} words."
    
    try:
        doc = nlp(text)
        analysis = [f"Grammar analysis for: '{text}'", "=" * 50]
        
        # Limit to prevent overly long responses
        tokens = list(doc)[:20]  # Max 20 tokens to avoid too long output
        
        for token in tokens:
            analysis.append(f"'{token.text}' - {token.pos_} ({token.tag_})")
            analysis.append(f"  Lemma: {token.lemma_}")
            analysis.append(f"  Dependency: {token.dep_} -> {token.head.text}")
            analysis.append("")
        
        if len(doc) > 20:
            analysis.append("... (truncated for brevity)")
            analysis.append("")
        
        # Find main verb
        main_verbs = [token for token in doc if token.pos_ in ["VERB", "AUX"]]
        if main_verbs:
            analysis.append(f"Main verb: '{main_verbs[0].text}' (lemma: {main_verbs[0].lemma_})")
        
        analysis.append(f"\nTotal tokens: {len(doc)}")
        return "\n".join(analysis)
        
    except Exception as e:
        return f"Error analyzing grammar: {str(e)}"

def create_grammar_tools():
    """Create LangChain tools for grammar analysis."""
    grammar_tool = Tool.from_function(
        name="grammar_analyzer",
        description="Analyze the grammar structure of text. Input should be the text to analyze.",
        func=analyze_grammar
    )
    
    return [grammar_tool]