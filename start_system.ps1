# Student Performance & Placement Prediction System - SIET AIML
Write-Host "===============================================================================" -ForegroundColor Cyan
Write-Host "  STUDENT PERFORMANCE & PLACEMENT PREDICTION SYSTEM USING MACHINE LEARNING" -ForegroundColor White
Write-Host "  Shridevi Institute of Engineering and Technology, Tumkur" -ForegroundColor Yellow
Write-Host "  Department of Artificial Intelligence and Machine Learning [AY 2026-2027]" -ForegroundColor Yellow
Write-Host "===============================================================================" -ForegroundColor Cyan

Set-Location $PSScriptRoot

Write-Host "`n[1/3] Verifying Python & Environment dependencies..." -ForegroundColor Green
python -c "import flask, sklearn, pandas, numpy, joblib; print('All core libraries verified!')"

Write-Host "`n[2/3] Checking SQLite database and ML model artifacts..." -ForegroundColor Green
python backend\database\db.py
if (-not (Test-Path "models\placement_rf_model.pkl")) {
    Write-Host "[INFO] Training Random Forest model on dataset..." -ForegroundColor Yellow
    python backend\generate_dataset_and_train.py
}

Write-Host "`n[3/3] Launching Flask REST API & Web Application on http://127.0.0.1:5000 ..." -ForegroundColor Cyan
Write-Host "APPLICATION ONLINE: Open http://127.0.0.1:5000 in your browser." -ForegroundColor Green
Write-Host "Press Ctrl+C to terminate the server.`n" -ForegroundColor DarkGray

python backend\app.py
