import sys
try:
    import fitz
    text = chr(10).join(p.get_text() for p in fitz.open(r"C:\Trading\Projects\连红\连红量化立项研究.pdf"))
    with open(r"C:\Trading\Projects\连红\pdf_text.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print("Success with fitz")
except ImportError:
    try:
        import PyPDF2
        reader = PyPDF2.PdfReader(r"C:\Trading\Projects\连红\连红量化立项研究.pdf")
        text = chr(10).join(p.extract_text() for p in reader.pages)
        with open(r"C:\Trading\Projects\连红\pdf_text.txt", "w", encoding="utf-8") as f:
            f.write(text)
        print("Success with PyPDF2")
    except ImportError:
        print("No PDF library found. Please run: pip install pymupdf")
