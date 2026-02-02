import os
from playwright.sync_api import sync_playwright
from jsonschema import validate, ValidationError

# 1. Definimos o "Esquema" 
EXPECTED_SCHEMA = {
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
    "required": ["desc", "lite", "token"] # Campos obrigatórios
}

with sync_playwright() as p:
    browser = p.chromium.launch()
    context = browser.new_context(base_url="http://10.100.61.145:11190/")
    api_request_context = context.request

    print("Tentando realizar o login...")

    response = api_request_context.post(
        "api/login",
        headers={"Content-Type": "application/json", "Accept": "application/json"},
        data={"user_name": "system", "password": "Admin123"}
    )

    if response.ok:
        print(f"✅ Login realizado! Status: {response.status}")
        dados_recebidos = response.json()

        # 2. Validação 
        try:
            # Compara o JSON recebido com o SCHEMA definido acima
            validate(instance=dados_recebidos, schema=EXPECTED_SCHEMA)
            print("✨ Sucesso: A estrutura dos dados está correta!")
        except ValidationError as e:
            print(f"❌ Erro de estrutura: O campo '{e.path[0]}' não condiz com o esperado.")
            print(f"Detalhe do erro: {e.message}")
        
    else:
        print(f"❌ Erro no login: {response.status}")

    browser.close()