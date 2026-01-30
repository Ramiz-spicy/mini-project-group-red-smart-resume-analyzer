@echo off
echo Setting up backend...
cd backend

echo Creating virtual environment...
python -m venv venv

echo Activating virtual environment...
call venv\Scripts\activate

echo Installing dependencies...
pip install -r requirements.txt

echo.
echo Backend setup complete!
echo.
echo IMPORTANT: Set your Together API key:
echo   $env:TOGETHER_API_KEY='tgp_v1_pMCB-qUW938Aww7f-PUcrwi_u_qzgxmDBlfSCaCbwrw'
echo.
echo Then run: python app.py
echo.

pause
