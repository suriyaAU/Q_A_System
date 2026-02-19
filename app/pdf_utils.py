# app/pdf_utils.py
from pdf2image import convert_from_path
import fitz  # PyMuPDF
import os
from PIL import Image
import io

def pdf_to_images(pdf_path: str):
    """Convert entire PDF pages to images."""
    return convert_from_path(pdf_path, dpi=200)


def extract_page_content(pdf_path: str, output_dir: str):
    """
    Extract both text and embedded images from each PDF page.
    Returns a list of dicts with page number, text, and image paths.
    """
    doc = fitz.open(pdf_path)
    page_contents = []
    
    for page_num, page in enumerate(doc):
        page_data = {
            "page_num": page_num + 1,
            "text": "",
            "images": [],
            "has_text": False,
            "has_images": False
        }
        
        # Extract text from the page
        text = page.get_text("text")
        if text and text.strip():
            page_data["text"] = text
            page_data["has_text"] = True
        
        # Extract embedded images from the page
        image_list = page.get_images(full=True)
        
        for img_index, img_info in enumerate(image_list):
            try:
                xref = img_info[0]
                base_image = doc.extract_image(xref)
                image_bytes = base_image["image"]
                image_ext = base_image["ext"]
                
                # Save the extracted image
                image_filename = f"page_{page_num + 1}_img_{img_index + 1}.{image_ext}"
                image_path = os.path.join(output_dir, image_filename)
                
                with open(image_path, "wb") as img_file:
                    img_file.write(image_bytes)
                
                page_data["images"].append(image_path)
                page_data["has_images"] = True
                
            except Exception as e:
                print(f"⚠️ Failed to extract image {img_index} from page {page_num + 1}: {e}")
                continue
        
        page_contents.append(page_data)
    
    doc.close()
    return page_contents
