import pytest
from jsonschema import validate, ValidationError

# O Schema
LOGIN_SCHEMA = {
    "type": "object",
    "properties": {
        "desc": {"const": "success"},
        "lite": {"type": "boolean"},
        "token": {
            "type": "object",
            "properties": {
                "refresh_token": {"type": "string"},
                "token": {"type": "string"},
                "username": {"type": "string"},
                "user_data": {
                    "type": "object",
                    "properties": {
                        "id": {"type": "string"},
                        "name": {"type": "string"},
                        "roles": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "roleId": {"type": "string"},
                                    "roleName": {"type": "string"}
                                },
                                "required": ["roleId", "roleName"]
                            }
                        }
                    },
                    "required": ["id", "name", "roles"]
                }
            },
            "required": ["refresh_token", "token", "user_data", "username"]
        }
    },
    "required": ["desc", "lite", "token"]
}

def test_login_api_structure(playwright): 
    # O Playwright fornece a fixture 'playwright' automaticamente no pytest, ou seja prepara a biblioteca do playwright
    api_request_context = playwright.request.new_context(base_url="http://10.100.61.145:11190/")
    
    # 1. Execução
    response = api_request_context.post(
        "api/login",
        headers={
            "Content-Type": "application/json"
            },
        data={
            "user_name": "system", 
            "password": "Admin123"
            }
    )

    # 2. Verificação
    assert response.ok, f"A requisição falhou com status {response.status}"
    
    dados_recebidos = response.json()

    # 3. Validação do Esquema (Contrato)
    try:
        validate(instance=dados_recebidos, schema=LOGIN_SCHEMA)
    except ValidationError as e:
        pytest.fail(f"Erro na estrutura do JSON: {e.message}")

    # 4. Validação de Regra de Negócio (Conteúdo específico)
    assert len(dados_recebidos["token"]["user_data"]["roles"]) > 0
    
    api_request_context.dispose()