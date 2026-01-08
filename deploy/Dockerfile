FROM python:3.9-slim

WORKDIR /app

# Copiar arquivos
COPY requirements.txt .
COPY app.py .
COPY sefaz_scraper.py .
COPY config.py .
COPY soap_client.py .
COPY brennand_logo_final.png .

# Instalar dependências
RUN pip install --no-cache-dir -r requirements.txt

# Expor porta
EXPOSE 8501

# Health check
HEALTHCHECK CMD curl --fail http://localhost:8501/_stcore/health

# Executar aplicação
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
