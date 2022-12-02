rm -rf build/ dist/ main.spec pbrain-gomoku-ai.exe
@REM pip install -U pyinstaller
pyinstaller --onefile ./src/main.py
move .\dist\main.exe pbrain-gomoku-ai.exe