@echo off
cd /d "%~dp0"
set "PYTHON_EXEC="
for /f "usebackq delims=" %%A in (`where python 2^>nul`) do (
    if /I "%%~dpA"=="%LocalAppData%\Microsoft\WindowsApps\" (
        rem skip Windows Store alias
    ) else (
        set "PYTHON_EXEC=%%A"
        goto :found
    )
)

:found
if defined PYTHON_EXEC (
    "%PYTHON_EXEC%" intraday_calculator.py
) else (
    echo No Python interpreter found outside the WindowsApps alias.
    echo Install Python from python.org or disable the Python app execution alias.
)
pause