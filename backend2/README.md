# backend2 FastAPI Demo

## Run locally (Windows / PowerShell)

From project root (`D:\pythonProject\momentumlp`):

```powershell
# (optional) activate the venv if not already
.\venv\Scripts\Activate.ps1

# install deps for backend2 (if needed)
pip install -r backend2/requirements.txt

# start FastAPI (port 8001 to avoid Django dev server on 8000)
uvicorn app.main:app --reload --port 8001 --app-dir backend2
```

## Test

```powershell
curl -X POST "http://127.0.0.1:8001/api/chat" ^
  -H "Content-Type: application/json" ^
  -d "{\"name\": \"book\", \"price\": 9.9}"
```

Expected response:

```json
{"name": "book", "price": 9.9}
```

Health check:

```powershell
curl http://127.0.0.1:8001/health
```

This FastAPI app is separate from Django and can run concurrently.
