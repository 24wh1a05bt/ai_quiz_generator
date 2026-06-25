from pptx import Presentation

def validate_pptx(file, max_size_mb: float = 50.0) -> str:
    """Validate uploaded PPTX file."""
    if not file.name.endswith(".pptx"):
        raise ValueError("Only .pptx files are allowed.")
    if file.size > max_size_mb * 1024 * 1024:
        raise ValueError(f"File size exceeds the {max_size_mb} MB limit.")
    return file.name

def extract_text_from_pptx(uploaded_file) -> list[dict]:
    """Extract slide number, title, and content from a PPTX file."""
    prs = Presentation(uploaded_file)
    slides_data = []
    
    for i, slide in enumerate(prs.slides, start=1):
        slide_text = []
        title = ""
        
        for shape in slide.shapes:
            if shape.has_text_frame:
                text = shape.text_frame.text.strip()
                if not text:
                    continue
                # Heuristic: first text shape is typically the title
                if not title:
                    title = text
                slide_text.append(text)
                
        slides_data.append({
            "slide_number": i,
            "title": title or f"Slide {i}",
            "content": " ".join(slide_text)
        })
        
    return slides_data