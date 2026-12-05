# ATS — Applicant Tracking System Prototype

A small Flask prototype exploring a chat-based workflow for resume-related tasks. The current implementation serves a web page, exposes a JSON chat endpoint backed by the Google Gemini API, and includes a helper for extracting text from PDF files.

> **Current scope:** This repository is an early-stage prototype, not a complete applicant tracking platform. The current backend does not yet implement end-to-end resume parsing, candidate ranking, job matching, or recruiter management.

## Current implementation

- Flask application with a home page.
- `POST /chat` endpoint that sends a user message to the configured Gemini model and returns the response as JSON.
- PDF text extraction helper built with PyPDF2.
- Environment-based Gemini API configuration. The key is read from a local `.env` file and is not stored in source code.

## Technology

Python · Flask · PyPDF2 · Google Gen AI SDK · python-dotenv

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

3. Install dependencies:

   ```bash
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

4. Create your local environment file:

   **Windows (PowerShell):**

   ```powershell
   Copy-Item .env.example .env
   ```

   **macOS / Linux:**

   ```bash
   cp .env.example .env
   ```

   Add your Google AI Studio key to `.env`:

   ```dotenv
   GEMINI_API_KEY=your_google_ai_studio_api_key
   ```

   Never commit `.env` or publish the API key.

5. Start the application:

   ```bash
   python main.py
   ```

   Open [http://127.0.0.1:8080](http://127.0.0.1:8080).

## API

### `POST /chat`

Request body:

```json
{
  "message": "Your prompt here"
}
```

Successful response:

```json
{
  "reply": "Model response"
}
```

The endpoint returns a clear error if the API key is missing or the request cannot be completed.

## Planned improvements

- Build a complete PDF upload and resume parsing flow.
- Add job-description matching and explainable candidate scoring.
- Add validation, automated tests, and persistent candidate records.
- Add recruiter-facing candidate and application management.

## License

See [LICENSE](LICENSE).
