"""
Debug script to test SVAN endpoint specifically
"""

import requests
from lxml import etree
import config

# Test SVAN endpoint
svan_url = config.SEFAZ_ENDPOINTS['SVAN']['url']
uf_code = config.UF_CODES['SVAN']

print(f"Testing SVAN endpoint: {svan_url}")
print(f"UF Code: {uf_code}\n")

# Create SOAP envelope
soap_envelope = f'''<?xml version="1.0" encoding="UTF-8"?>
<soap12:Envelope xmlns:soap12="http://www.w3.org/2003/05/soap-envelope" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:xsd="http://www.w3.org/2001/XMLSchema">
    <soap12:Body>
        <nfeDadosMsg xmlns="http://www.portalfiscal.inf.br/nfe/wsdl/NFeStatusServico4">
            <consStatServ xmlns="http://www.portalfiscal.inf.br/nfe" versao="4.00">
                <tpAmb>1</tpAmb>
                <cUF>{uf_code}</cUF>
                <xServ>STATUS</xServ>
            </consStatServ>
        </nfeDadosMsg>
    </soap12:Body>
</soap12:Envelope>'''

print("SOAP Envelope:")
print(soap_envelope)
print("\n" + "="*80 + "\n")

# Try different header combinations
header_variants = [
    {
        'name': 'SOAP 1.2 with SOAPAction',
        'headers': {
            'Content-Type': 'application/soap+xml; charset=utf-8',
            'SOAPAction': 'http://www.portalfiscal.inf.br/nfe/wsdl/NFeStatusServico4'
        }
    },
    {
        'name': 'SOAP 1.2 without SOAPAction',
        'headers': {
            'Content-Type': 'application/soap+xml; charset=utf-8'
        }
    },
    {
        'name': 'SOAP 1.1 format',
        'headers': {
            'Content-Type': 'text/xml; charset=utf-8',
            'SOAPAction': '"http://www.portalfiscal.inf.br/nfe/wsdl/NFeStatusServico4"'
        }
    }
]

for variant in header_variants:
    print(f"Trying: {variant['name']}")
    print(f"Headers: {variant['headers']}")
    
    try:
        response = requests.post(
            svan_url,
            data=soap_envelope,
            headers=variant['headers'],
            timeout=10,
            verify=True
        )
        
        print(f"Status Code: {response.status_code}")
        print(f"Response Headers: {dict(response.headers)}")
        print(f"Response Body (first 500 chars):")
        print(response.text[:500])
        
        if response.status_code == 200:
            print("\n✅ SUCCESS! This header combination works!")
            break
            
    except Exception as e:
        print(f"Error: {e}")
    
    print("\n" + "-"*80 + "\n")
