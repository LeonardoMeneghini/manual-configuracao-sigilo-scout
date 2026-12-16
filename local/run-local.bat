@echo off
rem Manual de configuracao e sigilo do Scout - versao local (Windows)
cd /d %~dp0
start http://localhost:8000
python server.py 8000
pause
