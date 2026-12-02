@echo off
chcp 65001 > nul
cd /d "%~dp0"
py -3 -m unittest discover -s tests -v
if errorlevel 1 goto done
py -3 collector.py --out data
:done
echo.
echo 執行結束。請檢查 data\latest.md 與 data\latest.json。
pause
