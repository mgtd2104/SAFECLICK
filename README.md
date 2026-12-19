# SafeClick

A clean glassmorphism cybersecurity assistant for checking suspicious messages and URLs. The frontend is plain HTML/CSS/JavaScript and the backend is FastAPI. NVIDIA NIM is an optional AI interpretation layer; local rules provide supporting evidence and a score safety floor.

## What it does

- Starts on a simple chatbot-style screen.
- Analyses a pasted message, a URL, or both.
- Shows the complete report together: risk score, score explanation, signal graph, detected evidence, flagged keywords and recommendations.
- Adds subtle hover lift, glow and border reactions to glass panels.
- Uses NVIDIA NIM only when the user opts in through the checkbox.
- Keeps scan history in the browser only if enabled by the browser's local storage implementation (the current streamlined interface does not upload scan history).
- Inspects URL structure locally; it does not open submitted links.

## Run locally — one command

**Windows PowerShell:**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

Open `.env` and paste your NVIDIA NIM key into `NVIDIA_NIM_API_KEY`. Keep the key private and never put it in frontend JavaScript.

Then start the whole app with:

```powershell
python run.py
```

Open the URL printed by the server in your browser (default `http://127.0.0.1:8000`). The frontend and API are served from the same origin, so there is no separate frontend server and no frontend localhost URL to configure. Change `PORT` in `.env` if the default port is occupied.

If PowerShell blocks activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\.venv\Scripts\Activate.ps1
```

## NVIDIA NIM configuration

The `.env.example` file contains these settings:

| Variable | Purpose |
|---|---|
| `ENABLE_LLM` | Enable or disable the AI client |
| `LLM_BASE_URL` | NVIDIA NIM OpenAI-compatible endpoint |
| `LLM_MODEL` | Model ID enabled in your NVIDIA NIM account |
| `NVIDIA_NIM_API_KEY` | Your private API key; backend only |
| `LLM_TIMEOUT_SECONDS` | API timeout |
| `PORT` | Local server port |

The scan consent checkbox is unchecked by default. If the user checks it, the submitted text and URL are sent to NVIDIA NIM. Do not submit passwords, OTPs, payment credentials or other sensitive information. Confirm the current provider data-handling terms before using real user data.

For local testing without a key, set `ENABLE_LLM=false` in `.env`. Local rule-based analysis will still work.

## Project structure

```text
SafeClick/
├── frontend/                 # Chat interface, styles and browser logic
├── backend/app/               # FastAPI, schemas, rules and analysis services
├── run.py                     # One-command local startup
├── api/index.py               # Vercel Python entry point
├── tests/                     # Backend regression/security tests
├── .env.example               # Safe template; copy to .env
├── requirements.txt
└── vercel.json
```

## API

`POST /api/analyze` accepts:

```json
{
  "text": "Your account will be blocked. Verify now.",
  "url": "https://example.test/verify",
  "options": { "use_ai": true }
}
```

`GET /api/health` reports API availability and whether NIM is configured. It never returns the API key.

## Deployment

The project retains the Vercel Python entry point and static frontend configuration. For deployment, add the backend environment variables in the hosting provider's server-side environment settings. Never use a public/client-side environment variable for the NVIDIA key. Verify the Python runtime and function limits in your Vercel project; if needed, deploy FastAPI separately and set `SAFECLICK_API_BASE_URL` in `frontend/config.js` to the HTTPS backend origin. CORS must then allow the exact frontend origin.
