Write-Host "========================================" -ForegroundColor Green
Write-Host "Настройка виртуального окружения CrewAI" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green

Write-Host "Создание виртуального окружения..." -ForegroundColor Yellow
python -m venv venv

Write-Host "Активация виртуального окружения..." -ForegroundColor Yellow
& "venv\Scripts\Activate.ps1"

Write-Host "Установка зависимостей..." -ForegroundColor Yellow
pip install -r requirements.txt
pip install crewai-tools

Write-Host ""
Write-Host "========================================" -ForegroundColor Green
Write-Host "Настройка завершена!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""
Write-Host "Для активации виртуального окружения выполните:" -ForegroundColor Cyan
Write-Host "  venv\Scripts\Activate.ps1" -ForegroundColor White
Write-Host ""
Write-Host "Для запуска демонстрации:" -ForegroundColor Cyan
Write-Host "  python demo_crew.py --query 'сканер штрих-кодов C70 2D купить'" -ForegroundColor White
Write-Host ""
Read-Host "Нажмите Enter для выхода"
