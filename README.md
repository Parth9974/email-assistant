# AI Email Assistant

An assistant that connects to Gmail, extracts deadlines, tasks, and meetings from email content, stores them as structured data, and syncs confirmed events to Google Calendar.

## Current Status

| Component | Status | Notes |
|---|---|---|
| FastAPI backend | ✅ Done | Core application structure |
| Uvicorn | ✅ Done | Development server |
| PostgreSQL | ✅ Done | Primary database |
| SQLAlchemy models | ✅ Done | User, Email, and Task models |
| Gmail OAuth | ✅ Done | Read-only Gmail access |
| Gmail API integration | ✅ Done | Email fetching and synchronization |
| User CRUD | ✅ Done | User management |
| Email CRUD | ✅ Done | Email storage and retrieval |
| Task CRUD | ✅ Done | Task management |
| Gemini extraction | 🟡 In progress | Structured task extraction implemented; Gmail integration in progress |
| Google Calendar sync | ⏳ Planned | User confirmation required |
| Local LLM (Ollama) | ⏳ Planned | Future privacy-focused migration |
| Dashboard/frontend | ⏳ Planned | Web dashboard |

## Architecture (current)

```text
Gmail
  ↓
Gmail API (OAuth, read-only)
  ↓
Email Fetching
  ↓
Email Preprocessing
  ↓
Gemini API
  ↓
Structured Task Extraction
  ↓
PostgreSQL
  ├── Users
  ├── Emails
  └── Tasks
  ↓
FastAPI
  ↓
Future: Google Calendar / Dashboard
```

## Extraction Engine

The current prototype uses the Gemini API for structured extraction of actionable tasks from emails.

The extraction pipeline uses Pydantic models and Gemini structured output to identify:

- Task title
- Description
- Deadline
- Priority
- Confidence score

The Gemini integration is currently an interim implementation. The planned final architecture will move extraction to a local LLM running through Ollama so that email content can remain on the user's machine.

## Tech Stack

- **Backend:** FastAPI, Uvicorn
- **Database:** PostgreSQL, SQLAlchemy
- **Authentication:** Google OAuth 2.0
- **Email Integration:** Gmail API
- **Current Extraction:** Gemini API (`google-genai`)
- **AI Output Validation:** Pydantic
- **Planned Extraction:** Local LLM via Ollama
- **Planned Date/Entity Extraction:** regex, `dateparser`, spaCy
- **Planned Calendar Integration:** Google Calendar API
- **Planned Frontend:** Web/PWA dashboard

## Setup

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd Email-Assistant
```

### 2. Create a virtual environment

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

macOS/Linux:

```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Copy `.env.example` to `.env` and fill in your local credentials.

### 5. Configure Google Cloud

Create your own Google Cloud project, enable the Gmail API, and configure OAuth credentials.

Keep `credentials.json` and `token.json` local. Do not commit them.

### 6. Configure Gemini

Create a Gemini API key and add it to `.env`.

### 7. Initialize the database

```bash
python create_db.py
```

### 8. Start the application

```bash
uvicorn app.main:app --reload
```

Open:

```text
http://127.0.0.1:8000/docs
```

## Privacy Notes

- Gmail access is read-only through the Gmail API.
- OAuth scopes are limited to the permissions required by the application.
- The current prototype processes email content through the Gemini API for task extraction.
- The current database schema stores email metadata and extracted information; raw email body storage is planned to be removed as part of the privacy-focused architecture.
- Google Calendar synchronization will require explicit user confirmation before creating events.
- API keys, OAuth credentials, and tokens are stored locally through environment variables or ignored credential files and are not committed to the repository.

## Roadmap

- [ ] Migrate extraction from Gemini API to a fully local LLM (Ollama, e.g. `gpt-oss-20b` or `Llama 3.1 8B`) so email content never leaves the machine running the app
- [ ] Remove raw email body storage from the database schema
- [ ] Add rule-based pre-pass (regex + `dateparser` + spaCy NER) to reduce LLM calls to only ambiguous cases
- [ ] Google Calendar sync with user confirmation step
- [ ] Audit log of every read/extraction/write action
- [ ] Docker Compose packaging for one-command self-hosted setup
- [ ] Web dashboard (PWA, works on mobile browsers)

## License

MIT
