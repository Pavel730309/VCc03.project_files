Write-Host "========================================" -ForegroundColor Green
Write-Host "Запуск демонстрации CrewAI" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green

Write-Host "Активация виртуального окружения..." -ForegroundColor Yellow
& "venv\Scripts\Activate.ps1"

Write-Host "Запуск демонстрации..." -ForegroundColor Yellow
python demo_crew.py --query "сканер штрих-кодов C70 2D купить"

Write-Host ""
Write-Host "Демонстрация завершена!" -ForegroundColor Green
Read-Host "Нажмите Enter для выхода"
