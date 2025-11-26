import requests
import json

BASE_URL = "http://localhost:5000"

def test_get_requests():
    """Testa requisições GET com diferentes formatos"""
    print("=== TESTANDO REQUISIÇÕES GET COM REQUESTS ===\n")
    
    # Teste 1: GET com JSON response
    print("1. GET com resposta JSON:")
    response = requests.get(
        f"{BASE_URL}/api/data/meu_path",
        params={"q": "meu_query_param"},
        headers={"X-Custom-Header": "meu_header_value"}
    )
    print(f"Status: {response.status_code}")
    print(f"Resposta: {json.dumps(response.json(), indent=2)}\n")
    
    # Teste 2: GET com texto response
    print("2. GET com resposta em texto:")
    response = requests.get(
        f"{BASE_URL}/api/data/outro_path",
        params={"q": "outro_query", "format": "text"},
        headers={"X-Custom-Header": "outro_header"}
    )
    print(f"Status: {response.status_code}")
    print(f"Resposta: {response.text}\n")
    
    # Teste 3: GET com HTML response
    print("3. GET com resposta em HTML:")
    response = requests.get(
        f"{BASE_URL}/api/data/html_path",
        params={"q": "html_query", "format": "html"},
        headers={"X-Custom-Header": "html_header"}
    )
    print(f"Status: {response.status_code}")
    print(f"Resposta: {response.text[:200]}...\n")

def test_post_requests():
    """Testa requisições POST com diferentes conteúdos"""
    print("=== TESTANDO REQUISIÇÕES POST COM REQUESTS ===\n")
    
    # Teste 1: POST com JSON
    print("1. POST com JSON:")
    json_data = {
        "nome": "João Silva",
        "idade": 30,
        "cidade": "São Paulo"
    }
    response = requests.post(
        f"{BASE_URL}/api/data",
        json=json_data
    )
    print(f"Status: {response.status_code}")
    print(f"Resposta: {json.dumps(response.json(), indent=2)}\n")
    
    # Teste 2: POST com formulário
    print("2. POST com formulário:")
    form_data = {
        "nome": "Maria Santos",
        "email": "maria@email.com",
        "telefone": "11999999999"
    }
    response = requests.post(
        f"{BASE_URL}/api/data",
        data=form_data
    )
    print(f"Status: {response.status_code}")
    print(f"Resposta: {json.dumps(response.json(), indent=2)}\n")
    
    # Teste 3: POST com texto response
    print("3. POST com resposta em texto:")
    response = requests.post(
        f"{BASE_URL}/api/data?format=text",
        json={"teste": "dados"},
        headers={"Content-Type": "application/json"}
    )
    print(f"Status: {response.status_code}")
    print(f"Resposta: {response.text}\n")

if __name__ == "__main__":
    test_get_requests()
    test_post_requests()