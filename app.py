from flask import Flask, render_template, request, send_file
import pytesseract
import easyocr
from PIL import Image, ImageEnhance
import fitz
import os
import google.generativeai as genai

app = Flask(__name__)

# EasyOCR Reader
reader = easyocr.Reader(['en'])
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

# Tesseract Path
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


@app.route("/", methods=["GET", "POST"])
def home():

    extracted_text = ""
    summary = ""
    text_file_path = "extracted_text.txt"

    if request.method == "POST":

        file = request.files["image"]

        if file:

            filepath = os.path.join(
                app.config["UPLOAD_FOLDER"],
                file.filename
            )

            file.save(filepath)

            print("File saved")

            ocr_type = request.form.get("ocr_type")

            # --------------------------
            # PDF PROCESSING
            # --------------------------
            if filepath.lower().endswith(".pdf"):

                pdf = fitz.open(filepath)

                extracted_text = ""
                text_file_path = "extracted_text.txt"

                for page_num in range(len(pdf)):

                    page = pdf.load_page(page_num)

                    pix = page.get_pixmap()

                    image_path = os.path.join(
                        app.config["UPLOAD_FOLDER"],
                        f"page_{page_num}.png"
                    )

                    pix.save(image_path)

                    if ocr_type == "handwritten":
                          image = Image.open(filepath)
                          # Convert to grayscale
                          image = image.convert("L")
                          # Increase contrast
                          enhancer = ImageEnhance.Contrast(image)
                          image = enhancer.enhance(2)
                          # Save processed image
                          image.save(filepath)
                          result = reader.readtext(
                                filepath,
                                paragraph=True,
                                detail=0
                            )
                          extracted_text = "\n".join(result)

                    else:

                        image = Image.open(image_path)

                        page_text = pytesseract.image_to_string(image)

                    extracted_text += (
                        f"\n\n----- PAGE {page_num + 1} -----\n\n"
                        + page_text
                    )

            # --------------------------
            # IMAGE PROCESSING
            # --------------------------
            else:

                image = Image.open(filepath)

                if ocr_type == "handwritten":

                    result = reader.readtext(filepath)

                    extracted_text = "\n".join(
                        [item[1] for item in result]
                    )

                else:

                    extracted_text = pytesseract.image_to_string(image)

            print("OCR completed!")
    with open(text_file_path, "w", encoding="utf-8") as f:
        f.write(extracted_text)

    word_count = len(extracted_text.split())
    char_count = len(extracted_text)
    if extracted_text:
        response = model.generate_content(
            f"Summarize the following text in 5 bullet points:\n\n{extracted_text}"
        )
        summary = response.text
    return render_template(
        "index.html",
        text=extracted_text,
        summary=summary,
        word_count=word_count,
        char_count=char_count
    )

@app.route("/download")
def download_file():

    return send_file(
        "extracted_text.txt",
        as_attachment=True
    )
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)