@echo off
where nlm >nul 2>&1
if %errorlevel%==0 (
  nlm login
) else if exist "%LOCALAPPDATA%\Python\pythoncore-3.14-64\Scripts\nlm.exe" (
  "%LOCALAPPDATA%\Python\pythoncore-3.14-64\Scripts\nlm.exe" login
) else (
  echo nlm CLI not found. Install it first with: pip install notebooklm-mcp-cli
)
pause
