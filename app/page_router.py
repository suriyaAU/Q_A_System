# app/page_router.py

def is_good_text(text: str, min_len=300) -> bool:
    """Check if extracted text is substantial enough."""
    return len(text.strip()) >= min_len


def is_diagram_like(text: str) -> bool:
    """Detect if text suggests diagram or flowchart content."""
    keywords = ["flow", "process", "architecture", "diagram", "yes", "no", "->", "decision", "start", "end"]
    score = sum(1 for k in keywords if k in text.lower())
    return score >= 2


def should_use_vlm(text: str, has_images: bool) -> bool:
    """
    Determine if Vision Language Model should be used.
    Returns True if:
    - Page has images AND (text is poor quality OR appears to be diagram)
    - Page has only images (scanned document)
    """
    if not has_images:
        return False
    
    # If no text or very little text, use VLM
    if not text or len(text.strip()) < 50:
        return True
    
    # If text suggests diagram, use VLM
    if is_diagram_like(text):
        return True
    
    return False
