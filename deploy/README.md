# Monitor SEFAZ - Sistema de Monitoramento

Sistema de monitoramento em tempo real dos serviços SEFAZ de todos os estados brasileiros.

## 🚀 Deploy

### Opção 1: Streamlit Cloud (GRÁTIS e Recomendado)

1. **Crie uma conta no GitHub** (se ainda não tiver)
2. **Crie um repositório novo** e faça upload dos arquivos desta pasta
3. **Acesse** [share.streamlit.io](https://share.streamlit.io)
4. **Conecte seu repositório GitHub**
5. **Deploy automático!**

### Opção 2: VPS/Cloud Server (Hostinger VPS)

Se você tem um **VPS na Hostinger**, siga estes passos:

```bash
# 1. Conecte ao VPS via SSH
ssh usuario@seu-vps.hostinger.com

# 2. Instale Python 3.9+ 
sudo apt update
sudo apt install python3 python3-pip

# 3. Clone ou faça upload dos arquivos
# ... 

# 4. Instale dependências
pip3 install -r requirements.txt

# 5. Execute a aplicação
streamlit run app.py --server.port 8501 --server.address 0.0.0.0
```

### Opção 3: Docker (Recomendado para VPS)

```bash
docker build -t monitor-sefaz .
docker run -p 8501:8501 monitor-sefaz
```

## 📋 Requisitos

- Python 3.8+
- Bibliotecas listadas em `requirements.txt`

## ⚠️ IMPORTANTE: Hospedagem Compartilhada

**A Hostinger compartilhada (padrão) NÃO suporta aplicações Python/Streamlit.**

Você precisa de:
- ✅ Streamlit Cloud (grátis)
- ✅ VPS Hostinger
- ✅ Cloud providers (AWS, Google Cloud, Azure)
- ❌ Hospedagem compartilhada Hostinger (PHP/HTML apenas)

## 🔧 Configuração

### Certificados (Opcional)

Se precisar configurar certificados para SEFAZ:
1. Acesse a aplicação
2. Use o menu lateral
3. Expanda "🔐 Configurar Certificado"
4. Insira o caminho e senha do certificado .pfx

## 📱 Acesso

Após o deploy, acesse a aplicação pelo URL fornecido pela plataforma escolhida.

## 🛠️ Suporte

Em caso de dúvidas, consulte a documentação:
- [Streamlit Cloud](https://docs.streamlit.io/streamlit-community-cloud)
- [Streamlit Docs](https://docs.streamlit.io)
