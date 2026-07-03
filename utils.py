from pypdf import PdfReader


def extract_text_from_pdf(pdf_file):

    reader = PdfReader(pdf_file)

    text = ""

    for page in reader.pages:

        try:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

        except Exception:
            continue

    return text