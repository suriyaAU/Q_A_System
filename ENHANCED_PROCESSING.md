# Enhanced Text and Image Processing

## Overview
The system has been upgraded to **never ignore any content** from uploaded documents. It now processes text and images separately and comprehensively.

## What Changed

### Before
- Only extracted text from PDFs
- Images were either ignored or the entire page was converted to an image
- Content could be lost if the page had mixed text and images

### After
- **Extracts embedded images separately** from each PDF page
- **Processes text content independently**
- **Runs both OCR and VLM on every image**
- **Handles scanned documents** (converts to image and processes)
- **Nothing is ignored** - all content is captured

## Processing Pipeline

### For PDF Files

#### Step 1: Page-by-Page Extraction
```
For each page:
  ├── Extract digital text (if available)
  └── Extract embedded images (charts, diagrams, photos)
```

#### Step 2: Text Processing
```
If page has text:
  └── Add to final document with page marker
```

#### Step 3: Image Processing (for each embedded image)
```
For each image:
  ├── OCR (Tesseract) → Extract any text in the image
  └── VLM (LLaVA) → Visual analysis of diagrams, charts, etc.
```

#### Step 4: Scanned Page Fallback
```
If page has no digital content:
  ├── Convert entire page to image
  ├── Run OCR on full page
  └── Run VLM if needed (diagrams, poor quality)
```

### For Direct Image Uploads

```
For each image file (.png, .jpg, .jpeg):
  ├── OCR (Tesseract) → Extract text
  └── VLM (LLaVA) → Visual understanding
```

## Example: Page with 80% Text + 20% Image

**What happens:**

1. **Text Extraction**
   - Digital text is extracted and preserved
   - Added to document: `--- Page N Text ---`

2. **Image Extraction**
   - Embedded image is saved separately
   - **OCR runs** → Captures any text within the image
   - **VLM runs** → Analyzes visual content (chart interpretation, diagram flow, etc.)
   - Both outputs added to document with markers

3. **Result**
   - Text content: ✅ Captured
   - Image text content: ✅ Captured via OCR
   - Image visual content: ✅ Captured via VLM
   - **Nothing is lost!**

## Output Format

The final indexed text includes clear markers:

```
--- Page 1 Text ---
[Digital text from page]

--- Page 1 Image 1 (OCR) ---
[Text extracted from image]

--- Page 1 Image 1 (Visual Analysis) ---
[AI description of diagram/chart]

--- Page 2 Text ---
[Next page text...]
```

## Technologies Used

- **PyMuPDF (fitz)** - Extracts text and images from PDF pages
- **Tesseract OCR** - Extracts text from images
- **LLaVA (Vision Language Model)** - Understands visual content
- **FAISS** - Vector storage for retrieval
- **Sentence Transformers** - Text embeddings

## Installation

Install the new dependency:

```bash
pip install PyMuPDF==1.24.0
```

Or install all requirements:

```bash
pip install -r requirements.txt
```

## Benefits

1. ✅ **No content loss** - Text and images processed separately
2. ✅ **Diagram understanding** - VLM analyzes flowcharts, architecture diagrams
3. ✅ **Text in images** - OCR captures text within images
4. ✅ **Scanned document support** - Handles fully scanned PDFs
5. ✅ **Better Q&A accuracy** - More comprehensive content in RAG system
6. ✅ **Detailed logging** - See exactly what's being processed

## Usage

Upload documents as before:

```bash
# Upload PDF with mixed content
POST /upload-multiple
files: [document.pdf]

# Response shows detailed processing
📄 Processing PDF: document.pdf
📃 Page 1:
   - Has text: True
   - Has images: True (2 images)
   ✓ Extracted 1543 characters of text
   🖼️  Processing image 1/2...
      ✓ OCR extracted 234 characters
      ✓ VLM analysis: 456 characters
```

## Query Handling

The system now includes:
- Text content from pages
- OCR text from images
- Visual analysis of diagrams
- Full context for better answers

Example query:
```
Q: "What does the architecture diagram show?"
A: [Includes VLM analysis of the diagram embedded in the PDF]
```

## Performance Considerations

- Processing time increases (more thorough analysis)
- Each image runs through OCR + VLM
- Trade-off: **Completeness vs Speed**
- Recommended: Use for important documents where accuracy matters

## Configuration

Adjust thresholds in `app/page_router.py`:

```python
# Minimum text length to be considered "good"
is_good_text(text, min_len=300)

# Keywords for diagram detection
keywords = ["flow", "process", "architecture", ...]
```
