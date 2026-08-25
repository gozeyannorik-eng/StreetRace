@echo off
python -m pip install --upgrade pip
pip install -r requirements.txt
pip install pyinstaller
pyinstaller --onefile --windowed --name StreetRacer main.py
echo.
echo Done! The EXE is in the dist folder.
pause
