@echo off
setlocal
if "%~1"=="" (
    call gradlew.bat assembleDebug
) else (
    call gradlew.bat %*
)
exit /b %errorlevel%
