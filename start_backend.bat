@echo off
cd backend
call venv\Scripts\activate
echo Starting backend server with Uvicorn...
set TOGETHER_API_KEY=tgp_v1_pMCB-qUW938Aww7f-PUcrwi_u_qzgxmDBlfSCaCbwrw
python -m uvicorn asgi_app:asgi_app --host 0.0.0.0 --port 5000 --reload
pause
