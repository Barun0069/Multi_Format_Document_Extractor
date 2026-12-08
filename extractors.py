
import pymupdf
import json
from bs4 import BeautifulSoup


def extract_pdf(file_bytes):

    document = pymupdf.open(
        stream=file_bytes,
        filetype="pdf"
    )

    try:
        if document.needs_pass:
            raise ValueError("Password protected PDF.")

        pages = []

        for number, page in enumerate(document, start=1):
            pages.append({
                "page_number": number,
                "text": page.get_text("text").strip()
            })

        return pages

    finally:
        document.close()


def extract_txt(file_bytes):

    for encoding in ["utf-8-sig", "utf-8", "cp1252", "latin-1"]:
        try:
            return file_bytes.decode(encoding).strip()
        except UnicodeDecodeError:
            continue

    raise ValueError("Unable to read TXT file.")


def extract_json(file_bytes):

    try:
        data = json.loads(file_bytes.decode("utf-8-sig"))

        return json.dumps(
            data,
            indent=4,
            ensure_ascii=False
        )

    except (UnicodeDecodeError, json.JSONDecodeError) as error:
        raise ValueError(f"JSON extraction error: {error}")


def extract_html(file_bytes):

    try:
        html = file_bytes.decode("utf-8-sig")

        soup = BeautifulSoup(html, "html.parser")

        for tag in soup(["script", "style", "noscript", "svg"]):
            tag.decompose()

        return soup.get_text(separator="\n", strip=True)

    except UnicodeDecodeError as error:
        raise ValueError(f"HTML extraction error: {error}")


def extract_document(file_name, file_bytes):

    extension = file_name.lower().rsplit(".", 1)[-1]

    if extension == "pdf":

        pages = extract_pdf(file_bytes)

        text = "\n\n".join(
            page["text"] for page in pages
        )

        return {
            "filename": file_name,
            "file_type": "PDF",
            "pages": pages,
            "text": text
        }

    elif extension == "txt":
        text = extract_txt(file_bytes)
        file_type = "TXT"

    elif extension == "json":
        text = extract_json(file_bytes)
        file_type = "JSON"

    elif extension in ["html", "htm"]:
        text = extract_html(file_bytes)
        file_type = "HTML"

    else:
        raise ValueError("Unsupported document format.")

    return {
        "filename": file_name,
        "file_type": file_type,
        "pages": [],
        "text": text
    }
