# Video Fetcher (Phase 1)

Minimal full-stack app to extract a direct video stream URL from a social media link and preview it in the browser.

## Backend (FastAPI)

1. Create and activate a virtual environment:
   ```bash
   cd backend
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the API:
   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

The API will be available at `http://localhost:8000`.

## Frontend (React + Vite)

1. Install dependencies:
   ```bash
   cd frontend
   npm install
   ```

2. Configure API base URL (optional):
   ```bash
   cp .env.example .env
   ```

3. Start the dev server:
   ```bash
   npm run dev
   ```

The UI will be available at `http://localhost:5173`.

## Example cURL

```bash
curl -X POST http://localhost:8000/fetch-video \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.example.com/video"}'
```
