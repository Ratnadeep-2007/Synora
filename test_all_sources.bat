@echo off
setlocal
cd /d "%~dp0"
if not defined SYNORA_TEST_FILES_ROOT set "SYNORA_TEST_FILES_ROOT=%~dp0"
set "SYNORA_TEST_PYTHON=%LOCALAPPDATA%\hermes\hermes-agent\venv\Scripts\python.exe"
if not exist "%SYNORA_TEST_PYTHON%" set "SYNORA_TEST_PYTHON=%~dp0.venv\Scripts\python.exe"
if not exist "%SYNORA_TEST_PYTHON%" (
  echo Python environment not found. Install backend dependencies in .venv first.
  pause
  exit /b 1
)
echo Synora fixed-source pipeline test
echo Replaces ONLY the project owned by this test. Other projects are preserved.
"%SYNORA_TEST_PYTHON%" "%~dp0scripts\test_all_sources.py" %*
set "SYNORA_TEST_EXIT=%errorlevel%"
echo.
echo Report: %SYNORA_TEST_FILES_ROOT%\artifacts\fixed_sources_test\latest\REPORT.md
if not "%SYNORA_TEST_EXIT%"=="0" echo Some stages failed. See REPORT.md and run.log.
if /i not "%~1"=="--no-open" pause
exit /b %SYNORA_TEST_EXIT%
