
import streamlit as st
from extractors import extract_document


st.set_page_config(
    page_title="Multi Format Document Extractor",
    page_icon="📚",
    layout="wide"
)

st.title("📚 Multi-Format Document Extractor")

st.write(
    "Extract text from PDF, TXT, JSON and HTML documents."
)

st.divider()

uploaded_files = st.file_uploader(
    "Upload your documents",
    type=["pdf", "txt", "json", "html", "htm"],
    accept_multiple_files=True
)

if uploaded_files:

    st.success(f"{len(uploaded_files)} files uploaded.")

    for index, uploaded_file in enumerate(uploaded_files):

        st.divider()

        st.subheader(f"📄 {uploaded_file.name}")

        try:

            result = extract_document(
                uploaded_file.name,
                uploaded_file.getvalue()
            )

            text = result["text"]

            col1, col2, col3 = st.columns(3)

            col1.metric("File Type", result["file_type"])

            col2.metric("Total Words", len(text.split()))

            if result["file_type"] == "PDF":
                col3.metric("Total Pages", len(result["pages"]))
            else:
                col3.metric("Characters", len(text))

            if not text:
                st.warning("No readable text found.")
                continue

            st.success("Extraction successful!")

            if result["file_type"] == "PDF":

                for page in result["pages"]:

                    with st.expander(
                        f"Page {page['page_number']}"
                    ):
                        st.text(page["text"] or "No text found.")

            else:

                st.text_area(
                    "Extracted Content",
                    text,
                    height=300,
                    key=f"content_{index}"
                )

            st.download_button(
                "⬇ Download Extracted Text",
                data=text,
                file_name=(
                    uploaded_file.name.rsplit(".", 1)[0]
                    + "_extracted.txt"
                ),
                mime="text/plain",
                key=f"download_{index}"
            )

        except Exception as error:

            st.error(str(error))

else:

    st.info("Upload a document to start extraction.")

st.divider()

st.caption(
    "Multi-Format Document Extractor | Python + Streamlit"
)
