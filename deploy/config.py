"""
Configuration file for SEFAZ Status Monitor - SOAP Endpoints
"""

# SEFAZ Endpoints (NFeStatusServico4)
SEFAZ_ENDPOINTS = {
    'AM': {
        'name': 'Amazonas',
        'url': 'https://nfe.sefaz.am.gov.br/services2/services/NfeStatusServico4'
    },
    'BA': {
        'name': 'Bahia',
        'url': 'https://nfe.sefaz.ba.gov.br/webservices/NFeStatusServico4/NFeStatusServico4.asmx'
    },
    'GO': {
        'name': 'Goiás',
        'url': 'https://nfe.sefaz.go.gov.br/nfe/services/NFeStatusServico4'
    },
    'MG': {
        'name': 'Minas Gerais',
        'url': 'https://nfe.fazenda.mg.gov.br/nfe2/services/NFeStatusServico4'
    },
    'MS': {
        'name': 'Mato Grosso do Sul',
        'url': 'https://nfe.sefaz.ms.gov.br/ws/NFeStatusServico4'
    },
    'MT': {
        'name': 'Mato Grosso',
        'url': 'https://nfe.sefaz.mt.gov.br/nfews/v2/services/NfeStatusServico4'
    },
    'PE': {
        'name': 'Pernambuco',
        'url': 'https://nfe.sefaz.pe.gov.br/nfe-service/services/NFeStatusServico4'
    },
    'PR': {
        'name': 'Paraná',
        'url': 'https://nfe.sefa.pr.gov.br/nfe/NFeStatusServico4'
    },
    'RS': {
        'name': 'Rio Grande do Sul',
        'url': 'https://nfe.sefazrs.rs.gov.br/ws/NfeStatusServico/NfeStatusServico4.asmx'
    },
    'SP': {
        'name': 'São Paulo',
        'url': 'https://nfe.fazenda.sp.gov.br/ws/nfestatusservico4.asmx'
    },
    'SVAN': {
        'name': 'SEFAZ Virtual Ambiente Nacional',
        'url': 'https://www.sefazvirtual.fazenda.gov.br/NFeStatusServico4/NFeStatusServico4.asmx'
    },
    'SVRS': {
        'name': 'SEFAZ Virtual Rio Grande do Sul',
        'url': 'https://nfe.svrs.rs.gov.br/ws/NfeStatusServico/NfeStatusServico4.asmx'
    }
}

# Certificate configuration (can be overridden via UI)
CERTIFICATE_PATH = ''  # Path to .pfx or .p12 file
CERTIFICATE_PASSWORD = ''  # Certificate password

# Request timeout settings (in seconds)
REQUEST_TIMEOUT = 10  # Timeout for SOAP requests
CONNECTION_TIMEOUT = 5  # Connection timeout

# Retry settings
MAX_RETRIES = 2
RETRY_DELAY = 1  # seconds between retries

# Auto-refresh interval (in seconds)
REFRESH_INTERVAL = 300  # 5 minutes

# SOAP status codes
SOAP_STATUS_CODES = {
    '107': 'Operacional',           # Serviço em operação
    '108': 'Intermitente',          # Serviço paralisado momentaneamente
    '109': 'Indisponível',          # Serviço paralisado sem previsão
}

# UF codes for SOAP requests
UF_CODES = {
    'AM': '13',
    'BA': '29',
    'GO': '52',
    'MG': '31',
    'MS': '50',
    'MT': '51',
    'PE': '26',
    'PR': '41',
    'RS': '43',
    'SP': '35',
    'SVAN': '91',  # Ambiente Nacional
    'SVRS': '43'   # Virtual RS
}
