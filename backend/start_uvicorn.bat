@echo off
cd backend
call venv\Scripts\activate
echo Starting backend server with Uvicorn (direct mode)...
uvicorn asgi_app:asgi_app --host 0.0.0.0 --port 5000 --reload
