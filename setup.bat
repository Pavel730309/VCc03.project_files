@echo off
echo ========================================
echo Настройка виртуального окружения CrewAI
echo ========================================

echo Создание виртуального окружения...
python -m venv venv

echo Активация виртуального окружения...
call venv\Scripts\activate.bat

echo Установка зависимостей...
pip install -r requirements.txt
pip install crewai-tools

echo.
echo ========================================
echo Настройка завершена!
echo ========================================
echo.
echo Для активации виртуального окружения выполните:
echo   venv\Scripts\activate.bat
echo.
echo Для запуска демонстрации:
echo   python demo_crew.py --query "сканер штрих-кодов C70 2D купить"
echo.
pause
