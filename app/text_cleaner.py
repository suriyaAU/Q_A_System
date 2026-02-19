# text_cleaner.py
import re
import unicodedata

def clean_text(text: str) -> str:
    """
    Comprehensive text cleaning for OCR and document processing.
    Handles special characters, OCR artifacts, formatting issues, etc.
    """
    if not text or not text.strip():
        return ""
    
    # 1. Normalize Unicode characters (fix encoding issues)
    text = unicodedata.normalize('NFKD', text)
    
    # 2. Remove URLs
    text = re.sub(r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\(\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+', '', text)
    
    # 3. Remove email addresses
    text = re.sub(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', '', text)
    
    # 4. Fix hyphenated line breaks (common in PDFs)
    text = re.sub(r'(\w+)-\s*\n\s*(\w+)', r'\1\2', text)
    
    # 5. Remove common page number patterns
    text = re.sub(r'^\s*\d+\s*$', '', text, flags=re.MULTILINE)  # Standalone numbers
    text = re.sub(r'\bPage\s+\d+\b', '', text, flags=re.IGNORECASE)
    text = re.sub(r'\d+\s+of\s+\d+', '', text, flags=re.IGNORECASE)
    
    # 6. Remove common header/footer patterns
    text = re.sub(r'^\s*-+\s*$', '', text, flags=re.MULTILINE)  # Horizontal lines
    text = re.sub(r'^\s*=+\s*$', '', text, flags=re.MULTILINE)
    
    # 7. Normalize bullet points and list markers
    text = re.sub(r'^\s*[•●○■□▪▫–—]\s+', '- ', text, flags=re.MULTILINE)
    text = re.sub(r'^\s*[►▸▹‣⦿⦾]\s+', '- ', text, flags=re.MULTILINE)
    
    # 8. Remove OCR artifacts (random isolated special characters)
    # text = re.sub(r'\s+[^a-zA-Z0-9\s.,;:!?()\[\]{}"\''-]\s+', ' ', text)
    
    # 9. Remove excessive special characters (keep common punctuation)
    text = re.sub(r'[^a-zA-Z0-9\s.,;:!?()\'"\\-—–\n\r/&%$#@+=*]', '', text)
    
    # 10. Fix multiple punctuation marks
    text = re.sub(r'([.,!?;:]){2,}', r'\1', text)
    
    # 11. Remove multiple spaces (but preserve single spaces)
    text = re.sub(r'[ \t]+', ' ', text)
    
    # 12. Normalize newlines (remove excessive line breaks)
    text = re.sub(r'\n{3,}', '\n\n', text)
    
    # 13. Remove spaces at start/end of lines
    text = re.sub(r'^\s+|\s+$', '', text, flags=re.MULTILINE)
    
    # 14. Remove empty lines at the beginning and end
    text = text.strip()
    
    # 15. Ensure sentences are properly spaced
    text = re.sub(r'([a-z])([A-Z])', r'\1. \2', text)  # Add period between lowercase and uppercase
    
    return text