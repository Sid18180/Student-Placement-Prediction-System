@echo off
title Student Performance & Placement Prediction System - SIET AIML
echo ===============================================================================
echo   STUDENT PERFORMANCE & PLACEMENT PREDICTION SYSTEM USING MACHINE LEARNING
echo   Shridevi Institute of Engineering and Technology, Tumkur
echo   Department of Artificial Intelligence and Machine Learning [AY 2026-2027]
echo ===============================================================================
echo.
cd /d "%~dp0"

echo [1/3] Verifying Python & Environment dependencies...
python -c "import flask, sklearn, pandas, numpy, joblib; print('All core libraries verified!')"
if %errorlevel% neq 0 (
    echo [ERROR] Required libraries missing. Installing requirements...
    pip install -r requirements.txt
)

echo [2/3] Checking SQLite database and ML model artifacts...
python backend\database\db.py
if not exist "models\placement_rf_model.pkl" (
    echo [INFO] Training Random Forest model on dataset...
    python backend\generate_dataset_and_train.py
)

echo [3/3] Launching Flask REST API & Web Application on http://127.0.0.1:5000 ...
echo.
echo ===============================================================================
echo   APPLICATION ONLINE:
echo   Open your browser and navigate to: http://127.0.0.1:5000
echo   Press Ctrl+C to terminate the server.
echo ===============================================================================
echo.
python backend\app.py

pause
