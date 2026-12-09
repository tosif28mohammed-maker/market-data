@echo off
chcp 65001 >nul
cd /d "%~dp0"
title AI Padhne Wala Robot (Ollama)
set PY=python
%PY% --version >nul 2>&1 || set PY=py
%PY% --version >nul 2>&1 || (echo Python nahi mila. YouTube robot wala Python chahiye. & pause & exit /b)
%PY% -c "import truststore" 2>nul || %PY% -m pip install --quiet --user truststore certifi
if exist "%LOCALAPPDATA%\Programs\Ollama\ollama.exe" set "PATH=%LOCALAPPDATA%\Programs\Ollama;%PATH%"
where ollama >nul 2>&1 || (
  echo.
  echo Ollama install nahi hai. Ye link kholiye, OllamaSetup.exe download karke install kijiye, phir ye file dobara chalaiye:
  echo https://ollama.com/download/windows
  start https://ollama.com/download/windows
  pause & exit /b
)
if not exist github_token.txt (
  echo.
  echo GitHub token chahiye ^(YouTube robot wale github_token.txt wala hi^). Paste karke Enter dabaiye:
  set /p TOK=Token:
  call echo %%TOK%%> github_token.txt
)
for /f %%M in ('%PY% -c "import local_reader as L; print(L.model_name())"') do set MODEL=%%M
echo AI model: %MODEL%  ^(pehli baar 2-5 GB download hoga - WiFi par chalaiye, mobile hotspot par nahi^)
ollama pull %MODEL%
if not exist "%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup\AI_Reader.bat" (
  echo @echo off> "%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup\AI_Reader.bat"
  echo start "AI Reader" /min "%~f0">> "%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup\AI_Reader.bat"
  echo PC restart hone par ye robot khud chalega ^(Startup mein jod diya^).
)
echo Robot chal raha hai. Window band mat kijiye ^(minimize theek hai^). Rokna ho to Ctrl+C.
%PY% local_reader.py --loop
pause
