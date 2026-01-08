@echo off
echo --- CONFIGURANDO GIT ---
git init
git branch -M main
git remote add origin https://github.com/amaury257/monitor-sefaz.git
echo.
echo --- BAIXANDO O QUE JÁ ESTÁ LÁ (SINCRONIZANDO) ---
git pull origin main --allow-unrelated-histories
echo.
echo --- PRONTO! AGORA SUA PASTA ESTÁ CONECTADA ---
pause
