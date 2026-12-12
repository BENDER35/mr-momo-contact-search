@echo off
rem Lanzador Windows para Mr. Momo Contact Search Tool (delega en el .ps1 de esta carpeta)
setlocal
powershell -ExecutionPolicy Bypass -File "%~dp0mrmomo-contact-search.ps1" %*
exit /b %ERRORLEVEL%
