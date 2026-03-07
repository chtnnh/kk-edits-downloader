@echo off

echo Installing dependencies...
python -m venv .venv
call .venv\Scripts\activate.bat
pip install -r requirements.txt

echo Running script...
python main.py

echo Done!
pause
