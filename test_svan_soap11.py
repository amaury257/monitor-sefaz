"""
Test SVAN with SOAP 1.1 envelope instead of 1.2
"""

import requests
from lxml import etree

svan_url = 'https://www.sefazvirtual.fazenda.gov.br/NFeStatusServico4/NFeStatusServico4.asmx'

# SOAP 1.1 envelope (different namespace)
soap_11_envelope = '''<?xml version="1.0" encoding="UTF-8"?>
<soap:Envelope xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:xsd="http://www.w3.org/2001/XMLSchema">
    <soap:Body>
        <nfeDadosMsg xmlns="http://www.portalfiscal.inf.br/nfe/wsdl/NFeStatusServico4">
            <consStatServ xmlns="http://www.portalfiscal.inf.br/nfe" versao="4.00">
                <tpAmb>1</tpAmb>
                <cUF>91</cUF>
                <xServ>STATUS</xServ>
            </consStatServ>
        </nfeDadosMsg>
    </soap:Body>
</soap:Envelope>'''

print("Testing SVAN with SOAP 1.1...")
print(f"URL: {svan_url}\n")

# SOAP 1.1 headers
headers = {
    'Content-Type': 'text/xml; charset=utf-8',
    'SOAPAction': '"http://www.portalfiscal.inf.br/nfe/wsdl/NFeStatusServico4/nfeStatusServicoNF"'
}

try:
    response = requests.post(
        svan_url,
        data=soap_11_envelope,
        headers=headers,
        timeout=10,
        verify=True
    )
    
    print(f"Status Code: {response.status_code}")
    print(f"Response Content-Type: {response.headers.get('Content-Type')}")
    print(f"\nResponse Body:")
    print(response.text)
    
except Exception as e:
    print(f"Error: {e}")
