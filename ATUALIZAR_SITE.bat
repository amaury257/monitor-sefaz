@echo off
echo --- ATUALIZANDO SITE NA NUVEM ---
git add .
git commit -m "Atualizacao via script"
git push origin main
echo.
echo --- SUCESSO! O STREAMLIT VAI ATUALIZAR EM 1 MINUTO ---
pause
