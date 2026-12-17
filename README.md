# SmartScan OCR 🔍

An AI-powered Optical Character Recognition (OCR) web application that extracts text from printed and handwritten documents and generates intelligent summaries using Google Gemini AI.

## 📌 About the Project

SmartScan OCR is a web-based application developed using Python and Flask. It allows users to upload images and PDF documents, extract their text, and generate concise AI-powered summaries.

The application supports both printed and handwritten text recognition, making document digitisation easier and more efficient.

## ✨ Features

- **Printed Text Recognition:** Extracts printed text using Tesseract OCR.
- **Handwritten Text Recognition:** Uses EasyOCR to recognise handwritten content.
- **PDF Support:** Processes multi-page PDF documents using PyMuPDF.
- **Image Support:** Accepts PNG, JPG and JPEG files.
- **AI-Powered Summarisation:** Generates concise summaries using Google Gemini AI.
- **Text Download:** Download extracted text as a `.txt` file.
- **Copy to Clipboard:** Easily copy extracted text.
- **Word and Character Count:** Displays the number of words and characters extracted.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Flask | Web application framework |
| Tesseract OCR | Printed text recognition |
| EasyOCR | Handwritten text recognition |
| PyMuPDF | PDF processing |
| Google Gemini AI | Text summarisation |
| HTML | Frontend structure |
| CSS | User interface styling |
| JavaScript | Frontend interactions |

## 📂 Project Structure

```text
SmartScan-OCR/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
└── uploads/
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/anusha0924356/SmartScan-OCR.git
```

### 2. Navigate to the Project Directory

```bash
cd SmartScan-OCR
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Install Tesseract OCR

Download and install Tesseract OCR for Windows:

https://github.com/UB-Mannheim/tesseract/wiki

The application currently expects Tesseract at:

```text
C:\Program Files\Tesseract-OCR\tesseract.exe
```

If installed elsewhere, update the Tesseract path in `app.py`.

### 6. Configure the Gemini API Key

Obtain an API key from Google AI Studio:

https://aistudio.google.com/

Set the API key in PowerShell:

```powershell
$env:GEMINI_API_KEY="YOUR_API_KEY"
```

Keep your API key private. Do not commit it to GitHub.

### 7. Run the Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

## 🚀 How It Works

1. Open the SmartScan OCR web application.
2. Upload an image or PDF document.
3. Select the appropriate OCR mode: Printed or Handwritten.
4. The application extracts text from the uploaded document.
5. View the extracted text and word and character counts.
6. Generate an AI-powered summary.
7. Copy or download the extracted text.

## 🔮 Future Improvements

- Improved handwritten text recognition accuracy.
- Support for additional languages.
- Improved document processing and formatting.
- Enhanced error handling and user experience.

## 👩‍💻 Developer

**Anusha Patiyal**

Computer Science Student | Aspiring Software Developer

GitHub: https://github.com/anusha0924356

---

*SmartScan OCR — Making document digitisation smarter with AI.*