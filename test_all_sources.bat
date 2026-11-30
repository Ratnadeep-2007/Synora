@echo off
setlocal
set "SYNORA_TEST_FILES_ROOT=%~dp0"
set "SYNORA_TEST_ROOT=%~dp0..\Synora"
if not exist "%SYNORA_TEST_ROOT%\test_all_sources.bat" (
  echo Could not find the supported Synora test launcher:
  echo %SYNORA_TEST_ROOT%\test_all_sources.bat
  pause
  exit /b 1
)
call "%SYNORA_TEST_ROOT%\test_all_sources.bat" %*
exit /b %errorlevel%
