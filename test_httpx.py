import httpx
import asyncio
import json

BASE_URL = "http://localhost:5000"

async def test_get_httpx():
    """Testa requisições GET com HTTPX"""
    print("=== TESTANDO REQUISIÇÕES GET COM HTTPX ===\n")
    
    async with httpx.AsyncClient() as client:
        # Teste 1: GET padrão
        print("1. GET padrão:")
        response = await client.get(
            f"{BASE_URL}/api/data/httpx_path",
            params={"q": "httpx_query"},
            headers={"X-Custom-Header": "httpx_header"}
        )
        print(f"Status: {response.status_code}")
        print(f"Resposta: {json.dumps(response.json(), indent=2)}\n")
        
        # Teste 2: GET com diferentes formatos
        print("2. GET com diferentes formatos:")
        for format_type in ["json", "text", "html"]:
            response = await client.get(
                f"{BASE_URL}/api/data/teste_{format_type}",
                params={"q": f"query_{format_type}", "format": format_type},
                headers={"X-Custom-Header": f"header_{format_type}"}
            )
            print(f"Formato: {format_type}, Status: {response.status_code}")
            print(f"Conteúdo: {response.text[:100]}...\n")

async def test_post_httpx():
    """Testa requisições POST com HTTPX"""
    print("=== TESTANDO REQUISIÇÕES POST COM HTTPX ===\n")
    
    async with httpx.AsyncClient() as client:
        # Teste 1: POST com JSON
        print("1. POST com JSON:")
        json_data = {
            "framework": "HTTPX",
            "async": True,
            "performance": "excelente"
        }
        response = await client.post(
            f"{BASE_URL}/api/data",
            json=json_data
        )
        print(f"Status: {response.status_code}")
        print(f"Resposta: {json.dumps(response.json(), indent=2)}\n")
        
        # Teste 2: POST com formulário
        print("2. POST com formulário:")
        form_data = {
            "usuario": "httpx_user",
            "senha": "secret",
            "acao": "login"
        }
        response = await client.post(
            f"{BASE_URL}/api/data",
            data=form_data
        )
        print(f"Status: {response.status_code}")
        print(f"Resposta: {json.dumps(response.json(), indent=2)}\n")

async def main():
    await test_get_httpx()
    await test_post_httpx()

if __name__ == "__main__":
    asyncio.run(main())