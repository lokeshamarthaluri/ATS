import os

from dotenv import load_dotenv
from flask import Flask, request, jsonify, render_template
import PyPDF2
from google import genai

load_dotenv()

app = Flask(__name__)

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "").strip()
client = genai.Client(api_key=GEMINI_API_KEY) if GEMINI_API_KEY else None


def extract_text_from_pdf(pdf_path):
    """Extract readable text from a PDF file."""
    extracted_text = ""
    with open(pdf_path, "rb") as file:
        reader = PyPDF2.PdfReader(file)
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                extracted_text += page_text
    return extracted_text


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    if client is None:
        return jsonify({
            "error": "Gemini API key is not configured. Add GEMINI_API_KEY to your local .env file."
        }), 503

    payload = request.get_json(silent=True) or {}
    prompt = payload.get("message", "")

    if not isinstance(prompt, str) or not prompt.strip():
        return jsonify({"error": "A non-empty 'message' is required."}), 400

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )
        return jsonify({"reply": response.text or ""})
    except Exception:
        app.logger.exception("Gemini request failed")
        return jsonify({"error": "The AI request failed. Check the server logs and API configuration."}), 502


if __name__ == "__main__":
    app.run(port=8080, debug=True)
