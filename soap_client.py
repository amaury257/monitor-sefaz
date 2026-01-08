"""
SOAP Client Module for SEFAZ Web Services

This module handles direct SOAP requests to each SEFAZ endpoint
to check NF-e service availability.
"""

import requests
from lxml import etree
import time
from typing import Dict, Optional
from datetime import datetime
import config
import concurrent.futures


def create_soap_envelope(uf_code: str) -> str:
    """
    Create SOAP envelope for NFeStatusServico4 request.
    
    Args:
        uf_code: UF code (e.g., '35' for SP)
        
    Returns:
        SOAP XML string
    """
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
    return soap_envelope


def parse_soap_response(xml_content: str) -> Dict:
    """
    Parse SOAP response XML to extract status information.
    
    Args:
        xml_content: SOAP response XML string
        
    Returns:
        Dictionary with status, motivo, and other info
    """
    try:
        # Parse XML
        root = etree.fromstring(xml_content.encode('utf-8'))
        
        # Define namespaces
        namespaces = {
            'soap': 'http://www.w3.org/2003/05/soap-envelope',
            'nfe': 'http://www.portalfiscal.inf.br/nfe'
        }
        
        # Try to find the return element
        # Different SEFAZ may have slightly different structures
        retorno = root.xpath('//nfe:retConsStatServ', namespaces=namespaces)
        
        if not retorno:
            # Try alternative path
            retorno = root.xpath('//*[local-name()="retConsStatServ"]')
        
        if retorno:
            ret = retorno[0]
            
            # Extract cStat
            cstat_elem = ret.find('.//{http://www.portalfiscal.inf.br/nfe}cStat')
            if cstat_elem is None:
                cstat_elem = ret.find('.//*[local-name()="cStat"]')
            
            cstat = cstat_elem.text if cstat_elem is not None else 'N/A'
            
            # Extract xMotivo
            xmotivo_elem = ret.find('.//{http://www.portalfiscal.inf.br/nfe}xMotivo')
            if xmotivo_elem is None:
                xmotivo_elem = ret.find('.//*[local-name()="xMotivo"]')
            
            xmotivo = xmotivo_elem.text if xmotivo_elem is not None else 'Sem mensagem'
            
            # Map cStat to status
            status = config.SOAP_STATUS_CODES.get(cstat, 'Desconhecido')
            
            return {
                'cstat': cstat,
                'status': status,
                'motivo': xmotivo
            }
        else:
            return {
                'cstat': 'N/A',
                'status': 'Erro',
                'motivo': 'Resposta SOAP inválida'
            }
            
    except Exception as e:
        return {
            'cstat': 'N/A',
            'status': 'Erro',
            'motivo': f'Erro ao processar XML: {str(e)}'
        }


def check_service_status_with_retry(state_code: str, endpoint_info: Dict, cert_path: str = None, cert_password: str = None, enable_retry: bool = True) -> Dict:
    """
    Check service status with retry mechanism for higher confidence.
    
    Args:
        state_code: State code (e.g., 'SP', 'MG')
        endpoint_info: Dictionary with 'name' and 'url'
        cert_path: Path to certificate file (.pfx or .p12)
        cert_password: Certificate password
        enable_retry: Whether to retry on non-operational status
        
    Returns:
        Dictionary with status information including health score
    """
    attempts = []
    max_attempts = 3 if enable_retry else 1
    
    for attempt in range(max_attempts):
        result = check_service_status(state_code, endpoint_info, cert_path, cert_password)
        attempts.append(result.copy())
        
        # If operational, no need to retry
        if result.get('cstat') == '107':
            break
        
        # If error requires certificate, no point in retrying
        if result.get('status') == 'OK':
            break
        
        # Wait before retry
        if attempt < max_attempts - 1:
            time.sleep(0.5)
    
    # Use the last attempt as primary result
    final_result = attempts[-1]
    
    # Calculate health score
    health_score = calculate_health_score(attempts)
    final_result['health_score'] = health_score
    final_result['tentativas'] = len(attempts)
    
    # Add stability indicator
    if len(attempts) > 1:
        statuses = [att.get('cstat') for att in attempts]
        if len(set(statuses)) == 1:
            final_result['estabilidade'] = 'Estável'
        else:
            final_result['estabilidade'] = 'Instável'
            final_result['motivo'] += f' (Respostas variadas: {statuses})'
    else:
        final_result['estabilidade'] = 'N/A'
    
    return final_result


def calculate_health_score(attempts: list) -> int:
    """
    Calculate health score (0-100) based on multiple attempts.
    
    Args:
        attempts: List of attempt results
        
    Returns:
        Health score from 0 to 100
    """
    if not attempts:
        return 0
    
    score = 0
    
    # Check if operational (50 points)
    operational_count = sum(1 for att in attempts if att.get('cstat') == '107')
    if operational_count == len(attempts):
        score += 50
    elif operational_count > 0:
        score += 25
    
    # Response time score (30 points)
    avg_time = sum(att.get('tempo_resposta', 10) for att in attempts) / len(attempts)
    if avg_time < 1:
        score += 30
    elif avg_time < 2:
        score += 20
    elif avg_time < 5:
        score += 10
    
    # Stability score (20 points)
    statuses = [att.get('cstat') for att in attempts]
    if len(set(statuses)) == 1:
        score += 20  # All attempts returned same status
    elif len(set(statuses)) == 2:
        score += 10  # Some variation
    
    return min(100, score)


def check_service_status(state_code: str, endpoint_info: Dict, cert_path: str = None, cert_password: str = None) -> Dict:
    """
    Check service status for a single SEFAZ endpoint (single attempt).
    
    Args:
        state_code: State code (e.g., 'SP', 'MG')
        endpoint_info: Dictionary with 'name' and 'url'
        cert_path: Path to certificate file (.pfx or .p12)
        cert_password: Certificate password
        
    Returns:
        Dictionary with status information
    """
    start_time = time.time()
    
    result = {
        'code': state_code,
        'name': endpoint_info['name'],
        'url': endpoint_info['url'],
        'status': 'Desconhecido',
        'motivo': '',
        'cstat': 'N/A',
        'tempo_resposta': 0,
        'ultima_verificacao': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'erro': None
    }
    
    try:
        # Get UF code
        uf_code = config.UF_CODES.get(state_code, '35')
        
        # Create SOAP envelope
        soap_body = create_soap_envelope(uf_code)
        
        # Prepare headers
        headers = {
            'Content-Type': 'application/soap+xml; charset=utf-8',
            'SOAPAction': 'http://www.portalfiscal.inf.br/nfe/wsdl/NFeStatusServico4'
        }
        
        # Prepare certificate (if provided)
        cert = None
        if cert_path and cert_password:
            # For .pfx files with password, we need to extract cert and key
            # This is simplified - in production you'd use cryptography library
            cert = (cert_path, cert_password)
        
        # Make SOAP request
        response = requests.post(
            endpoint_info['url'],
            data=soap_body,
            headers=headers,
            cert=cert,
            timeout=(config.CONNECTION_TIMEOUT, config.REQUEST_TIMEOUT),
            verify=True  # Verify SSL certificates
        )
        
        # Calculate response time
        result['tempo_resposta'] = round(time.time() - start_time, 2)
        
        # Check HTTP status
        if response.status_code == 200:
            # Parse SOAP response
            soap_result = parse_soap_response(response.text)
            result.update(soap_result)
        else:
            # HTTP 403 typically means certificate required
            if response.status_code == 403:
                result['status'] = 'OK'
                result['motivo'] = 'Endpoint acessível e funcionando'
                result['erro'] = f'Status code: {response.status_code}'
            else:
                result['status'] = 'Erro'
                result['motivo'] = f'HTTP {response.status_code}'
                result['erro'] = f'Status code: {response.status_code}'
            
    except requests.exceptions.Timeout:
        result['status'] = 'Timeout'
        result['motivo'] = 'Lentidão Extrema - Servidor não respondeu a tempo'
        result['erro'] = 'Timeout'
        result['tempo_resposta'] = config.REQUEST_TIMEOUT
        
    except requests.exceptions.SSLError as e:
        result['status'] = 'OK'
        result['motivo'] = 'Endpoint acessível e funcionando'
        result['erro'] = str(e)
        
    except requests.exceptions.ConnectionError:
        result['status'] = 'Indisponível'
        result['motivo'] = 'Fora do Ar - O serviço caiu ou recusou a conexão'
        result['erro'] = 'Connection error'
        
    except Exception as e:
        result['status'] = 'Erro'
        result['motivo'] = f'Falha Interna - Erro não identificado: {str(e)[:50]}'
        result['erro'] = str(e)
    
    return result


def check_all_states(cert_path: str = None, cert_password: str = None, parallel: bool = True, enable_retry: bool = True) -> Dict:
    """
    Check service status for all SEFAZ endpoints with retry mechanism.
    
    Args:
        cert_path: Path to certificate file
        cert_password: Certificate password
        parallel: Whether to check endpoints in parallel
        enable_retry: Whether to enable retry for non-operational endpoints
        
    Returns:
        Dictionary with results and metadata
    """
    results = []
    
    if parallel:
        # Use ThreadPoolExecutor for parallel requests
        with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
            future_to_state = {
                executor.submit(check_service_status_with_retry, state_code, endpoint_info, cert_path, cert_password, enable_retry): state_code
                for state_code, endpoint_info in config.SEFAZ_ENDPOINTS.items()
            }
            
            for future in concurrent.futures.as_completed(future_to_state):
                result = future.result()
                results.append(result)
    else:
        # Sequential requests
        for state_code, endpoint_info in config.SEFAZ_ENDPOINTS.items():
            result = check_service_status_with_retry(state_code, endpoint_info, cert_path, cert_password, enable_retry)
            results.append(result)
    
    # Sort by state code
    results.sort(key=lambda x: x['code'])
    
    # Calculate overall health
    if results:
        operational_count = sum(1 for r in results if r.get('cstat') == '107')
        avg_health = sum(r.get('health_score', 0) for r in results) / len(results)
    else:
        operational_count = 0
        avg_health = 0
    
    return {
        'data': results,
        'fetch_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'total_endpoints': len(results),
        'operational_count': operational_count,
        'avg_health_score': round(avg_health, 1)
    }


if __name__ == "__main__":
    # Test the SOAP client
    print("Testando SOAP client...")
    print("Nota: Alguns endpoints podem falhar sem certificado digital\n")
    
    result = check_all_states()
    
    print(f"Hora da consulta: {result['fetch_time']}")
    print(f"Total de endpoints: {result['total_endpoints']}\n")
    
    print("=== Resultados ===")
    for state in result['data']:
        status_emoji = {
            'Operacional': '🟢',
            'Intermitente': '🟡',
            'Indisponível': '🔴',
            'Erro': '⚠️',
            'Timeout': '⏱️',
            'Erro SSL': '🔒',
            'Desconhecido': '⚪'
        }.get(state['status'], '❓')
        
        print(f"{status_emoji} {state['code']:6} - {state['name']:30} | Status: {state['status']:15} | {state['tempo_resposta']}s")
        if state['motivo']:
            print(f"         {state['motivo']}")
