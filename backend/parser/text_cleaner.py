import re


def clean_text(text: str) -> str:
    """
    Basic text normalization:
    - lowercase
    - remove extra spaces
    - remove non-informative symbols
    """
    text = text.lower()
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'[^a-z0-9.,:/+\-\s]', ' ', text)
    return text.strip()
