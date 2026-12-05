# ATS — Applicant Tracking System Prototype

A small Flask prototype exploring a chat-based workflow for resume-related tasks. The current implementation serves a web page, exposes a JSON chat endpoint backed by the Google Gemini API, and includes a helper for extracting text from PDF files.

> **Current scope:** This repository is an early-stage prototype, not a complete applicant tracking platform. The current backend does not yet implement end-to-end resume parsing, candidate ranking, job matching, or recruiter management.

## Current implementation

- Flask application with a home page.
- `POST /chat` endpoint that sends a user message to the configured Gemini model and returns the response as JSON.
- PDF text extraction helper built with PyPDF2.
- HTML interface in `templates/index.html`.

## Technology

- Python
- Flask
- PyPDF2
- Google Gen AI SDK

## Run locally

1. Clone the repository:

   ```bash
   git clone https://github.com/lokeshamarthaluri/ATS.git
   cd ATS
   ```

2. Create and activate a virtual environment:

   **Windows (PowerShell):**

   ```powershell
   py -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

   **macOS / Linux:**

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install the project dependencies:

   The repository currently needs a dependency manifest. Install Flask, PyPDF2, and the Google Gen AI SDK in the environment before running the application:

   ```bash
   pip install Flask PyPDF2 google-genai
   ```

4. Configure a Google Gemini API key. The current source initializes the client with an empty key literal; set up environment-based configuration before using the Gemini endpoint. Do not commit API keys to source control.

5. Start the application:

   ```bash
   python main.py
   ```

   The application starts on [http://127.0.0.1:8080](http://127.0.0.1:8080).

## API

### `POST /chat`

Request body:

```json
{
  "message": "Your prompt here"
}
```

Response shape:

```json
{
  "reply": "Model response"
}
```

## Planned improvements

- Add environment-based API key loading and a safe configuration example.
- Build a complete PDF upload and resume parsing flow.
- Add job-description matching and explainable candidate scoring.
- Add validation, error handling, tests, and persistent candidate records.

## License

See [LICENSE](LICENSE).
