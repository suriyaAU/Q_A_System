# main.py
from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import os
from app.llm_service import LLMService
from app.document_loader import load_pdf, load_txt
from app.text_cleaner import clean_text
from app.chunker import chunk_text
from app.rag_service import RAGService
from dotenv import load_dotenv
load_dotenv()
from typing import List
from app.vlm_service import VLMService
from app.ocr_service import ocr_image
from app.page_router import is_good_text, is_diagram_like, should_use_vlm
from app.pdf_utils import pdf_to_images, extract_page_content

vlm = VLMService()

app = FastAPI()

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

llm = LLMService()
UPLOAD_DIR = "data/uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

rag = RAGService()


@app.post("/upload-multiple")
async def upload_multiple_files(files: List[UploadFile] = File(...)):
    uploaded = []

    for file in files:
        file_path = f"{UPLOAD_DIR}/{file.filename}"

        with open(file_path, "wb") as f:
            f.write(await file.read())

        # Initialize final_text for each file
        final_text = ""

        # Handle different file types
        if file.filename.endswith(".pdf"):
            print(f"\n📄 Processing PDF: {file.filename}")
            
            # Extract text and images from each page
            page_contents = extract_page_content(file_path, UPLOAD_DIR)
            
            for page_data in page_contents:
                page_num = page_data["page_num"]
                page_text = page_data["text"]
                page_images = page_data["images"]
                
                print(f"\n📃 Page {page_num}:")
                print(f"   - Has text: {page_data['has_text']}")
                print(f"   - Has images: {page_data['has_images']} ({len(page_images)} images)")
                
                # Process text content
                if page_data["has_text"]:
                    final_text += f"\n--- Page {page_num} Text ---\n"
                    final_text += page_text + "\n"
                    print(f"   ✓ Extracted {len(page_text)} characters of text")
                
                # Process each embedded image separately
                for img_idx, img_path in enumerate(page_images):
                    print(f"   🖼️  Processing image {img_idx + 1}/{len(page_images)}...")
                    
                    # Always run OCR on images (might contain text)
                    try:
                        ocr_text = ocr_image(img_path)
                        if ocr_text and len(ocr_text.strip()) > 20:
                            final_text += f"\n--- Page {page_num} Image {img_idx + 1} (OCR) ---\n"
                            final_text += ocr_text + "\n"
                            print(f"      ✓ OCR extracted {len(ocr_text)} characters")
                    except Exception as e:
                        print(f"      ⚠️ OCR failed: {e}")
                    
                    # Use VLM for visual understanding
                    try:
                        vlm_text = vlm.explain_image(img_path)
                        if vlm_text and len(vlm_text.strip()) > 10:
                            final_text += f"\n--- Page {page_num} Image {img_idx + 1} (Visual Analysis) ---\n"
                            final_text += vlm_text + "\n"
                            print(f"      ✓ VLM analysis: {len(vlm_text)} characters")
                    except Exception as e:
                        print(f"      ⚠️ VLM failed: {e}")
                
                # If page has no text and no images, it might be scanned - convert entire page
                if not page_data["has_text"] and not page_data["has_images"]:
                    print(f"   📷 No digital content found - treating as scanned page")
                    page_image_path = f"{UPLOAD_DIR}/{file.filename}_fullpage_{page_num}.png"
                    
                    # Convert this specific page to image
                    pages = pdf_to_images(file_path)
                    if page_num - 1 < len(pages):
                        pages[page_num - 1].save(page_image_path)
                        
                        # OCR the full page
                        try:
                            ocr_text = ocr_image(page_image_path)
                            if ocr_text:
                                final_text += f"\n--- Page {page_num} (Scanned - OCR) ---\n"
                                final_text += ocr_text + "\n"
                                print(f"      ✓ Scanned page OCR: {len(ocr_text)} characters")
                        except Exception as e:
                            print(f"      ⚠️ OCR failed: {e}")
                        
                        # Use VLM if OCR didn't work well
                        if should_use_vlm(ocr_text if 'ocr_text' in locals() else "", True):
                            try:
                                vlm_text = vlm.explain_image(page_image_path)
                                if vlm_text:
                                    final_text += f"\n--- Page {page_num} (Scanned - Visual Analysis) ---\n"
                                    final_text += vlm_text + "\n"
                                    print(f"      ✓ Scanned page VLM: {len(vlm_text)} characters")
                            except Exception as e:
                                print(f"      ⚠️ VLM failed: {e}")
        
        elif file.filename.endswith(".txt"):
            final_text = load_txt(file_path)
        
        elif file.filename.lower().endswith((".png", ".jpg", ".jpeg")):
            # Handle direct image uploads
            print(f"\n🖼️ Processing Image: {file.filename}")
            
            # Always run OCR (image might contain text)
            try:
                ocr_text = ocr_image(file_path)
                if ocr_text and len(ocr_text.strip()) > 10:
                    final_text = f"--- Image OCR Text ---\n{ocr_text}\n"
                    print(f"   ✓ OCR extracted {len(ocr_text)} characters")
            except Exception as e:
                print(f"   ⚠️ OCR failed: {e}")
                ocr_text = ""
            
            # Always run VLM for visual understanding
            try:
                vlm_text = vlm.explain_image(file_path)
                if vlm_text and len(vlm_text.strip()) > 10:
                    final_text += f"\n--- Visual Analysis ---\n{vlm_text}\n"
                    print(f"   ✓ VLM analysis: {len(vlm_text)} characters")
            except Exception as e:
                print(f"   ⚠️ VLM failed: {e}")
        else:
            continue

        # Clean the FINAL text (not raw_text!)
        cleaned_text = clean_text(final_text)
        chunks = chunk_text(cleaned_text)

        print(f"✅ INGESTING FILE: {file.filename}")
        rag.ingest(chunks, doc_id=file.filename)

        uploaded.append({
            "filename": file.filename,
            "chunks": len(chunks)
        })

    return {
        "message": "Files uploaded and indexed successfully",
        "files": uploaded
    }


@app.post("/query")
async def query_rag(question: str):
    context_chunks = rag.retrieve(question)

    context = "\n".join([chunk["text"] for chunk in context_chunks])


    prompt = f"""
Answer ONLY using the context below.
If the answer is not in the context, say "I don't know".

Context:
{context}

Question:
{question}
"""

    answer = llm.generate_answer(prompt)

    return {
        "question": question,
        "answer": answer,
        "sources": context_chunks
    }