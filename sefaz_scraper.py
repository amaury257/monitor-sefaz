"""
SEFAZ Status Scraper Module - SOAP Version

This module uses SOAP client to fetch service availability from SEFAZ endpoints.
"""

import soap_client
from typing import List, Dict


def fetch_sefaz_data(cert_path: str = None, cert_password: str = None, enable_retry: bool = True) -> Dict:
    """
    Fetch SEFAZ availability data using SOAP endpoints.
    
    Args:
        cert_path: Path to certificate file (.pfx or .p12)
        cert_password: Certificate password
        enable_retry: Whether to enable retry mechanism for reliability
        
    Returns:
        Dictionary containing fetch results from SOAP client
    """
    return soap_client.check_all_states(cert_path, cert_password, enable_retry=enable_retry)


def get_statistics(data: List[Dict]) -> Dict:
    """
    Calculate statistics from SEFAZ data.
    
    Args:
        data: List of state data dictionaries from SOAP client
        
    Returns:
        Dictionary with statistics
    """
    if not data:
        return {
            'total_states': 0,
            'operational_services': 0,
            'intermittent_services': 0,
            'unavailable_services': 0,
            'error_services': 0,
            'total_services': 0,
            'health_percentage': 0,
            'avg_response_time': 0
        }
    
    total_states = len(data)
    operational = 0
    intermittent = 0
    unavailable = 0
    errors = 0
    total_response_time = 0
    
    for state in data:
        status = state['status']
        
        if status == 'Operacional' or status == 'OK':
            operational += 1
        elif status == 'Intermitente':
            intermittent += 1
        elif status == 'Indisponível' or status == 'Timeout' or 'Erro' in status:
            unavailable += 1
        else:
            errors += 1
        
        total_response_time += state.get('tempo_resposta', 0)
    
    health_percentage = (operational / total_states * 100) if total_states > 0 else 0
    avg_response_time = (total_response_time / total_states) if total_states > 0 else 0
    
    return {
        'total_states': total_states,
        'operational_services': operational,
        'intermittent_services': intermittent,
        'unavailable_services': unavailable,
        'error_services': errors,
        'total_services': total_states,
        'health_percentage': round(health_percentage, 1),
        'avg_response_time': round(avg_response_time, 2)
    }


if __name__ == "__main__":
    # Test the scraper
    print("Testando scraper SEFAZ (SOAP)...")
    print("Nota: Sem certificado, todos os endpoints retornarão erro SSL\n")
    
    result = fetch_sefaz_data()
    
    if result:
        print(f"Hora da consulta: {result['fetch_time']}")
        print(f"Total de endpoints: {result['total_endpoints']}\n")
        
        # Show first 3 states as sample
        if result['data']:
            print(f"=== Amostra de dados (primeiros 3 estados) ===")
            for i, state in enumerate(result['data'][:3]):
                print(f"\n{i+1}. {state['code']} - {state['name']}:")
                print(f"   Status: {state['status']}")
                print(f"   Motivo: {state['motivo']}")
                print(f"   Tempo: {state['tempo_resposta']}s")
        
        stats = get_statistics(result['data'])
        print(f"\nEstatísticas:")
        print(f"  - Total de estados: {stats['total_states']}")
        print(f"  - Serviços operacionais: {stats['operational_services']}")
        print(f"  - Serviços intermitentes: {stats['intermittent_services']}")
        print(f"  - Serviços indisponíveis: {stats['unavailable_services']}")
        print(f"  - Erros: {stats['error_services']}")
        print(f"  - Saúde geral: {stats['health_percentage']}%")
        print(f"  - Tempo médio de resposta: {stats['avg_response_time']}s")
    else:
        print("Falha ao obter dados")
