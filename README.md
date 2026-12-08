# VidhAI Legal Summarization Tool

## Overview

The **VidhAI Legal Summarization Tool** is an AI-powered platform designed to simplify the summarization of complex legal documents. Built on the **Groq API** (default model `openai/gpt-oss-120b`, configurable), VidhAI generates custom, context-specific summaries to save time and enhance legal workflows.

## Features

- **Automated Summarization:** Process lengthy legal documents, including depositions, trial records, medical chronologies, and arbitration casebooks
- **Custom Summary Formats:** Choose tailored formats like Narrative Deposition, Trial Summary, or Medical Chronology
- **PDF Integration:** Upload documents in PDF format and download professionally formatted summaries
- **AI-Powered Summaries:** Nine structured summary types, with page citations
- **Unicode PDF Export:** Curly quotes, ₹ and other non-Latin characters export correctly
- **User-Friendly Interface:** Easy-to-use Streamlit-based app for streamlined document management

## Installation

Follow these steps to install and run the VidhAI tool locally:

### 1. Clone the Repository
```bash
git clone https://github.com/your-repository/VidhAI.git
cd VidhAI
```

### 2. Install Dependencies
Ensure Python 3.x is installed, then install the required dependencies:
```bash
pip install -r requirements.txt
```

### 3. Set Up Environment Variables
Copy `.env.example` to `.env` and add your API key:
```bash
cp .env.example .env
```
`GROQ_MODEL` selects the model. Groq retires models regularly, so if summaries fail with a "model not available" error, set it to a current model from the [Groq models page](https://console.groq.com/docs/models).

### 4. Run the Application
Launch the Streamlit application:
```bash
streamlit run app.py
```

### 5. Access the Application
Open your browser and navigate to `http://localhost:8501`

### Running Tests
```bash
pip install -r requirements-dev.txt
pytest
```

## Project Structure

```plaintext
VidhAI/
├── app.py                  # Streamlit UI (only file that imports Streamlit)
├── core/                   # Framework-independent logic, reusable by an API backend
│   ├── config.py           # Settings from environment variables / .env
│   ├── pdf_reader.py       # Text extraction and page previews (PyMuPDF)
│   ├── summary_types.py    # The 9 summary types and their heading templates
│   ├── summarizer.py       # Groq call, prompt building, error handling
│   └── pdf_export.py       # Markdown summary to Unicode PDF (fpdf2)
├── tests/                  # pytest suite (Groq calls are mocked)
├── assets/                 # Images and fonts (DejaVu Sans)
├── styles.py               # Custom CSS styling
├── requirements.txt
├── requirements-dev.txt
└── .env.example
```

## Key Technologies

- **Frontend:** Streamlit for creating the interactive web app
- **Backend:** Python, using the official Groq SDK
- **AI Models:** Any Groq chat model, set via `GROQ_MODEL` (default `openai/gpt-oss-120b`)
- **PDF Handling:** PyMuPDF for text extraction and fpdf2 for generating PDFs

## Usage

1. **Upload a Document:** Drag and drop a PDF legal document into the upload area
2. **Choose Summary Type:** Select from predefined options like Narrative Deposition or Trial Summary
3. **Generate Summary:** Click the appropriate button to process the document and generate a summary
4. **Download Summary:** Save the generated summary as a PDF file

## Future Enhancements

- Multi-lingual support for summarizing legal documents in multiple languages
- Predictive analytics for case outcomes based on legal document data
- Improved customization of summary formats for specialized use cases

## Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a new branch (`git checkout -b feature-branch`)
3. Commit your changes (`git commit -m 'Add a new feature'`)
4. Push to the branch (`git push origin feature-branch`)
5. Open a pull request

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

## Contact

For inquiries, reach out via:
- Email: thameemmulansaris@gmail.com
- GitHub: https://github.com/Thameem-Mul-Ansari
