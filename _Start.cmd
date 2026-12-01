@echo off
setlocal
cd /d "%~dp0"
for %%V in (314 313 312 311 310) do if exist "%LOCALAPPDATA%\Programs\Python\Python%%V\pythonw.exe" (
 start "" "%LOCALAPPDATA%\Programs\Python\Python%%V\pythonw.exe" "%~dp0ViberExport.pyw"
 exit /b 0
)
where pyw.exe >nul 2>nul && (start "" pyw.exe -3 "%~dp0ViberExport.pyw" & exit /b 0)
where pythonw.exe >nul 2>nul && (start "" pythonw.exe "%~dp0ViberExport.pyw" & exit /b 0)
echo Python nije pronadjen. Instalirajte Python sa python.org.
pause
