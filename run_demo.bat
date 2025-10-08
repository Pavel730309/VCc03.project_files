@echo off
echo ========================================
echo Запуск демонстрации CrewAI
echo ========================================

echo Активация виртуального окружения...
call venv\Scripts\activate.bat

echo Запуск демонстрации...
python demo_crew.py --query "сканер штрих-кодов C70 2D купить"

echo.
echo Демонстрация завершена!
pause
