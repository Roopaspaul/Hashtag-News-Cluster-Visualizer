import spacy
import re
from html import unescape

def clean_text(text):
    text = unescape(text)
    text = re.sub(r"<[^>]+>", "", text)  # remove HTML tags
    text = re.sub(r"http\S+", "", text)  # remove URLs
    text = re.sub(r"[^\w\s]", "", text)  # remove punctuations
    return text.strip()

# Load English model from spaCy
nlp = spacy.load("en_core_web_sm")

def extract_hashtags(text):
    if not text:
        return []
    
    doc = nlp(text)
    
    # Extract proper nouns and named entities
    keywords = set()

    for token in doc:
        if token.pos_ in ("PROPN", "NOUN") and not token.is_stop:
            keywords.add("#" + token.text.lower())

    for ent in doc.ents:
        if ent.label_ in ("ORG", "GPE", "PERSON", "EVENT"):
            keywords.add("#" + ent.text.lower().replace(" ", ""))

    return list(keywords)[:5]  # return top 5 keywords as pseudo-hashtags
def clean_text(text):
    text = re.sub(r"http\S+", "", text)
    text = re.sub(r"[^a-zA-Z0-9#@ ]", "", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip().lower()