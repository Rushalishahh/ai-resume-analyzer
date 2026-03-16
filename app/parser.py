import pdfplumber
import io

def extract_text_from_pdf(file_bytes: bytes):

    text = ""

    try:
        with pdfplumber.open(io.BytesIO(file_bytes)) as pdf:

            for page in pdf.pages:

                page_text = page.extract_text()

                if page_text:
                    text += page_text + "\n"

    except Exception as e:
        print("PDF Error:", e)

    return text.strip()
